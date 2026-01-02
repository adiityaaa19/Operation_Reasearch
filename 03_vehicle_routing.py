"""
MODULE 3: VEHICLE ROUTING PROBLEM (VRP)
========================================

REAL SCENARIO: One delivery boy needs to deliver MULTIPLE orders
QUESTION: What's the optimal route to minimize total distance/time?

This is the famous TRAVELING SALESMAN PROBLEM (TSP) / VRP
- Used by Amazon, Flipkart for last-mile delivery
- Saves millions in fuel costs
- Reduces delivery time significantly

PROBLEM TYPE: NP-Hard (exponentially difficult as orders increase)
SOLUTION: Google OR-Tools uses advanced heuristics
"""

from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp
import numpy as np
import math

class VehicleRoutingProblem:
    def __init__(self):
        # Dark store location (depot)
        self.depot = {'name': 'Dark Store', 'lat': 12.9352, 'lon': 77.6245}
        
        # Delivery locations (customer addresses)
        self.locations = [
            {'name': 'Dark Store', 'lat': 12.9352, 'lon': 77.6245},  # Index 0: Depot
            {'name': 'Customer_1', 'lat': 12.9450, 'lon': 77.6350, 'order': 'Teddy Bear'},
            {'name': 'Customer_2', 'lat': 12.9280, 'lon': 77.6180, 'order': 'Books'},
            {'name': 'Customer_3', 'lat': 12.9500, 'lon': 77.6400, 'order': 'Groceries'},
            {'name': 'Customer_4', 'lat': 12.9200, 'lon': 77.6300, 'order': 'Electronics'},
            {'name': 'Customer_5', 'lat': 12.9400, 'lon': 77.6150, 'order': 'Toys'},
        ]
        
        # Calculate distance matrix
        self.distance_matrix = self._create_distance_matrix()
        
    def _haversine_distance(self, lat1, lon1, lat2, lon2):
        """Calculate distance between two points using Haversine formula"""
        R = 6371  # Earth's radius in km
        
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
    
    def _create_distance_matrix(self):
        """Create distance matrix between all locations"""
        n = len(self.locations)
        matrix = np.zeros((n, n))
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    dist = self._haversine_distance(
                        self.locations[i]['lat'], self.locations[i]['lon'],
                        self.locations[j]['lat'], self.locations[j]['lon']
                    )
                    # Convert to meters and round
                    matrix[i][j] = int(dist * 1000)
        
        return matrix.astype(int)
    
    def solve_vrp(self):
        """Solve the Vehicle Routing Problem"""
        
        # Create routing index manager
        manager = pywrapcp.RoutingIndexManager(
            len(self.distance_matrix),
            1,  # Number of vehicles (1 delivery boy)
            0   # Depot index
        )
        
        # Create routing model
        routing = pywrapcp.RoutingModel(manager)
        
        # Create distance callback
        def distance_callback(from_index, to_index):
            from_node = manager.IndexToNode(from_index)
            to_node = manager.IndexToNode(to_index)
            return self.distance_matrix[from_node][to_node]
        
        transit_callback_index = routing.RegisterTransitCallback(distance_callback)
        
        # Define cost of each arc
        routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)
        
        # Set search parameters
        search_parameters = pywrapcp.DefaultRoutingSearchParameters()
        search_parameters.first_solution_strategy = (
            routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
        )
        search_parameters.local_search_metaheuristic = (
            routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
        )
        search_parameters.time_limit.seconds = 30
        
        # Solve the problem
        solution = routing.SolveWithParameters(search_parameters)
        
        # Display solution
        if solution:
            self._print_solution(manager, routing, solution)
        else:
            print('No solution found!')
    
    def _print_solution(self, manager, routing, solution):
        """Print the solution"""
        print('\n' + '='*80)
        print('🎯 OPTIMAL DELIVERY ROUTE FOUND!')
        print('='*80)
        
        index = routing.Start(0)
        route = []
        total_distance = 0
        
        print('\n🚴 DELIVERY BOY ROUTE:')
        print('-' * 80)
        
        route_details = []
        while not routing.IsEnd(index):
            node = manager.IndexToNode(index)
            route.append(node)
            route_details.append(self.locations[node])
            
            previous_index = index
            index = solution.Value(routing.NextVar(index))
            
            if not routing.IsEnd(index):
                distance = routing.GetArcCostForVehicle(previous_index, index, 0)
                total_distance += distance
        
        # Add return to depot
        final_node = manager.IndexToNode(index)
        route.append(final_node)
        route_details.append(self.locations[final_node])
        
        # Print route
        for i, location in enumerate(route_details):
            if i == 0:
                print(f'START: {location["name"]} (Dark Store)')
            elif i == len(route_details) - 1:
                print(f'  ↓')
                print(f'END:   {location["name"]} (Return to Dark Store)')
            else:
                prev_loc = route_details[i-1]
                dist = self.distance_matrix[route[i-1]][route[i]]
                print(f'  ↓    ({dist}m)')
                print(f'STOP {i}: {location["name"]} - Deliver: {location.get("order", "N/A")}')
        
        print('\n' + '-' * 80)
        print(f'📏 Total Distance: {total_distance} meters ({total_distance/1000:.2f} km)')
        print(f'⏱️  Estimated Time: {self._estimate_time(total_distance)} minutes')
        print(f'⛽ Fuel Saved: ~{self._calculate_fuel_savings(total_distance):.1f}%')
        print('='*80)
        
        self._explain_vrp_concepts(len(route_details) - 2)
    
    def _estimate_time(self, distance_meters):
        """Estimate delivery time"""
        # Average speed: 20 km/h in city traffic
        # Add 2 minutes per stop for handover
        travel_time = (distance_meters / 1000) / 20 * 60  # minutes
        stop_time = (len(self.locations) - 1) * 2  # 2 min per stop
        return int(travel_time + stop_time)
    
    def _calculate_fuel_savings(self, optimized_distance):
        """Calculate fuel savings vs naive route"""
        # Naive route: visit in order without optimization
        naive_distance = sum(self.distance_matrix[i][i+1] for i in range(len(self.locations)-1))
        naive_distance += self.distance_matrix[len(self.locations)-1][0]  # Return to depot
        
        if naive_distance > 0:
            savings = ((naive_distance - optimized_distance) / naive_distance) * 100
            return max(0, savings)
        return 0
    
    def _explain_vrp_concepts(self, num_stops):
        """Explain VRP concepts"""
        print('\n💡 VRP CONCEPTS:')
        print('-' * 80)
        print(f'1. PROBLEM COMPLEXITY:')
        print(f'   - {num_stops} stops = {math.factorial(num_stops):,} possible routes')
        print(f'   - Brute force is IMPOSSIBLE for large numbers')
        print(f'   - OR-Tools uses smart heuristics (not checking all)')
        print()
        print('2. ALGORITHMS USED:')
        print('   - PATH_CHEAPEST_ARC: Greedy initial solution')
        print('   - GUIDED_LOCAL_SEARCH: Iterative improvement')
        print('   - Finds near-optimal solution in seconds')
        print()
        print('3. REAL-WORLD IMPACT:')
        print('   - Amazon saves $1B+ annually using VRP')
        print('   - Reduces carbon emissions')
        print('   - Faster deliveries = Happy customers')
        print()
        print('4. EXTENSIONS:')
        print('   - Time windows (deliver between 2-4 PM)')
        print('   - Multiple vehicles')
        print('   - Capacity constraints')
        print('   - Dynamic routing (orders come in real-time)')
        print('='*80 + '\n')


