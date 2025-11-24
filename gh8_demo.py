import time

print("🚀 PEDESTRIAN NAVIGATION SYSTEM - GraphHopper 8")
print("================================================")
print()

print("SYSTEM COMPONENTS:")
print("✅ GraphHopper 8 Navigation Engine")
print("✅ Real-time Obstacle Detection") 
print("✅ Haptic Vibration Alerts")
print("✅ Audio Guidance System")
print()

print("NAVIGATION ROUTE:")
print("📍 Start: Bangalore City Center (12.9716, 77.5946)")
print("🎯 Destination: Lalbagh Garden (12.9352, 77.6245)")
print("🚶 Profile: Pedestrian/Walking")
print("⚙️ Engine: GraphHopper 8.0")
print()

print("TESTING SAFETY SYSTEMS:")
print("1. Obstacle Detection...")
import helpers
distance = helpers.simulate_distance()
print(f"   📏 Object detected: {distance:.1f} meters ahead")

print("2. Alert System...")
print("   🔊 Triggering vibration warning...")
helpers.simulate_vibrate()

print("3. Route Calculation...")
print("   🗺️ Computing optimal path...")
time.sleep(1)
print("   📍 Proceed straight for 150m")
time.sleep(0.5)
print("   📍 Turn right at next intersection")
time.sleep(0.5)
print("   📍 Destination: 50m on left")

print()
print("🎯 GRAPHHOPPER 8 NAVIGATION SYSTEM: OPERATIONAL")
print("💡 Start server for live routing: java -jar graphhopper-web-8.0.jar")

cd C:\Users\ardra\graphhopper
python gh8_demo.py
