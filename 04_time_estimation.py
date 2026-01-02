"""
MODULE 4: DELIVERY TIME ESTIMATION SYSTEM
==========================================

THE MAGIC: How does Blinkit show "Delivery in 12 minutes" instantly?

ANSWER: Mathematical models + Historical data + Real-time factors

COMPONENTS:
1. Distance calculation (Haversine formula)
2. Traffic prediction (time-of-day, historical patterns)
3. Preparation time (picking items from dark store)
4. Delivery boy availability
5. Weather conditions
6. Historical delivery data

This is where OR meets ML!
"""

import numpy as np
from datetime import datetime, timedelta
import math

class DeliveryTimeEstimator:
    def __init__(self):
        # Base parameters
        self.avg_speed_no_traffic = 25  # km/h
        self.avg_picking_time = 3  # minutes
        self.avg_handover_time = 2  # minutes
        
        # Traffic multipliers by time of day
        self.traffic_patterns = {
            'early_morning': 1.0,   # 5 AM - 8 AM
            'morning_rush': 1.8,    # 8 AM - 11 AM
            'afternoon': 1.3,       # 11 AM - 5 PM
            'evening_rush': 2.0,    # 5 PM - 9 PM
            'night': 1.1            # 9 PM - 5 AM
        }
        
        # Weather impact
        self.weather_multipliers = {
            'clear': 1.0,
            'cloudy': 1.1,
            'light_rain': 1.4,
            'heavy_rain': 1.8,
            'storm': 2.5
        }
        
        # Historical data (simulated)
        self.historical_deliveries = self._generate_historical_data()
    
    def _generate_historical_data(self):
        """Generate simulated historical delivery data"""
        np.random.seed(42)
        data = []
        
        for _ in range(1000):
            distance = np.random.uniform(0.5, 8.0)  # km
            actual_time = distance / 20 * 60 + np.random.normal(5, 2)  # minutes
            data.append({'distance': distance, 'time': actual_time})
        
        return data
    
    def calculate_distance(self, lat1, lon1, lat2, lon2):
        """Calculate distance using Haversine formula"""
        R = 6371  # Earth's radius in km
        
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
    
    def get_traffic_multiplier(self, current_time=None):
        """Get traffic multiplier based on time of day"""
        if current_time is None:
            current_time = datetime.now()
        
        hour = current_time.hour
        
        if 5 <= hour < 8:
            return self.traffic_patterns['early_morning'], 'early_morning'
        elif 8 <= hour < 11:
            return self.traffic_patterns['morning_rush'], 'morning_rush'
        elif 11 <= hour < 17:
            return self.traffic_patterns['afternoon'], 'afternoon'
        elif 17 <= hour < 21:
            return self.traffic_patterns['evening_rush'], 'evening_rush'
        else:
            return self.traffic_patterns['night'], 'night'
    
    def estimate_delivery_time(self, dark_store_loc, customer_loc, 
                               weather='clear', order_items=3, current_time=None):
        """
        Comprehensive delivery time estimation
        
        Formula:
        Total Time = Picking Time + Travel Time + Handover Time + Buffer
        
        Travel Time = (Distance / Speed) × Traffic Multiplier × Weather Multiplier
        """
        
        # Calculate distance
        distance = self.calculate_distance(
            dark_store_loc['lat'], dark_store_loc['lon'],
            customer_loc['lat'], customer_loc['lon']
        )
        
        # Picking time (depends on number of items)
        picking_time = self.avg_picking_time + (order_items * 0.3)
        
        # Get traffic conditions
        traffic_mult, traffic_period = self.get_traffic_multiplier(current_time)
        
        # Get weather impact
        weather_mult = self.weather_multipliers.get(weather, 1.0)
        
        # Calculate travel time
        base_travel_time = (distance / self.avg_speed_no_traffic) * 60  # minutes
        adjusted_travel_time = base_travel_time * traffic_mult * weather_mult
        
        # Handover time
        handover_time = self.avg_handover_time
        
        # Add buffer (10% for uncertainties)
        buffer = (picking_time + adjusted_travel_time + handover_time) * 0.1
        
        # Total time
        total_time = picking_time + adjusted_travel_time + handover_time + buffer
        
        # Round to nearest minute
        total_time = math.ceil(total_time)
        
        # Calculate confidence interval using historical data
        confidence = self._calculate_confidence(distance, total_time)
        
        return {
            'estimated_time': total_time,
            'distance': distance,
            'picking_time': picking_time,
            'travel_time': adjusted_travel_time,
            'handover_time': handover_time,
            'buffer': buffer,
            'traffic_period': traffic_period,
            'traffic_multiplier': traffic_mult,
            'weather_multiplier': weather_mult,
            'confidence': confidence,
            'eta': datetime.now() + timedelta(minutes=total_time) if current_time is None else current_time + timedelta(minutes=total_time)
        }
    
    def _calculate_confidence(self, distance, estimated_time):
        """Calculate confidence level based on historical data"""
        # Find similar historical deliveries
        similar = [d for d in self.historical_deliveries 
                   if abs(d['distance'] - distance) < 1.0]
        
        if not similar:
            return 0.85
        
        # Calculate variance
        times = [d['time'] for d in similar]
        variance = np.var(times)
        
        # Lower variance = higher confidence
        if variance < 5:
            return 0.95
        elif variance < 15:
            return 0.90
        elif variance < 30:
            return 0.85
        else:
            return 0.80
    
    def display_estimation(self, result):
        """Display estimation in user-friendly format"""
        print('\n' + '='*80)
        print('⏱️  DELIVERY TIME ESTIMATION')
        print('='*80)
        
        print(f'\n🎯 ESTIMATED DELIVERY TIME: {result["estimated_time"]} minutes')
        print(f'📍 Distance: {result["distance"]:.2f} km')
        print(f'🕐 Expected Arrival: {result["eta"].strftime("%I:%M %p")}')
        print(f'✅ Confidence Level: {result["confidence"]*100:.0f}%')
        
        print('\n📊 TIME BREAKDOWN:')
        print('-' * 80)
        print(f'  Picking items from store:  {result["picking_time"]:.1f} min')
        print(f'  Travel time:                {result["travel_time"]:.1f} min')
        print(f'  Handover to customer:       {result["handover_time"]:.1f} min')
        print(f'  Buffer (uncertainties):     {result["buffer"]:.1f} min')
        print('-' * 80)
        print(f'  TOTAL:                      {result["estimated_time"]} min')
        
        print('\n🚦 CURRENT CONDITIONS:')
        print('-' * 80)
        print(f'  Traffic: {result["traffic_period"].replace("_", " ").title()} '
              f'(×{result["traffic_multiplier"]:.1f})')
        print(f'  Weather Impact: ×{result["weather_multiplier"]:.1f}')
        
        print('='*80 + '\n')


