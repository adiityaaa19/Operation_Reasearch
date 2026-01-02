"""
MODULE 6: PRACTICE EXERCISES
=============================

Now it's YOUR turn! Practice these problems to master OR concepts.

DIFFICULTY LEVELS:
🟢 Easy - Basic concepts
🟡 Medium - Multiple constraints
🔴 Hard - Real-world complexity

Complete these exercises to build your portfolio!
"""

import numpy as np
from ortools.linear_solver import pywraplp
from ortools.sat.python import cp_model
from ortools.constraint_solver import routing_enums_pb2, pywrapcp

class PracticeExercises:
    """Collection of practice problems"""
    
    def __init__(self):
        self.exercises = self._load_exercises()
    
    def _load_exercises(self):
        """Load all practice exercises"""
        return [
            {
                'id': 1,
                'difficulty': '🟢 Easy',
                'title': 'Dark Store Selection',
                'description': '''
                Blinkit wants to open a new dark store in Bangalore.
                3 locations available with different costs and coverage.
                
                GIVEN:
                - Location A: Cost ₹50L, covers 5000 customers
                - Location B: Cost ₹40L, covers 4000 customers  
                - Location C: Cost ₹60L, covers 6000 customers
                - Budget: ₹100L
                - Must cover at least 9000 customers
                
                TASK: Which locations to choose?
                
                HINT: Binary decision variables (0 or 1 for each location)
                ''',
                'solution_function': self.solve_exercise_1
            },
            {
                'id': 2,
                'difficulty': '🟡 Medium',
                'title': 'Multi-Product Delivery Assignment',
                'description': '''
                5 orders, 3 delivery boys. Each order has different products.
                Some delivery boys can't carry certain products (e.g., frozen items).
                
                GIVEN:
                - Orders: [Groceries, Electronics, Frozen, Books, Toys]
                - Delivery Boys: [Rahul (bike), Amit (scooter), Priya (bike with cooler)]
                - Only Priya can carry frozen items
                - Electronics need careful handling (only Rahul and Priya)
                - Distance matrix provided
                
                TASK: Optimal assignment minimizing total distance with constraints
                
                HINT: Use CP-SAT with logical constraints
                ''',
                'solution_function': self.solve_exercise_2
            },
            {
                'id': 3,
                'difficulty': '🟡 Medium',
                'title': 'Time Window Delivery',
                'description': '''
                Customers specify delivery time windows.
                One delivery boy must deliver all orders.
                
                GIVEN:
                - 6 customers with time windows
                - Customer 1: 10:00-11:00 AM
                - Customer 2: 11:30-12:30 PM
                - Customer 3: 10:30-11:30 AM
                - Customer 4: 2:00-3:00 PM
                - Customer 5: 3:30-4:30 PM
                - Customer 6: 1:00-2:00 PM
                
                TASK: Find route that respects all time windows
                
                HINT: VRP with time windows (VRPTW)
                ''',
                'solution_function': self.solve_exercise_3
            },
            {
                'id': 4,
                'difficulty': '🔴 Hard',
                'title': 'Dynamic Delivery Optimization',
                'description': '''
                Real-time scenario: Orders keep coming in.
                Must reassign deliveries dynamically.
                
                GIVEN:
                - Initial 5 orders assigned to 3 delivery boys
                - 3 new urgent orders arrive
                - Some delivery boys already on route
                - Must minimize disruption + handle urgent orders
                
                TASK: Dynamic re-optimization
                
                HINT: Incremental optimization with constraints on existing routes
                ''',
                'solution_function': self.solve_exercise_4
            },
            {
                'id': 5,
                'difficulty': '🔴 Hard',
                'title': 'Multi-Objective Optimization',
                'description': '''
                Balance multiple competing objectives:
                1. Minimize delivery time
                2. Maximize customer satisfaction (ratings)
                3. Minimize cost
                4. Balance workload among delivery boys
                
                GIVEN:
                - 10 orders, 5 delivery boys
                - Each assignment has: time, cost, satisfaction score
                - Fairness constraint: no delivery boy gets >3 orders
                
                TASK: Find Pareto-optimal solution
                
                HINT: Weighted objective function or constraint method
                ''',
                'solution_function': self.solve_exercise_5
            }
        ]
    
    def solve_exercise_1(self):
        """Solution for Exercise 1: Dark Store Selection"""
        print('\n' + '='*80)
        print('💡 SOLUTION: DARK STORE SELECTION')
        print('='*80)
        
        solver = pywraplp.Solver.CreateSolver('SCIP')
        
        # Decision variables
        locations = ['A', 'B', 'C']
        costs = [50, 40, 60]  # Lakhs
        coverage = [5000, 4000, 6000]  # Customers
        
        x = {}
        for i, loc in enumerate(locations):
            x[loc] = solver.BoolVar(f'location_{loc}')
        
        # Constraint 1: Budget
        solver.Add(sum(x[loc] * costs[i] for i, loc in enumerate(locations)) <= 100)
        
        # Constraint 2: Coverage
        solver.Add(sum(x[loc] * coverage[i] for i, loc in enumerate(locations)) >= 9000)
        
        # Objective: Minimize cost
        objective = solver.Objective()
        for i, loc in enumerate(locations):
            objective.SetCoefficient(x[loc], costs[i])
        objective.SetMinimization()
        
        status = solver.Solve()
        
        if status == pywraplp.Solver.OPTIMAL:
            print('\n✅ OPTIMAL SOLUTION FOUND:')
            print('-' * 80)
            total_cost = 0
            total_coverage = 0
            
            for i, loc in enumerate(locations):
                if x[loc].solution_value() > 0.5:
                    print(f'  ✓ Select Location {loc}')
                    print(f'    Cost: ₹{costs[i]}L | Coverage: {coverage[i]} customers')
                    total_cost += costs[i]
                    total_coverage += coverage[i]
            
            print('-' * 80)
            print(f'  Total Cost: ₹{total_cost}L (Budget: ₹100L)')
            print(f'  Total Coverage: {total_coverage} customers (Required: 9000)')
            print('='*80)
        else:
            print('❌ No solution found!')
    
    def solve_exercise_2(self):
        """Solution for Exercise 2: Multi-Product Delivery"""
        print('\n' + '='*80)
        print('💡 SOLUTION: MULTI-PRODUCT DELIVERY ASSIGNMENT')
        print('='*80)
        
        model = cp_model.CpModel()
        
        orders = ['Groceries', 'Electronics', 'Frozen', 'Books', 'Toys']
        delivery_boys = ['Rahul', 'Amit', 'Priya']
        
        # Distance matrix (simplified)
        distance = np.array([
            [5, 8, 6, 4, 7],   # Rahul
            [6, 9, 8, 5, 6],   # Amit
            [7, 7, 5, 6, 8]    # Priya
        ])
        
        # Decision variables
        x = {}
        for i in range(len(delivery_boys)):
            for j in range(len(orders)):
                x[i, j] = model.NewBoolVar(f'x_{i}_{j}')
        
        # Constraint: Each order assigned to exactly one delivery boy
        for j in range(len(orders)):
            model.Add(sum(x[i, j] for i in range(len(delivery_boys))) == 1)
        
        # Constraint: Only Priya can carry frozen (order index 2)
        model.Add(x[0, 2] == 0)  # Rahul can't
        model.Add(x[1, 2] == 0)  # Amit can't
        
        # Constraint: Electronics (order index 1) only Rahul or Priya
        model.Add(x[1, 1] == 0)  # Amit can't
        
        # Objective: Minimize total distance
        total_distance = sum(
            x[i, j] * distance[i][j]
            for i in range(len(delivery_boys))
            for j in range(len(orders))
        )
        model.Minimize(total_distance)
        
        solver = cp_model.CpSolver()
        status = solver.Solve(model)
        
        if status == cp_model.OPTIMAL:
            print('\n✅ OPTIMAL ASSIGNMENT:')
            print('-' * 80)
            
            for i, boy in enumerate(delivery_boys):
                assigned = []
                for j, order in enumerate(orders):
                    if solver.Value(x[i, j]) == 1:
                        assigned.append(f'{order} ({distance[i][j]}km)')
                
                if assigned:
                    print(f'  {boy}: {", ".join(assigned)}')
            
            print('-' * 80)
            print(f'  Total Distance: {solver.ObjectiveValue()} km')
            print('='*80)
        else:
            print('❌ No solution found!')
    
    def solve_exercise_3(self):
        """Solution for Exercise 3: Time Window Delivery"""
        print('\n' + '='*80)
        print('💡 SOLUTION: TIME WINDOW DELIVERY (VRPTW)')
        print('='*80)
        print('\nThis requires VRP with time windows - advanced OR-Tools feature')
        print('Key concepts:')
        print('  • Each location has [earliest, latest] time window')
        print('  • Must arrive within window')
        print('  • Dimension for time tracking')
        print('  • AddDimension() with time callback')
        print('\nSample code structure:')
        print('''
        # Create time callback
        def time_callback(from_index, to_index):
            return travel_time + service_time
        
        # Add time dimension
        routing.AddDimension(
            time_callback_index,
            slack_max=30,  # waiting time
            capacity=480,  # 8 hours
            fix_start_cumul_to_zero=True,
            name='Time'
        )
        
        # Add time window constraints
        time_dimension = routing.GetDimensionOrDie('Time')
        for location_idx, time_window in enumerate(time_windows):
            index = manager.NodeToIndex(location_idx)
            time_dimension.CumulVar(index).SetRange(
                time_window[0], time_window[1]
            )
        ''')
        print('='*80)
    
    def solve_exercise_4(self):
        """Solution for Exercise 4: Dynamic Optimization"""
        print('\n' + '='*80)
        print('💡 SOLUTION: DYNAMIC DELIVERY OPTIMIZATION')
        print('='*80)
        print('\nDynamic optimization approach:')
        print('  1. Lock existing routes (hard constraints)')
        print('  2. Add new orders as variables')
        print('  3. Minimize disruption cost + new assignment cost')
        print('  4. Use warm start with previous solution')
        print('\nKey techniques:')
        print('  • Incremental solving')
        print('  • Route locking constraints')
        print('  • Penalty for route changes')
        print('  • Priority for urgent orders')
        print('\nThis is what Uber/Swiggy do in real-time!')
        print('='*80)
    
    def solve_exercise_5(self):
        """Solution for Exercise 5: Multi-Objective"""
        print('\n' + '='*80)
        print('💡 SOLUTION: MULTI-OBJECTIVE OPTIMIZATION')
        print('='*80)
        print('\nApproaches for multi-objective optimization:')
        print('\n1. WEIGHTED SUM METHOD:')
        print('   Objective = w1*time + w2*(-satisfaction) + w3*cost')
        print('   Choose weights based on business priorities')
        print('\n2. CONSTRAINT METHOD:')
        print('   Optimize primary objective')
        print('   Add constraints for other objectives')
        print('   Example: Minimize time, subject to cost <= budget')
        print('\n3. PARETO OPTIMIZATION:')
        print('   Find all non-dominated solutions')
        print('   Let decision maker choose')
        print('\nExample weights:')
        print('  • Time: 40% (customer experience)')
        print('  • Satisfaction: 30% (ratings)')
        print('  • Cost: 20% (profitability)')
        print('  • Fairness: 10% (employee satisfaction)')
        print('='*80)
    
    def display_exercises(self):
        """Display all exercises"""
        print('\n' + '='*80)
        print('📚 PRACTICE EXERCISES')
        print('='*80)
        
        for ex in self.exercises:
            print(f'\n{ex["difficulty"]} EXERCISE {ex["id"]}: {ex["title"]}')
            print('-' * 80)
            print(ex['description'])
            print('-' * 80)
    
    def solve_exercise(self, exercise_id):
        """Solve a specific exercise"""
        exercise = next((ex for ex in self.exercises if ex['id'] == exercise_id), None)
        
        if exercise:
            print(f'\n{"="*80}')
            print(f'{exercise["difficulty"]} EXERCISE {exercise["id"]}: {exercise["title"]}')
            print(f'{"="*80}')
            exercise['solution_function']()
        else:
            print(f'Exercise {exercise_id} not found!')


