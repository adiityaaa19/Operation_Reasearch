"""
MODULE 1: DELIVERY BOY ASSIGNMENT PROBLEM
==========================================

SCENARIO: Blinkit Dark Store receives 5 orders. 4 delivery boys are available.
QUESTION: Which delivery boy should deliver which order to minimize total delivery time?

This is called the ASSIGNMENT PROBLEM in Operations Research.

KEY CONCEPTS:
1. Cost Matrix: Distance/Time from each delivery boy to each order location
2. Objective: Minimize total delivery time
3. Constraints: Each order assigned to exactly one delivery boy
4. Algorithm: Hungarian Algorithm (implemented in OR-Tools)
"""

from ortools.linear_solver import pywraplp
import numpy as np

class DeliveryAssignment:
    def __init__(self):
        self.delivery_boys = ['Rahul', 'Amit', 'Priya', 'Vikram']
        self.orders = ['Order_1', 'Order_2', 'Order_3', 'Order_4']
        
        # Cost matrix: Time (in minutes) for each delivery boy to reach each order
        # Rows = Delivery Boys, Columns = Orders
        self.cost_matrix = np.array([
            [8, 15, 12, 20],   # Rahul's time to each order
            [10, 9, 14, 18],   # Amit's time to each order
            [13, 11, 7, 16],   # Priya's time to each order
            [12, 19, 10, 11]   # Vikram's time to each order
        ])
        
    def solve_assignment_problem(self):
        """
        Solves the assignment problem using Linear Programming
        
        Mathematical Formulation:
        Minimize: Σ Σ cost[i][j] * x[i][j]
        Subject to:
        - Σ x[i][j] = 1 for all j (each order assigned to one delivery boy)
        - Σ x[i][j] <= 1 for all i (each delivery boy gets at most one order)
        - x[i][j] ∈ {0, 1}
        """
        
        num_workers = len(self.delivery_boys)
        num_tasks = len(self.orders)
        
        # Create the solver
        solver = pywraplp.Solver.CreateSolver('SCIP')
        if not solver:
            print('Solver not created!')
            return
        
        # Decision variables: x[i][j] = 1 if delivery boy i is assigned to order j
        x = {}
        for i in range(num_workers):
            for j in range(num_tasks):
                x[i, j] = solver.BoolVar(f'x[{i},{j}]')
        
        # Constraint 1: Each order must be assigned to exactly one delivery boy
        for j in range(num_tasks):
            solver.Add(sum(x[i, j] for i in range(num_workers)) == 1)
        
        # Constraint 2: Each delivery boy can be assigned to at most one order
        for i in range(num_workers):
            solver.Add(sum(x[i, j] for j in range(num_tasks)) <= 1)
        
        # Objective: Minimize total delivery time
        # OR-Tools expects native Python numeric types for coefficients,
        # so convert NumPy values to float explicitly.
        objective = solver.Objective()
        for i in range(num_workers):
            for j in range(num_tasks):
                cost_ij = float(self.cost_matrix[i, j])
                objective.SetCoefficient(x[i, j], cost_ij)
        objective.SetMinimization()
        
        # Solve the problem
        status = solver.Solve()
        
        # Display results
        if status == pywraplp.Solver.OPTIMAL:
            print('\n' + '='*60)
            print('🎯 OPTIMAL DELIVERY ASSIGNMENT FOUND!')
            print('='*60)
            print(f'\n📊 Total Minimum Delivery Time: {objective.Value()} minutes\n')
            
            print('📦 ASSIGNMENTS:')
            print('-' * 60)
            for i in range(num_workers):
                for j in range(num_tasks):
                    if x[i, j].solution_value() > 0.5:
                        print(f'✓ {self.delivery_boys[i]:10} → {self.orders[j]:10} | '
                              f'Time: {self.cost_matrix[i][j]} min')
            
            print('\n' + '='*60)
            self._explain_why_optimal()
        else:
            print('No optimal solution found!')
    
    def _explain_why_optimal(self):
        """Explains the optimization logic"""
        print('\n💡 WHY THIS IS OPTIMAL:')
        print('-' * 60)
        print('The algorithm considered ALL possible assignments and chose')
        print('the combination that minimizes total delivery time.')
        print('\nFor 4 delivery boys and 4 orders:')
        print('- Total possible assignments: 4! = 24')
        print('- OR-Tools checked all and found the best one')
        print('- This happens in MILLISECONDS!')
        
    def visualize_cost_matrix(self):
        """Display the cost matrix for understanding"""
        print('\n' + '='*60)
        print('📋 COST MATRIX (Time in minutes)')
        print('='*60)
        print(f'{"Delivery Boy":<15}', end='')
        for order in self.orders:
            print(f'{order:>12}', end='')
        print('\n' + '-'*60)
        
        for i, boy in enumerate(self.delivery_boys):
            print(f'{boy:<15}', end='')
            for j in range(len(self.orders)):
                print(f'{self.cost_matrix[i][j]:>12}', end='')
            print()
        print('='*60)


def main():
    print('\n' + '='*60)
    print('🚀 BLINKIT DELIVERY ASSIGNMENT SYSTEM')
    print('='*60)
    print('\nSCENARIO:')
    print('- Dark Store Location: Koramangala, Bangalore')
    print('- 4 Orders received for teddy bears')
    print('- 4 Delivery boys available')
    print('- Goal: Minimize total delivery time')
    
    assignment = DeliveryAssignment()
    
    # Show the cost matrix
    assignment.visualize_cost_matrix()
    
    # Solve the assignment problem
    assignment.solve_assignment_problem()
    
    print('\n' + '='*60)
    print('🎓 KEY LEARNINGS:')
    print('='*60)
    print('1. Assignment Problem: Matching resources to tasks optimally')
    print('2. Hungarian Algorithm: Solves assignment in O(n³) time')
    print('3. Real-world: Blinkit/Swiggy use this for EVERY order')
    print('4. Speed: Milliseconds for thousands of assignments')
    print('5. Impact: Faster deliveries = Happy customers')
    print('='*60 + '\n')


if __name__ == '__main__':
    main()