def demo_scenarios():
    """Demonstrate different delivery scenarios"""
    estimator = DeliveryTimeEstimator()
    
    # Dark store location (Koramangala, Bangalore)
    dark_store = {'lat': 12.9352, 'lon': 77.6245}
    
    scenarios = [
        {
            'name': 'Scenario 1: Close delivery, clear weather, morning',
            'customer': {'lat': 12.9450, 'lon': 77.6350},
            'weather': 'clear',
            'items': 2,
            'time': datetime.now().replace(hour=9, minute=30)
        },
        {
            'name': 'Scenario 2: Far delivery, evening rush, light rain',
            'customer': {'lat': 12.9800, 'lon': 77.6800},
            'weather': 'light_rain',
            'items': 5,
            'time': datetime.now().replace(hour=18, minute=30)
        },
        {
            'name': 'Scenario 3: Medium distance, night, clear',
            'customer': {'lat': 12.9200, 'lon': 77.6100},
            'weather': 'clear',
            'items': 3,
            'time': datetime.now().replace(hour=22, minute=0)
        }
    ]
    
    for scenario in scenarios:
        print('\n' + '='*80)
        print(f'📦 {scenario["name"]}')
        print('='*80)
        
        result = estimator.estimate_delivery_time(
            dark_store,
            scenario['customer'],
            weather=scenario['weather'],
            order_items=scenario['items'],
            current_time=scenario['time']
        )
        
        estimator.display_estimation(result)
        
        print('💡 INSIGHTS:')
        print('-' * 80)
        if result['traffic_multiplier'] > 1.5:
            print('  ⚠️  High traffic expected - time may vary')
        if result['weather_multiplier'] > 1.3:
            print('  🌧️  Weather conditions affecting delivery')
        if result['confidence'] > 0.90:
            print('  ✓  High confidence in this estimate')
        print()


def explain_concepts():
    """Explain the mathematical concepts"""
    print('\n' + '='*80)
    print('🎓 HOW TIME ESTIMATION WORKS')
    print('='*80)
    
    print('\n1. DISTANCE CALCULATION:')
    print('   - Haversine formula for lat/lon coordinates')
    print('   - Accounts for Earth\'s curvature')
    print('   - Accurate within 0.5% for short distances')
    
    print('\n2. SPEED MODELING:')
    print('   - Base speed: 25 km/h (city average)')
    print('   - Adjusted by traffic patterns (historical data)')
    print('   - Adjusted by weather conditions')
    
    print('\n3. TIME COMPONENTS:')
    print('   - Picking time: f(number_of_items)')
    print('   - Travel time: distance / adjusted_speed')
    print('   - Handover time: constant (~2 min)')
    print('   - Buffer: 10% for uncertainties')
    
    print('\n4. CONFIDENCE CALCULATION:')
    print('   - Based on historical delivery variance')
    print('   - Similar distance deliveries analyzed')
    print('   - Lower variance = higher confidence')
    
    print('\n5. REAL-TIME UPDATES:')
    print('   - GPS tracking updates ETA continuously')
    print('   - ML models predict delays')
    print('   - Dynamic rerouting if needed')
    
    print('\n6. OR + ML INTEGRATION:')
    print('   - OR: Optimization algorithms (routing, assignment)')
    print('   - ML: Prediction models (traffic, demand, delays)')
    print('   - Together: Powerful real-time decision system')
    
    print('='*80 + '\n')


def main():
    print('\n' + '='*80)
    print('🚀 DELIVERY TIME ESTIMATION SYSTEM')
    print('='*80)
    print('\nThis is how Blinkit/Swiggy shows delivery time INSTANTLY!')
    
    explain_concepts()
    demo_scenarios()
    
    print('\n🎓 KEY LEARNINGS:')
    print('-' * 80)
    print('✓ Time estimation = Distance + Traffic + Weather + Historical data')
    print('✓ Haversine formula for accurate distance calculation')
    print('✓ Traffic patterns learned from historical data')
    print('✓ Confidence intervals for reliability')
    print('✓ Real-time updates using GPS and ML')
    print('✓ This is where OR meets ML!')
    print('='*80 + '\n')


if __name__ == '__main__':
    main()
