"""
MODULE 8: MAP VISUALIZATION FOR DELIVERY TRACKING
==================================================

VISUAL REPRESENTATION: See delivery boys and customers on actual map!

This module creates interactive maps showing:
1. Dark store location
2. Customer location
3. All delivery boys with real-time positions
4. Optimal route visualization
5. Distance circles

Uses Folium library for interactive maps (like Google Maps)
"""

import folium
from folium import plugins
import webbrowser
import os
import math

class DeliveryMapVisualizer:
    """Create interactive maps for delivery tracking"""
    
    def __init__(self):
        # Dark store (Koramangala, Bangalore)
        self.dark_store = {
            'name': 'Blinkit Dark Store',
            'lat': 12.9352,
            'lon': 77.6245
        }
        
        # Customer location
        self.customer = {
            'name': 'Customer - Rahul',
            'lat': 12.9420,
            'lon': 77.6310,
            'order': 'Teddy Bear'
        }
        
        # Delivery boys with GPS coordinates
        self.delivery_boys = [
            {'id': 'DB001', 'name': 'Rahul', 'lat': 12.9380, 'lon': 77.6280, 
             'status': 'available', 'rating': 4.8, 'distance': 0},
            {'id': 'DB002', 'name': 'Amit', 'lat': 12.9320, 'lon': 77.6200, 
             'status': 'available', 'rating': 4.5, 'distance': 0},
            {'id': 'DB003', 'name': 'Priya', 'lat': 12.9400, 'lon': 77.6300, 
             'status': 'available', 'rating': 4.9, 'distance': 0},
            {'id': 'DB004', 'name': 'Vikram', 'lat': 12.9280, 'lon': 77.6150, 
             'status': 'busy', 'rating': 4.7, 'distance': 0},
            {'id': 'DB005', 'name': 'Sneha', 'lat': 12.9450, 'lon': 77.6350, 
             'status': 'available', 'rating': 4.6, 'distance': 0},
        ]
        
        # Calculate distances
        for db in self.delivery_boys:
            db['distance'] = self._haversine(
                db['lat'], db['lon'],
                self.customer['lat'], self.customer['lon']
            )
    
    def _haversine(self, lat1, lon1, lat2, lon2):
        """Calculate distance between two GPS points"""
        R = 6371
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        return R * c
    
    def create_delivery_map(self):
        """Create interactive map showing all locations"""
        
        # Center map on customer location
        m = folium.Map(
            location=[self.customer['lat'], self.customer['lon']],
            zoom_start=14,
            tiles='OpenStreetMap'
        )
        
        # Add dark store marker (blue)
        folium.Marker(
            location=[self.dark_store['lat'], self.dark_store['lon']],
            popup=f"<b>{self.dark_store['name']}</b><br>Dark Store",
            tooltip="Dark Store",
            icon=folium.Icon(color='blue', icon='home', prefix='fa')
        ).add_to(m)
        
        # Add customer marker (red)
        folium.Marker(
            location=[self.customer['lat'], self.customer['lon']],
            popup=f"<b>{self.customer['name']}</b><br>Order: {self.customer['order']}",
            tooltip="Customer Location",
            icon=folium.Icon(color='red', icon='user', prefix='fa')
        ).add_to(m)
        
        # Add delivery boys markers
        for db in self.delivery_boys:
            # Color based on status
            color = 'green' if db['status'] == 'available' else 'gray'
            
            # Create popup with details
            popup_html = f"""
            <div style="font-family: Arial; width: 200px;">
                <h4 style="margin: 0;">{db['name']} ({db['id']})</h4>
                <hr style="margin: 5px 0;">
                <b>Status:</b> {db['status'].upper()}<br>
                <b>Rating:</b> ⭐ {db['rating']}/5.0<br>
                <b>Distance:</b> {db['distance']:.2f} km<br>
                <b>GPS:</b> ({db['lat']:.4f}, {db['lon']:.4f})
            </div>
            """
            
            folium.Marker(
                location=[db['lat'], db['lon']],
                popup=folium.Popup(popup_html, max_width=250),
                tooltip=f"{db['name']} - {db['distance']:.2f} km",
                icon=folium.Icon(
                    color=color,
                    icon='motorcycle' if db['status'] == 'available' else 'ban',
                    prefix='fa'
                )
            ).add_to(m)
            
            # Draw line from delivery boy to customer (only for available)
            if db['status'] == 'available':
                folium.PolyLine(
                    locations=[
                        [db['lat'], db['lon']],
                        [self.customer['lat'], self.customer['lon']]
                    ],
                    color='gray',
                    weight=1,
                    opacity=0.5,
                    dash_array='5'
                ).add_to(m)
        
        # Find nearest available delivery boy
        available = [db for db in self.delivery_boys if db['status'] == 'available']
        if available:
            nearest = min(available, key=lambda x: x['distance'])
            
            # Highlight optimal route
            folium.PolyLine(
                locations=[
                    [nearest['lat'], nearest['lon']],
                    [self.customer['lat'], self.customer['lon']]
                ],
                color='green',
                weight=4,
                opacity=0.8,
                popup=f"Optimal Route: {nearest['name']} → Customer ({nearest['distance']:.2f} km)"
            ).add_to(m)
            
            # Add circle around nearest delivery boy
            folium.Circle(
                location=[nearest['lat'], nearest['lon']],
                radius=200,  # 200 meters
                color='green',
                fill=True,
                fillColor='green',
                fillOpacity=0.2,
                popup=f"Optimal: {nearest['name']}"
            ).add_to(m)
        
        # Add distance circles around customer (1km, 2km, 3km)
        for radius_km in [1, 2, 3]:
            folium.Circle(
                location=[self.customer['lat'], self.customer['lon']],
                radius=radius_km * 1000,  # Convert to meters
                color='blue',
                fill=False,
                weight=1,
                opacity=0.3,
                popup=f"{radius_km} km radius"
            ).add_to(m)
        
        # Add legend
        legend_html = '''
        <div style="position: fixed; 
                    bottom: 50px; right: 50px; width: 220px; height: 200px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:14px; padding: 10px">
        <h4 style="margin-top:0;">Legend</h4>
        <p><i class="fa fa-home" style="color:blue"></i> Dark Store</p>
        <p><i class="fa fa-user" style="color:red"></i> Customer</p>
        <p><i class="fa fa-motorcycle" style="color:green"></i> Available Delivery Boy</p>
        <p><i class="fa fa-ban" style="color:gray"></i> Busy Delivery Boy</p>
        <p style="border-left: 4px solid green; padding-left: 5px;">Optimal Route</p>
        <p style="border-left: 2px dashed gray; padding-left: 5px;">Other Routes</p>
        </div>
        '''
        m.get_root().html.add_child(folium.Element(legend_html))
        
        # Add title
        title_html = '''
        <div style="position: fixed; 
                    top: 10px; left: 50px; width: 400px; height: 60px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:16px; padding: 10px">
        <h3 style="margin:0;">🚀 Real-Time Delivery Tracking</h3>
        <p style="margin:5px 0;">Blinkit - Koramangala, Bangalore</p>
        </div>
        '''
        m.get_root().html.add_child(folium.Element(title_html))
        
        return m
    
    def create_route_optimization_map(self):
        """Create map showing optimal route from dark store to customer"""
        
        # Find optimal delivery boy
        available = [db for db in self.delivery_boys if db['status'] == 'available']
        optimal = min(available, key=lambda x: x['distance'])
        
        # Center map
        m = folium.Map(
            location=[self.dark_store['lat'], self.dark_store['lon']],
            zoom_start=14,
            tiles='OpenStreetMap'
        )
        
        # Dark store
        folium.Marker(
            location=[self.dark_store['lat'], self.dark_store['lon']],
            popup="<b>Dark Store</b><br>Order Pickup Point",
            icon=folium.Icon(color='blue', icon='home', prefix='fa')
        ).add_to(m)
        
        # Optimal delivery boy
        folium.Marker(
            location=[optimal['lat'], optimal['lon']],
            popup=f"<b>{optimal['name']}</b><br>Optimal Delivery Boy<br>Rating: ⭐ {optimal['rating']}",
            icon=folium.Icon(color='green', icon='motorcycle', prefix='fa')
        ).add_to(m)
        
        # Customer
        folium.Marker(
            location=[self.customer['lat'], self.customer['lon']],
            popup=f"<b>Customer</b><br>Delivery Destination",
            icon=folium.Icon(color='red', icon='user', prefix='fa')
        ).add_to(m)
        
        # Route: Delivery Boy → Dark Store → Customer
        route_coords = [
            [optimal['lat'], optimal['lon']],
            [self.dark_store['lat'], self.dark_store['lon']],
            [self.customer['lat'], self.customer['lon']]
        ]
        
        folium.PolyLine(
            locations=route_coords,
            color='green',
            weight=5,
            opacity=0.8,
            popup=f"Delivery Route: {optimal['name']}"
        ).add_to(m)
        
        # Add arrows to show direction
        plugins.AntPath(
            locations=route_coords,
            color='green',
            weight=5,
            opacity=0.6,
            delay=1000
        ).add_to(m)
        
        # Add step markers
        folium.Marker(
            location=[optimal['lat'], optimal['lon']],
            icon=folium.DivIcon(html='<div style="font-size: 20px; color: green;">①</div>')
        ).add_to(m)
        
        folium.Marker(
            location=[self.dark_store['lat'], self.dark_store['lon']],
            icon=folium.DivIcon(html='<div style="font-size: 20px; color: blue;">②</div>')
        ).add_to(m)
        
        folium.Marker(
            location=[self.customer['lat'], self.customer['lon']],
            icon=folium.DivIcon(html='<div style="font-size: 20px; color: red;">③</div>')
        ).add_to(m)
        
        # Calculate distances
        dist_to_store = self._haversine(
            optimal['lat'], optimal['lon'],
            self.dark_store['lat'], self.dark_store['lon']
        )
        dist_to_customer = self._haversine(
            self.dark_store['lat'], self.dark_store['lon'],
            self.customer['lat'], self.customer['lon']
        )
        total_dist = dist_to_store + dist_to_customer
        
        # Add info box
        info_html = f'''
        <div style="position: fixed; 
                    top: 10px; left: 50px; width: 350px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:14px; padding: 15px">
        <h3 style="margin:0; color: green;">✅ Optimal Delivery Route</h3>
        <hr style="margin: 10px 0;">
        <p><b>Delivery Boy:</b> {optimal['name']} (⭐ {optimal['rating']})</p>
        <p><b>Route:</b></p>
        <ol style="margin: 5px 0; padding-left: 20px;">
            <li>Current Location → Dark Store ({dist_to_store:.2f} km)</li>
            <li>Dark Store → Customer ({dist_to_customer:.2f} km)</li>
        </ol>
        <p><b>Total Distance:</b> {total_dist:.2f} km</p>
        <p><b>Estimated Time:</b> {int(total_dist / 25 * 60) + 5} minutes</p>
        </div>
        '''
        m.get_root().html.add_child(folium.Element(info_html))
        
        return m
    
    def save_and_open_map(self, map_obj, filename):
        """Save map to HTML and open in browser"""
        filepath = os.path.join(os.getcwd(), filename)
        map_obj.save(filepath)
        print(f'\n✅ Map saved: {filepath}')
        print(f'🌐 Opening in browser...')
        webbrowser.open('file://' + filepath)
        return filepath