def main():
    print('\n' + '='*80)
    print('🎯 OPERATIONS RESEARCH PRACTICE EXERCISES')
    print('='*80)
    print('\nComplete these exercises to master OR concepts!')
    print('Build your portfolio and prepare for interviews.')
    
    exercises = PracticeExercises()
    exercises.display_exercises()
    
    print('\n' + '='*80)
    print('💡 SOLUTIONS PROVIDED')
    print('='*80)
    print('\nTry solving on your own first, then check solutions:')
    
    # Show solutions for first two exercises
    exercises.solve_exercise(1)
    exercises.solve_exercise(2)
    
    print('\n' + '='*80)
    print('🎓 NEXT STEPS')
    print('='*80)
    print('\n1. COMPLETE ALL EXERCISES')
    print('   • Start with easy, progress to hard')
    print('   • Understand the concepts, not just code')
    print('\n2. BUILD YOUR OWN PROJECTS')
    print('   • Optimize your daily commute')
    print('   • Plan optimal grocery shopping route')
    print('   • Schedule study time optimally')
    print('\n3. LEARN ADVANCED TOPICS')
    print('   • Stochastic optimization')
    print('   • Robust optimization')
    print('   • Network flows')
    print('   • Game theory')
    print('\n4. COMBINE WITH ML')
    print('   • Predict + Optimize projects')
    print('   • Real-time decision systems')
    print('   • End-to-end pipelines')
    print('\n5. PREPARE FOR INTERVIEWS')
    print('   • Solve OR problems on paper')
    print('   • Explain trade-offs')
    print('   • Discuss real-world applications')
    print('='*80 + '\n')


if __name__ == '__main__':
    main()
