"""
OPERATIONS RESEARCH LEARNING SYSTEM
====================================

Main entry point for the OR learning modules.

Your manager told you: "OR + ML = Bright Future"
This is your complete learning system!

MODULES:
1. Assignment Problem - Basic delivery boy assignment
2. Advanced Assignment - Multi-constraint optimization
3. Vehicle Routing - TSP/VRP for multiple deliveries
4. Time Estimation - How Blinkit predicts delivery time
5. ML + OR Integration - The power combination
6. Practice Exercises - Test your skills
7. Real-World GPS Assignment - Geolocation-based optimization
8. Map Visualization - Interactive delivery tracking maps
9. Google Cloud API - Enterprise-scale cloud optimization

Run this file to see all options!
"""

import sys
import os

def print_banner():
    """Print welcome banner"""
    print('\n' + '='*80)
    print('🎓 OPERATIONS RESEARCH LEARNING SYSTEM')
    print('='*80)
    print('\n📦 E-Commerce Delivery Optimization')
    print('Learn OR concepts through real-world Blinkit/Swiggy examples')
    print('\n💡 Your Manager\'s Advice: OR + ML = Bright Future!')
    print('='*80 + '\n')

def print_menu():
    """Print main menu"""
    print('📚 AVAILABLE MODULES:\n')
    
    modules = [
        {
            'num': '1',
            'file': '01_delivery_assignment.py',
            'title': 'Assignment Problem',
            'desc': 'Which delivery boy gets which order?',
            'difficulty': '🟢 Easy',
            'time': '10 min'
        },
        {
            'num': '2',
            'file': '02_advanced_assignment.py',
            'title': 'Advanced Assignment',
            'desc': 'Multi-constraint optimization',
            'difficulty': '🟡 Medium',
            'time': '15 min'
        },
        {
            'num': '3',
            'file': '03_vehicle_routing.py',
            'title': 'Vehicle Routing Problem',
            'desc': 'Optimal route for multiple deliveries',
            'difficulty': '🟡 Medium',
            'time': '15 min'
        },
        {
            'num': '4',
            'file': '04_time_estimation.py',
            'title': 'Time Estimation',
            'desc': 'How to predict delivery time instantly',
            'difficulty': '🟢 Easy',
            'time': '10 min'
        },
        {
            'num': '5',
            'file': '05_ml_or_integration.py',
            'title': 'ML + OR Integration',
            'desc': 'The power combination!',
            'difficulty': '🔴 Advanced',
            'time': '20 min'
        },
        {
            'num': '6',
            'file': '06_practice_exercises.py',
            'title': 'Practice Exercises',
            'desc': 'Test your skills',
            'difficulty': '🟢🟡🔴 Mixed',
            'time': '30+ min'
        },
        {
            'num': '7',
            'file': '07_realworld_geolocation.py',
            'title': 'Real-World GPS Assignment',
            'desc': 'Find nearest delivery boy using GPS coordinates',
            'difficulty': '🔴 Advanced',
            'time': '15 min'
        },
        {
            'num': '8',
            'file': '08_map_visualization.py',
            'title': 'Interactive Map Visualization',
            'desc': 'See delivery tracking on actual maps',
            'difficulty': '🔴 Advanced',
            'time': '10 min'
        },
        {
            'num': '9',
            'file': '09_google_cloud_api.py',
            'title': 'Google Cloud Optimization API',
            'desc': 'Enterprise-scale cloud-based optimization',
            'difficulty': '🔴 Advanced',
            'time': '15 min'
        }
    ]
    
    for module in modules:
        print(f'{module["num"]}. {module["title"]} {module["difficulty"]}')
        print(f'   📝 {module["desc"]}')
        print(f'   ⏱️  {module["time"]} | 📄 {module["file"]}')
        print()
    
    print('='*80)
    print('\n📖 DOCUMENTATION:')
    print('   • README.md - Overview and setup')
    print('   • LEARNING_GUIDE.md - Complete learning path')
    print('\n🚀 QUICK START:')
    print('   1. Install dependencies: pip install -r requirements.txt')
    print('   2. Run any module: python 01_delivery_assignment.py')
    print('   3. Follow the learning guide for structured path')
    print('\n💼 CAREER PATH:')
    print('   • Entry Level: OR Analyst (₹6-12 LPA)')
    print('   • Mid Level: OR Engineer (₹15-30 LPA)')
    print('   • Senior Level: Principal Scientist (₹40-80 LPA+)')
    print('='*80 + '\n')