def main():
    print('\n' + '='*90)
    print('🗺️  MODULE 8: MAP VISUALIZATION FOR DELIVERY TRACKING')
    print('='*90)
    print('\nCreating interactive maps with real GPS coordinates...')
    
    visualizer = DeliveryMapVisualizer()
    
    print('\n📍 Creating Map 1: All Delivery Boys + Customer Location')
    print('-' * 90)
    print('This map shows:')
    print('  • Dark store location (blue)')
    print('  • Customer location (red)')
    print('  • All delivery boys (green = available, gray = busy)')
    print('  • Distance lines from each delivery boy to customer')
    print('  • Optimal route highlighted in green')
    print('  • Distance circles (1km, 2km, 3km radius)')
    
    map1 = visualizer.create_delivery_map()
    file1 = visualizer.save_and_open_map(map1, 'delivery_tracking_map.html')
    
    print('\n📍 Creating Map 2: Optimal Delivery Route')
    print('-' * 90)
    print('This map shows:')
    print('  • Complete delivery route with animation')
    print('  • Step 1: Delivery boy current location')
    print('  • Step 2: Pick up from dark store')
    print('  • Step 3: Deliver to customer')
    print('  • Total distance and estimated time')
    
    map2 = visualizer.create_route_optimization_map()
    file2 = visualizer.save_and_open_map(map2, 'optimal_route_map.html')
    
    print('\n' + '='*90)
    print('🎓 KEY FEATURES:')
    print('='*90)
    print('\n✓ Interactive maps (zoom, pan, click markers)')
    print('✓ Real GPS coordinates from Bangalore')
    print('✓ Visual distance comparison')
    print('✓ Optimal route highlighting')
    print('✓ Animated route with direction arrows')
    print('✓ Detailed popups with delivery boy info')
    print('✓ Distance circles for reference')
    
    print('\n💡 HOW TO USE:')
    print('-' * 90)
    print('1. Maps opened automatically in your browser')
    print('2. Click on markers to see details')
    print('3. Zoom in/out to see more detail')
    print('4. Compare distances visually')
    print('5. See why optimal ≠ nearest')
    
    print('\n🔧 TECHNICAL DETAILS:')
    print('-' * 90)
    print('• Library: Folium (Python wrapper for Leaflet.js)')
    print('• Map Tiles: OpenStreetMap')
    print('• Coordinates: Real Bangalore locations')
    print('• Distance: Haversine formula')
    print('• Visualization: HTML + JavaScript')
    
    print('\n📊 REAL-WORLD APPLICATIONS:')
    print('-' * 90)
    print('• Swiggy/Zomato: Live delivery tracking')
    print('• Uber/Ola: Driver location on map')
    print('• Amazon: Package tracking')
    print('• Blinkit: 10-minute delivery tracking')
    
    print('\n💼 PORTFOLIO TIP:')
    print('-' * 90)
    print('Add these maps to your GitHub README!')
    print('Recruiters love visual demonstrations.')
    print('Shows you can build production-ready features.')
    
    print('='*90 + '\n')


if __name__ == '__main__':
    main()
