import time, threading
from geopy.distance import geodesic

ROUTES = {
    "Karnataka → Tamil Nadu": [(12.97,77.59),(11.01,76.95),(10.79,78.70)],
    "Maharashtra → Gujarat": [(19.07,72.87),(21.17,72.83),(23.02,72.57)]
}

def start_tracking(map_widget, route_name, info):
    route = ROUTES[route_name]
    map_widget.set_position(*route[0])
    map_widget.set_zoom(6)

    map_widget.set_path(route, color="blue", width=4)
    marker = map_widget.set_marker(*route[0], text="🚚 Truck")

    distance = sum(geodesic(route[i], route[i+1]).km
                   for i in range(len(route)-1))

    eta = distance / 60   # assuming avg speed 60
    info.config(text=f"Distance: {distance:.1f} km | ETA: {eta:.1f} hrs")

    def move():
        for lat, lon in route:
            marker.set_position(lat, lon)
            time.sleep(1.5)

    threading.Thread(target=move, daemon=True).start()
