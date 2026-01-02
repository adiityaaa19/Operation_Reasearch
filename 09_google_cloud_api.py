"""
MODULE 9: GOOGLE CLOUD OPTIMIZATION API
========================================

WHAT IS THIS?
Google offers a CLOUD-BASED Optimization API that solves complex problems
without you needing to install OR-Tools locally!

TWO MAIN APIS:
1. Route Optimization API - For delivery routing (like our VRP examples)
2. Shipping Network Design API - For large-scale shipping networks

THIS MODULE FOCUSES ON: Shipping Network Design API
URL: https://developers.google.com/optimization/service/reference/rest/v1/shipping/designShippingNetwork

WHAT IT SOLVES:
The Liner Shipping Network Design and Scheduling Problem (LSNDSP)
- Which ports to serve?
- How many ships to deploy?
- What routes should ships take?
- How to schedule ships to minimize cost?
- How to route cargo to maximize revenue?

REAL-WORLD USE CASES:
- Maersk: Global container shipping
- MSC: Mediterranean shipping routes
- CMA CGM: Worldwide cargo logistics
- Amazon: Ocean freight optimization
"""

import json
import requests
from datetime import datetime, timedelta

class GoogleCloudOptimizationAPI:
    """
    Wrapper for Google Cloud Optimization API
    
    NOTE: This is a CLOUD API, not local OR-Tools!
    Requires: Google Cloud account + API key
    """
    
    def __init__(self, api_key=None):
        self.base_url = "https://optimization.googleapis.com/v1"
        self.api_key = api_key  # You need to get this from Google Cloud Console
        
    def explain_api_structure(self):
        """Explain how the API works"""
        print('\n' + '='*90)
        print('🌐 GOOGLE CLOUD OPTIMIZATION API - OVERVIEW')
        print('='*90)
        
        print('\n📋 API ENDPOINT:')
        print('   POST https://optimization.googleapis.com/v1/shipping:designShippingNetwork')
        
        print('\n🔑 AUTHENTICATION:')
        print('   • Requires Google Cloud Project')
        print('   • Enable "Cloud Optimization API"')
        print('   • Create API Key or Service Account')
        print('   • Add to request headers: Authorization: Bearer <token>')
        
        print('\n📦 REQUEST STRUCTURE:')
        print('''
        {
            "requestId": "unique-request-id",
            "solverParameters": {
                "timeLimit": "300s",
                "relativeMipGap": 0.01
            },
            "ports": [
                {
                    "portId": "PORT_001",
                    "name": "Mumbai Port",
                    "location": {"latitude": 18.9388, "longitude": 72.8354}
                }
            ],
            "vesselClasses": [
                {
                    "vesselClassId": "VESSEL_CLASS_001",
                    "capacity": 5000,  // TEU (Twenty-foot Equivalent Units)
                    "operatingCostPerDay": 50000,
                    "fuelConsumptionPerNauticalMile": 100
                }
            ],
            "legCandidates": [
                {
                    "legCandidateId": "LEG_001",
                    "originPortId": "PORT_001",
                    "destinationPortId": "PORT_002",
                    "distance": 1200,  // nautical miles
                    "transitTime": "3d"
                }
            ],
            "commodityDemands": [
                {
                    "commodityDemandId": "DEMAND_001",
                    "originPortId": "PORT_001",
                    "destinationPortId": "PORT_003",
                    "demandInTeu": 500,
                    "revenue": 100000,
                    "maxTransitTime": "10d"
                }
            ]
        }
        ''')
        
        print('\n📊 RESPONSE STRUCTURE:')
        print('''
        {
            "vesselServices": [
                {
                    "vesselServiceId": "SERVICE_001",
                    "vesselClassId": "VESSEL_CLASS_001",
                    "legs": [
                        {
                            "legCandidateId": "LEG_001",
                            "departureTime": "2026-01-01T00:00:00Z",
                            "arrivalTime": "2026-01-04T00:00:00Z"
                        }
                    ]
                }
            ],
            "commodityDemandPaths": [
                {
                    "commodityDemandId": "DEMAND_001",
                    "fulfilledDemandInTeu": 500,
                    "revenue": 100000,
                    "path": [
                        {
                            "vesselServiceId": "SERVICE_001",
                            "legId": "LEG_001"
                        }
                    ]
                }
            ],
            "totalCost": 5000000,
            "totalRevenue": 8000000,
            "profit": 3000000
        }
        ''')
        
        print('='*90)
    
    def create_sample_request(self):
        """Create a sample request for Indian shipping network"""
        
        request_data = {
            "requestId": f"indian-shipping-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            "solverParameters": {
                "timeLimit": "300s",  # 5 minutes max solving time
                "relativeMipGap": 0.01  # 1% optimality gap acceptable
            },
            "ports": [
                {
                    "portId": "MUMBAI",
                    "name": "Jawaharlal Nehru Port (Mumbai)",
                    "location": {"latitude": 18.9388, "longitude": 72.8354}
                },
                {
                    "portId": "CHENNAI",
                    "name": "Chennai Port",
                    "location": {"latitude": 13.0827, "longitude": 80.2707}
                },
                {
                    "portId": "KOLKATA",
                    "name": "Kolkata Port",
                    "location": {"latitude": 22.5726, "longitude": 88.3639}
                },
                {
                    "portId": "SINGAPORE",
                    "name": "Port of Singapore",
                    "location": {"latitude": 1.2644, "longitude": 103.8220}
                },
                {
                    "portId": "DUBAI",
                    "name": "Jebel Ali Port (Dubai)",
                    "location": {"latitude": 25.0657, "longitude": 55.1713}
                }
            ],
            "vesselClasses": [
                {
                    "vesselClassId": "SMALL_CONTAINER",
                    "name": "Small Container Ship",
                    "capacity": 2000,  # TEU
                    "operatingCostPerDay": 30000,  # USD
                    "fuelConsumptionPerNauticalMile": 80,  # Liters
                    "speed": 20  # Knots
                },
                {
                    "vesselClassId": "LARGE_CONTAINER",
                    "name": "Large Container Ship",
                    "capacity": 8000,  # TEU
                    "operatingCostPerDay": 80000,  # USD
                    "fuelConsumptionPerNauticalMile": 200,  # Liters
                    "speed": 22  # Knots
                }
            ],
            "legCandidates": [
                {
                    "legCandidateId": "MUMBAI_SINGAPORE",
                    "originPortId": "MUMBAI",
                    "destinationPortId": "SINGAPORE",
                    "distance": 2400,  # Nautical miles
                    "transitTime": "5d"
                },
                {
                    "legCandidateId": "SINGAPORE_CHENNAI",
                    "originPortId": "SINGAPORE",
                    "destinationPortId": "CHENNAI",
                    "distance": 1600,
                    "transitTime": "3d"
                },
                {
                    "legCandidateId": "CHENNAI_KOLKATA",
                    "originPortId": "CHENNAI",
                    "destinationPortId": "KOLKATA",
                    "distance": 800,
                    "transitTime": "2d"
                },
                {
                    "legCandidateId": "MUMBAI_DUBAI",
                    "originPortId": "MUMBAI",
                    "destinationPortId": "DUBAI",
                    "distance": 1200,
                    "transitTime": "3d"
                }
            ],
            "commodityDemands": [
                {
                    "commodityDemandId": "DEMAND_001",
                    "originPortId": "MUMBAI",
                    "destinationPortId": "SINGAPORE",
                    "demandInTeu": 500,  # Containers
                    "revenue": 250000,  # USD
                    "maxTransitTime": "7d"
                },
                {
                    "commodityDemandId": "DEMAND_002",
                    "originPortId": "MUMBAI",
                    "destinationPortId": "CHENNAI",
                    "demandInTeu": 300,
                    "revenue": 150000,
                    "maxTransitTime": "10d"
                },
                {
                    "commodityDemandId": "DEMAND_003",
                    "originPortId": "SINGAPORE",
                    "destinationPortId": "KOLKATA",
                    "demandInTeu": 400,
                    "revenue": 200000,
                    "maxTransitTime": "8d"
                }
            ]
        }
        
        return request_data
    
    def display_sample_request(self):
        """Display and explain sample request"""
        print('\n' + '='*90)
        print('📦 SAMPLE REQUEST: INDIAN SHIPPING NETWORK')
        print('='*90)
        
        request = self.create_sample_request()
        
        print('\n🌍 PORTS IN NETWORK:')
        print('-' * 90)
        for port in request['ports']:
            print(f"   • {port['name']} ({port['portId']})")
            print(f"     GPS: ({port['location']['latitude']}, {port['location']['longitude']})")
        
        print('\n🚢 VESSEL CLASSES:')
        print('-' * 90)
        for vessel in request['vesselClasses']:
            print(f"   • {vessel['name']}")
            print(f"     Capacity: {vessel['capacity']} TEU")
            print(f"     Operating Cost: ${vessel['operatingCostPerDay']:,}/day")
            print(f"     Speed: {vessel['speed']} knots")
        
        print('\n🛤️  POSSIBLE ROUTES (Leg Candidates):')
        print('-' * 90)
        for leg in request['legCandidates']:
            print(f"   • {leg['originPortId']} → {leg['destinationPortId']}")
            print(f"     Distance: {leg['distance']} nautical miles")
            print(f"     Transit Time: {leg['transitTime']}")
        
        print('\n📊 CARGO DEMANDS:')
        print('-' * 90)
        for demand in request['commodityDemands']:
            print(f"   • {demand['originPortId']} → {demand['destinationPortId']}")
            print(f"     Demand: {demand['demandInTeu']} TEU")
            print(f"     Revenue: ${demand['revenue']:,}")
            print(f"     Max Transit: {demand['maxTransitTime']}")
        
        print('\n💡 WHAT THE API WILL OPTIMIZE:')
        print('-' * 90)
        print('   1. Which vessel class to use for each route')
        print('   2. Which routes to activate')
        print('   3. How to schedule vessels')
        print('   4. How to route cargo to maximize profit')
        print('   5. Balance between operating costs and revenue')
        
        print('\n📝 FULL REQUEST JSON:')
        print('-' * 90)
        print(json.dumps(request, indent=2))
        
        print('='*90)
    
    def explain_vs_local_ortools(self):
        """Compare Cloud API vs Local OR-Tools"""
        print('\n' + '='*90)
        print('⚖️  CLOUD API vs LOCAL OR-TOOLS')
        print('='*90)
        
        print('\n🌐 GOOGLE CLOUD OPTIMIZATION API:')
        print('-' * 90)
        print('   ✅ PROS:')
        print('      • No installation needed')
        print('      • Scales to massive problems (1000s of variables)')
        print('      • Google\'s powerful servers do the computation')
        print('      • Pre-built for specific problems (shipping, routing)')
        print('      • Automatic updates and improvements')
        print('      • REST API - use from any language')
        print()
        print('   ❌ CONS:')
        print('      • Costs money (pay per API call)')
        print('      • Requires internet connection')
        print('      • Need Google Cloud account')
        print('      • Less flexible than custom code')
        print('      • Data sent to Google servers')
        
        print('\n💻 LOCAL OR-TOOLS (What we\'ve been using):')
        print('-' * 90)
        print('   ✅ PROS:')
        print('      • Completely FREE')
        print('      • Works offline')
        print('      • Full control and customization')
        print('      • Data stays on your machine')
        print('      • Learn the fundamentals')
        print('      • Open source')
        print()
        print('   ❌ CONS:')
        print('      • Limited by your computer\'s power')
        print('      • Need to write more code')
        print('      • Harder for very large problems')
        print('      • You maintain the code')
        
        print('\n🎯 WHEN TO USE WHICH?')
        print('-' * 90)
        print('   USE CLOUD API WHEN:')
        print('      • Very large-scale problems (enterprise)')
        print('      • Need guaranteed performance')
        print('      • Building production systems')
        print('      • Budget available')
        print('      • Specific problem types (shipping, routing)')
        print()
        print('   USE LOCAL OR-TOOLS WHEN:')
        print('      • Learning OR concepts')
        print('      • Small to medium problems')
        print('      • Budget constraints')
        print('      • Custom optimization needs')
        print('      • Data privacy important')
        print('      • Building prototypes')
        
        print('='*90)
    
    def show_pricing(self):
        """Show pricing information"""
        print('\n' + '='*90)
        print('💰 GOOGLE CLOUD OPTIMIZATION API PRICING')
        print('='*90)
        
        print('\n📊 COST STRUCTURE:')
        print('-' * 90)
        print('   • Charged per API request')
        print('   • Based on problem complexity')
        print('   • Free tier available (limited requests)')
        print('   • Enterprise pricing for high volume')
        
        print('\n💡 ESTIMATED COSTS (Approximate):')
        print('-' * 90)
        print('   • Small problem (<100 variables): $0.01 - $0.10 per request')
        print('   • Medium problem (100-1000 variables): $0.10 - $1.00 per request')
        print('   • Large problem (>1000 variables): $1.00 - $10.00 per request')
        print()
        print('   Note: These are estimates. Check Google Cloud Pricing for exact rates.')
        
        print('\n🆓 FREE ALTERNATIVES:')
        print('-' * 90)
        print('   1. Local OR-Tools (what we\'re using) - 100% FREE')
        print('   2. PuLP - Free Python library')
        print('   3. COIN-OR - Free open-source solvers')
        print('   4. Academic licenses for Gurobi/CPLEX')
        
        print('='*90)
    
    def show_setup_steps(self):
        """Show how to set up the API"""
        print('\n' + '='*90)
        print('🔧 HOW TO SET UP GOOGLE CLOUD OPTIMIZATION API')
        print('='*90)
        
        print('\n📝 STEP-BY-STEP SETUP:')
        print('-' * 90)
        print('\n1️⃣  CREATE GOOGLE CLOUD ACCOUNT:')
        print('   • Go to: https://console.cloud.google.com')
        print('   • Sign up (free $300 credit for new users)')
        print('   • Create a new project')
        
        print('\n2️⃣  ENABLE THE API:')
        print('   • In Cloud Console, go to "APIs & Services"')
        print('   • Click "Enable APIs and Services"')
        print('   • Search for "Cloud Optimization API"')
        print('   • Click "Enable"')
        
        print('\n3️⃣  CREATE CREDENTIALS:')
        print('   • Go to "APIs & Services" > "Credentials"')
        print('   • Click "Create Credentials" > "API Key"')
        print('   • Copy the API key')
        print('   • (Better: Create Service Account for production)')
        
        print('\n4️⃣  INSTALL GOOGLE CLIENT LIBRARY:')
        print('   pip install google-cloud-optimization')
        
        print('\n5️⃣  USE IN PYTHON:')
        print('''
   from google.cloud import optimization_v1
   
   client = optimization_v1.OptimizationClient()
   
   request = optimization_v1.DesignShippingNetworkRequest(
       request_id="my-request",
       ports=[...],
       vessel_classes=[...],
       # ... other parameters
   )
   
   response = client.design_shipping_network(request=request)
   print(response)
        ''')
        
        print('\n6️⃣  ALTERNATIVE: USE REST API:')
        print('''
   import requests
   
   url = "https://optimization.googleapis.com/v1/shipping:designShippingNetwork"
   headers = {"Authorization": f"Bearer {api_key}"}
   
   response = requests.post(url, json=request_data, headers=headers)
   result = response.json()
        ''')
        
        print('='*90)


