from flask import Flask, render_template, request
from graph import Graph
from dijkstra import dijkstra
from route_optimizer import reconstruct_path

app = Flask(__name__)

def build_city():
    g = Graph()

    stops = [
        "Miyapur",
        "KPHB",
        "Ameerpet",
        "Begumpet",
        "Secunderabad",
        "Hitech City"
    ]

    for s in stops:
        g.add_stop(s)

    # Bus routes
    g.add_route("Miyapur", "KPHB", 12, "Bus")
    g.add_route("KPHB", "Ameerpet", 15, "Bus")
    g.add_route("Ameerpet", "Begumpet", 6, "Bus")
    g.add_route("Begumpet", "Secunderabad", 10, "Bus")

    # Metro routes
    g.add_route("Miyapur", "Ameerpet", 18, "Metro")
    g.add_route("Ameerpet", "Hitech City", 14, "Metro")
    g.add_route("Hitech City", "Secunderabad", 20, "Metro")

    # Mixed connectivity
    g.add_route("KPHB", "Hitech City", 10, "Bus")

    return g

# Build graph once
city = build_city()

@app.route("/", methods=["GET", "POST"])
def index():
    route = None
    time = None

    if request.method == "POST":
        start = request.form["start"]
        end = request.form["end"]

        dist, parent = dijkstra(city.graph, start)
        route = reconstruct_path(parent, start, end)
        time = dist[end]

    return render_template(
        "index.html",
        stops=city.graph.keys(),
        route=route,
        time=time
    )

if __name__ == "__main__":
    app.run(debug=True)
