from flask import Blueprint, request, jsonify
from models import Node, Edge, RouteHistory
from extensions import db
from algo import shortest_path

routes = Blueprint("routes", __name__)


@routes.route("/")
def home():
    return {"message": "API running"}


@routes.route("/nodes", methods=["POST"])
def add_node():
    data = request.json
    name = data.get("name")

    if not name:
        return jsonify({"error": "Name required"}), 400

    existing = Node.query.filter_by(name=name).first()
    if existing:
        return jsonify({"error": "Node already exists"}), 400

    node = Node(name=name)
    db.session.add(node)
    db.session.commit()

    return jsonify({
        "id": node.id,
        "name": node.name
    }), 201

@routes.route("/edges", methods=["POST"])
def add_edge():
    data = request.json

    source = data.get("source")
    destination = data.get("destination")
    latency = data.get("latency")

    if not source or not destination or latency is None:
        return jsonify({"error": "Invalid input"}), 400

    edge = Edge(
        source=source,
        destination=destination,
        latency=latency
    )

    db.session.add(edge)
    db.session.commit()

    return jsonify({
        "id": edge.id,
        "source": edge.source,
        "destination": edge.destination,
        "latency": edge.latency
    }), 201



@routes.route("/routes/shortest", methods=["POST"])
def get_shortest_route():
    data = request.json

    source = data.get("source")
    destination = data.get("destination")

    edges = Edge.query.all()

    total_latency, path = shortest_path(edges, source, destination)

    if not path:
        return jsonify({
            "error": f"No path exists between {source} and {destination}"
        }), 404

    history = RouteHistory(
        source=source,
        destination=destination,
        total_latency=total_latency,
        path=str(path)
    )

    db.session.add(history)
    db.session.commit()

    return jsonify({
        "total_latency": total_latency,
        "path": path
    })


@routes.route("/routes/history", methods=["GET"])
def get_route_history():
    source = request.args.get("source")
    destination = request.args.get("destination")
    limit = request.args.get("limit", type=int)
    date_from = request.args.get("date_from")
    date_to = request.args.get("date_to")

    query = RouteHistory.query

    if source:
        query = query.filter_by(source=source)

    if destination:
        query = query.filter_by(destination=destination)

    if date_from:
        query = query.filter(RouteHistory.created_at >= date_from)

    if date_to:
        query = query.filter(RouteHistory.created_at <= date_to)

    if limit:
        query = query.limit(limit)

    results = query.all()

    return jsonify([
        {
            "id": r.id,
            "source": r.source,
            "destination": r.destination,
            "total_latency": r.total_latency,
            "path": eval(r.path),
            "created_at": r.created_at.isoformat()
        }
        for r in results
    ])


@routes.route("/nodes", methods=["GET"])
def get_nodes():
    nodes = Node.query.all()

    return jsonify([
        {
            "id": n.id,
            "name": n.name
        }
        for n in nodes
    ])


@routes.route("/edges", methods=["GET"])
def get_edges():
    edges = Edge.query.all()

    return jsonify([
        {
            "id": e.id,
            "source": e.source,
            "destination": e.destination,
            "latency": e.latency
        }
        for e in edges
    ])


@routes.route("/nodes/<int:id>", methods=["DELETE"])
def delete_node(id):
    node = Node.query.get(id)

    if not node:
        return jsonify({"error": "Node not found"}), 404

    db.session.delete(node)
    db.session.commit()

    return jsonify({"message": "Node deleted"})

@routes.route("/edges/<int:id>", methods=["DELETE"])
def delete_edge(id):
    edge = Edge.query.get(id)

    if not edge:
        return jsonify({"error": "Edge not found"}), 404

    db.session.delete(edge)
    db.session.commit()

    return jsonify({"message": "Edge deleted"})