import graphhopper.nav
import config

print(" TESTING GRAPHHOPPER NAVIGATION")
route = graphhopper.nav.get_route(config.DEFAULT_START_LAT, config.DEFAULT_START_LON, config.DEFAULT_END_LAT, config.DEFAULT_END_LON)

if route:
    print('GRAPHHOPPER IS WORKING!')
    distance = route['paths'][0]['distance'] / 1000
    time_minutes = route['paths'][0]['time'] / 1000 / 60
    print(f'Route distance: {distance:.2f} km')
    print(f'Estimated time: {time_minutes:.1f} minutes')
    print(' Your pedestrian navigation system is READY!')
else:
    print(' Something went wrong')