def main():
    print('\n' + '='*90)
    print('🌐 MODULE 9: GOOGLE CLOUD OPTIMIZATION API')
    print('='*90)
    print('\nUnderstanding Google\'s Cloud-Based Optimization Service')
    
    api = GoogleCloudOptimizationAPI()
    
    # Explain API structure
    api.explain_api_structure()
    
    # Show sample request
    api.display_sample_request()
    
    # Compare with local OR-Tools
    api.explain_vs_local_ortools()
    
    # Show pricing
    api.show_pricing()
    
    # Show setup steps
    api.show_setup_steps()
    
    print('\n' + '='*90)
    print('🎓 KEY TAKEAWAYS')
    print('='*90)
    
    print('\n✅ WHAT YOU LEARNED:')
    print('-' * 90)
    print('   • Google offers cloud-based optimization APIs')
    print('   • Shipping Network Design API for large-scale logistics')
    print('   • REST API - can use from any programming language')
    print('   • Solves complex problems: port selection, vessel deployment, scheduling')
    print('   • Costs money but scales to enterprise problems')
    
    print('\n💡 FOR YOUR LEARNING:')
    print('-' * 90)
    print('   • STICK WITH LOCAL OR-TOOLS for now (free + learning)')
    print('   • Cloud API is for production/enterprise use')
    print('   • All concepts you learned apply to both')
    print('   • Master local OR-Tools first, then explore Cloud API')
    
    print('\n🚀 NEXT STEPS:')
    print('-' * 90)
    print('   1. Complete all local OR-Tools modules (1-8)')
    print('   2. Build projects with local OR-Tools')
    print('   3. Get comfortable with optimization concepts')
    print('   4. THEN explore Cloud API for large-scale problems')
    
    print('\n💼 CAREER PERSPECTIVE:')
    print('-' * 90)
    print('   • Companies use BOTH local and cloud solutions')
    print('   • Knowing local OR-Tools shows you understand fundamentals')
    print('   • Cloud API knowledge shows you can scale')
    print('   • Best combination: Strong fundamentals + Cloud experience')
    
    print('\n📚 RESOURCES:')
    print('-' * 90)
    print('   • Cloud API Docs: https://developers.google.com/optimization')
    print('   • Local OR-Tools: https://developers.google.com/optimization/install')
    print('   • Google Cloud Console: https://console.cloud.google.com')
    
    print('='*90 + '\n')


if __name__ == '__main__':
    main()