def compare_routes():
    """Compare optimized vs naive route"""
    print('\n' + '='*80)
    print('📊 ROUTE COMPARISON: OPTIMIZED vs NAIVE')
    print('='*80)
    print('\nNAIVE APPROACH (Visit in order):')
    print('  Dark Store → Customer_1 → Customer_2 → Customer_3 → Customer_4 → Customer_5 → Dark Store')
    print('  ❌ Ignores geography')
    print('  ❌ Longer distance')
    print('  ❌ More fuel consumption')
    print()
    print('OPTIMIZED APPROACH (OR-Tools):')
    print('  Considers all possible routes and finds the shortest')
    print('  ✓ Minimizes distance')
    print('  ✓ Saves time and fuel')
    print('  ✓ Scales to 1000s of stops')
    print('='*80 + '\n')


def main():
    print('\n' + '='*80)
    print('🚀 VEHICLE ROUTING PROBLEM - BLINKIT DELIVERY')
    print('='*80)
    print('\nSCENARIO:')
    print('- One delivery boy has 5 orders to deliver')
    print('- All orders picked up from dark store')
    print('- Must return to dark store after deliveries')
    print('- Goal: Find shortest route visiting all customers')
    
    compare_routes()
    
    vrp = VehicleRoutingProblem()
    vrp.solve_vrp()
    
    print('\n🎓 KEY LEARNINGS:')
    print('-' * 80)
    print('✓ VRP is NP-Hard but solvable with heuristics')
    print('✓ Google OR-Tools provides world-class VRP solvers')
    print('✓ Used by every major delivery company')
    print('✓ Combines graph theory + optimization + algorithms')
    print('✓ Small optimizations × millions of deliveries = Huge savings')
    print('='*80 + '\n')


if __name__ == '__main__':
    main()