def run_module(module_num):
    """Run a specific module"""
    modules = {
        '1': '01_delivery_assignment.py',
        '2': '02_advanced_assignment.py',
        '3': '03_vehicle_routing.py',
        '4': '04_time_estimation.py',
        '5': '05_ml_or_integration.py',
        '6': '06_practice_exercises.py',
        '7': '07_realworld_geolocation.py',
        '8': '08_map_visualization.py',
        '9': '09_google_cloud_api.py'
    }
    
    if module_num in modules:
        module_file = modules[module_num]
        print(f'\n🚀 Running Module {module_num}: {module_file}\n')
        print('='*80 + '\n')
        
        # Import and run the module
        try:
            module_name = module_file.replace('.py', '')
            __import__(module_name)
        except ImportError as e:
            print(f'❌ Error: Could not import {module_file}')
            print(f'   Make sure the file exists in the current directory.')
            print(f'   Error details: {e}')
        except Exception as e:
            print(f'❌ Error running module: {e}')
    else:
        print(f'❌ Invalid module number: {module_num}')
        print('   Please choose a number between 1-9')

def show_learning_path():
    """Show recommended learning path"""
    print('\n' + '='*80)
    print('🎯 RECOMMENDED LEARNING PATH')
    print('='*80)
    
    print('\n📅 WEEK 1-2: Foundations')
    print('   Day 1-2:   Module 1 (Assignment Problem)')
    print('   Day 3-4:   Module 4 (Time Estimation)')
    print('   Day 5-7:   Practice and modify examples')
    print('   Day 8-14:  Module 2 (Advanced Assignment)')
    
    print('\n📅 WEEK 3-4: Intermediate')
    print('   Day 15-21: Module 3 (Vehicle Routing)')
    print('   Day 22-28: Module 6 (Practice Exercises - Easy & Medium)')
    
    print('\n📅 WEEK 5-6: Advanced')
    print('   Day 29-35: Module 5 (ML + OR Integration)')
    print('   Day 36-42: Module 6 (Practice Exercises - Hard)')
    
    print('\n📅 WEEK 7-8: Projects')
    print('   Day 43-56: Build your own delivery optimization system')
    print('              Combine all concepts learned')
    
    print('\n💡 TIPS:')
    print('   • Don\'t rush - understand each concept deeply')
    print('   • Modify examples with your own data')
    print('   • Try to solve exercises before looking at solutions')
    print('   • Build projects to solidify learning')
    print('   • Share your work on GitHub/LinkedIn')
    
    print('='*80 + '\n')

def show_resources():
    """Show additional resources"""
    print('\n' + '='*80)
    print('📚 ADDITIONAL RESOURCES')
    print('='*80)
    
    print('\n🌐 ONLINE RESOURCES:')
    print('   • Google OR-Tools: https://developers.google.com/optimization')
    print('   • OR Stack Exchange: https://or.stackexchange.com/')
    print('   • Coursera: Discrete Optimization')
    print('   • MIT OCW: Introduction to Algorithms')
    
    print('\n📖 BOOKS:')
    print('   • "Introduction to Operations Research" - Hillier & Lieberman')
    print('   • "Algorithms to Live By" - Brian Christian')
    print('   • "Hands-On Machine Learning" - Aurélien Géron')
    
    print('\n💼 COMPANIES USING OR:')
    print('   • Amazon - Supply chain & delivery')
    print('   • Uber/Ola - Ride matching & routing')
    print('   • Swiggy/Zomato - Food delivery')
    print('   • Flipkart - Warehouse optimization')
    print('   • Google - Ad placement & resource allocation')
    
    print('='*80 + '\n')

def main():
    """Main entry point"""
    print_banner()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
            run_module(command)
        elif command == 'path':
            show_learning_path()
        elif command == 'resources':
            show_resources()
        elif command == 'help':
            print_menu()
        else:
            print(f'❌ Unknown command: {command}')
            print('\nUsage:')
            print('   python main.py [1-9]      - Run specific module')
            print('   python main.py path       - Show learning path')
            print('   python main.py resources  - Show resources')
            print('   python main.py help       - Show this menu')
    else:
        print_menu()
        
        print('\n🎯 QUICK START COMMANDS:')
        print('   python main.py 1          - Start with Module 1')
        print('   python main.py path       - See learning path')
        print('   python main.py resources  - See additional resources')
        print('\n   Or run any module directly:')
        print('   python 01_delivery_assignment.py')
        print()

if __name__ == '__main__':
    main()
