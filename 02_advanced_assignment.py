"""
MODULE 2: ADVANCED DELIVERY ASSIGNMENT WITH MULTIPLE CONSTRAINTS
================================================================

REAL-WORLD SCENARIO: Not just distance matters!
- Delivery boy capacity (can carry multiple orders)
- Order priority (premium customers)
- Vehicle type (bike vs scooter)
- Delivery boy ratings
- Traffic conditions

This is MULTI-OBJECTIVE OPTIMIZATION with CONSTRAINTS
"""

from ortools.sat.python import cp_model
import numpy as np

class AdvancedDeliveryAssignment:
    def __init__(self):
        # Delivery boys with their properties
        self.delivery_boys = {
            'Rahul': {'vehicle': 'bike', 'capacity': 3, 'rating': 4.8, 'current_location': 'Area_A'},
            'Amit': {'vehicle': 'scooter', 'capacity': 2, 'rating': 4.5, 'current_location': 'Area_B'},
            'Priya': {'vehicle': 'bike', 'capacity': 3, 'rating': 4.9, 'current_location': 'Area_C'},
            'Vikram': {'vehicle': 'scooter', 'capacity': 2, 'rating': 4.6, 'current_location': 'Area_A'},
            'Sneha': {'vehicle': 'bike', 'capacity': 3, 'rating': 4.7, 'current_location': 'Area_D'}
        }
        
        # Orders with their properties
        self.orders = {
            'Order_1': {'priority': 'high', 'weight': 2, 'destination': 'Area_X', 'customer_rating': 4.9},
            'Order_2': {'priority': 'normal', 'weight': 1, 'destination': 'Area_Y', 'customer_rating': 4.2},
            'Order_3': {'priority': 'high', 'weight': 1, 'destination': 'Area_Z', 'customer_rating': 4.8},
            'Order_4': {'priority': 'normal', 'weight': 2, 'destination': 'Area_X', 'customer_rating': 4.0},
            'Order_5': {'priority': 'urgent', 'weight': 1, 'destination': 'Area_Y', 'customer_rating': 5.0},
            'Order_6': {'priority': 'normal', 'weight': 1, 'destination': 'Area_Z', 'customer_rating': 4.3}
        }
        
        # Distance matrix (in km)
        self.distance_matrix = {
            ('Area_A', 'Area_X'): 3.5,
            ('Area_A', 'Area_Y'): 5.2,
            ('Area_A', 'Area_Z'): 4.1,
            ('Area_B', 'Area_X'): 6.0,
            ('Area_B', 'Area_Y'): 2.8,
            ('Area_B', 'Area_Z'): 5.5,
            ('Area_C', 'Area_X'): 4.8,
            ('Area_C', 'Area_Y'): 3.9,
            ('Area_C', 'Area_Z'): 2.5,
            ('Area_D', 'Area_X'): 7.2,
            ('Area_D', 'Area_Y'): 4.5,
            ('Area_D', 'Area_Z'): 6.1,
        }
        
    def calculate_cost(self, delivery_boy_name, order_name):
        """
        Calculate weighted cost considering multiple factors:
        1. Distance (40% weight)
        2. Priority (30% weight)
        3. Rating match (20% weight)
        4. Vehicle suitability (10% weight)
        """
        boy = self.delivery_boys[delivery_boy_name]
        order = self.orders[order_name]
        
        # Distance cost
        distance = self.distance_matrix.get(
            (boy['current_location'], order['destination']), 10.0
        )
        distance_cost = distance * 10  # Normalize
        
        # Priority cost (urgent = 0, high = 20, normal = 40)
        priority_map = {'urgent': 0, 'high': 20, 'normal': 40}
        priority_cost = priority_map[order['priority']]
        
        # Rating mismatch cost
        rating_diff = abs(boy['rating'] - order['customer_rating'])
        rating_cost = rating_diff * 10
        
        # Vehicle cost (bike is faster)
        vehicle_cost = 0 if boy['vehicle'] == 'bike' else 10
        
        # Weighted total cost
        total_cost = (
            0.4 * distance_cost +
            0.3 * priority_cost +
            0.2 * rating_cost +
            0.1 * vehicle_cost
        )
        
        return int(total_cost)
    
    def solve_with_constraints(self):
        """
        Solve using CP-SAT (Constraint Programming - Satisfiability)
        Better for complex constraints than Linear Programming
        """
        model = cp_model.CpModel()
        
        delivery_boy_names = list(self.delivery_boys.keys())
        order_names = list(self.orders.keys())
        
        # Decision variables
        assignments = {}
        for i, boy in enumerate(delivery_boy_names):
            for j, order in enumerate(order_names):
                assignments[(i, j)] = model.NewBoolVar(f'assign_{boy}_to_{order}')
        
        # Constraint 1: Each order assigned to exactly one delivery boy
        for j in range(len(order_names)):
            model.Add(sum(assignments[(i, j)] for i in range(len(delivery_boy_names))) == 1)
        
        # Constraint 2: Respect delivery boy capacity
        for i, boy_name in enumerate(delivery_boy_names):
            capacity = self.delivery_boys[boy_name]['capacity']
            total_weight = sum(
                assignments[(i, j)] * self.orders[order_names[j]]['weight']
                for j in range(len(order_names))
            )
            model.Add(total_weight <= capacity)
        
        # Constraint 3: Urgent orders must go to high-rated delivery boys (>= 4.7)
        for j, order_name in enumerate(order_names):
            if self.orders[order_name]['priority'] == 'urgent':
                for i, boy_name in enumerate(delivery_boy_names):
                    if self.delivery_boys[boy_name]['rating'] < 4.7:
                        model.Add(assignments[(i, j)] == 0)
        
        # Objective: Minimize total weighted cost
        total_cost = sum(
            assignments[(i, j)] * self.calculate_cost(delivery_boy_names[i], order_names[j])
            for i in range(len(delivery_boy_names))
            for j in range(len(order_names))
        )
        model.Minimize(total_cost)
        
        # Solve
        solver = cp_model.CpSolver()
        status = solver.Solve(model)
        
        # Display results
        if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
            print('\n' + '='*80)
            print('🎯 ADVANCED DELIVERY ASSIGNMENT SOLUTION')
            print('='*80)
            print(f'\n📊 Total Optimized Cost: {solver.ObjectiveValue():.2f}')
            print(f'⏱️  Solution Time: {solver.WallTime():.4f} seconds\n')
            
            print('📦 ASSIGNMENTS WITH DETAILS:')
            print('-' * 80)
            
            for i, boy_name in enumerate(delivery_boy_names):
                assigned_orders = []
                total_weight = 0
                
                for j, order_name in enumerate(order_names):
                    if solver.Value(assignments[(i, j)]) == 1:
                        order = self.orders[order_name]
                        assigned_orders.append(order_name)
                        total_weight += order['weight']
                
                if assigned_orders:
                    boy = self.delivery_boys[boy_name]
                    print(f'\n👤 {boy_name} ({boy["vehicle"]}, Rating: {boy["rating"]}, '
                          f'Capacity: {boy["capacity"]})')
                    print(f'   Location: {boy["current_location"]}')
                    print(f'   Total Weight: {total_weight}/{boy["capacity"]} kg')
                    
                    for order_name in assigned_orders:
                        order = self.orders[order_name]
                        distance = self.distance_matrix.get(
                            (boy['current_location'], order['destination']), 0
                        )
                        cost = self.calculate_cost(boy_name, order_name)
                        
                        print(f'   ├─ {order_name}: {order["priority"].upper()} priority')
                        print(f'   │  Destination: {order["destination"]} ({distance:.1f} km)')
                        print(f'   │  Weight: {order["weight"]} kg | Cost: {cost}')
            
            print('\n' + '='*80)
            self._explain_advanced_concepts()
        else:
            print('❌ No solution found!')
    
    def _explain_advanced_concepts(self):
        """Explain the advanced OR concepts used"""
        print('\n💡 ADVANCED OR CONCEPTS USED:')
        print('-' * 80)
        print('1. MULTI-OBJECTIVE OPTIMIZATION:')
        print('   - Weighted combination of distance, priority, ratings, vehicle type')
        print('   - Real-world: Companies balance speed, cost, quality')
        print()
        print('2. CONSTRAINT PROGRAMMING (CP-SAT):')
        print('   - Handles complex logical constraints')
        print('   - Better than Linear Programming for discrete decisions')
        print()
        print('3. CAPACITY CONSTRAINTS:')
        print('   - Each delivery boy has weight/order limits')
        print('   - Prevents overloading')
        print()
        print('4. PRIORITY HANDLING:')
        print('   - Urgent orders get best delivery partners')
        print('   - SLA (Service Level Agreement) compliance')
        print()
        print('5. REAL-TIME OPTIMIZATION:')
        print('   - Solves in milliseconds even with constraints')
        print('   - Scales to 1000s of orders')
        print('='*80 + '\n')


def main():
    print('\n' + '='*80)
    print('🚀 ADVANCED BLINKIT DELIVERY OPTIMIZATION SYSTEM')
    print('='*80)
    print('\nSCENARIO:')
    print('- 5 Delivery boys with different vehicles and ratings')
    print('- 6 Orders with varying priorities and weights')
    print('- Multiple constraints: capacity, priority, ratings, distance')
    print('- Goal: Optimal assignment considering ALL factors')
    
    system = AdvancedDeliveryAssignment()
    system.solve_with_constraints()
    
    print('\n🎓 KEY LEARNINGS:')
    print('-' * 80)
    print('✓ Real-world problems have MULTIPLE constraints')
    print('✓ CP-SAT solver handles complex logical rules')
    print('✓ Multi-objective optimization balances competing goals')
    print('✓ This is what Swiggy/Zomato/Blinkit actually use!')
    print('✓ OR + Domain knowledge = Powerful solutions')
    print('='*80 + '\n')


if __name__ == '__main__':
    main()
