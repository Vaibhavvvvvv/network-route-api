# Network Route Optimization API

A RESTful API built with **Flask** that models a network of servers and connections and calculates the **shortest route between nodes based on latency**.

The system allows users to:

* Create network nodes (servers)
* Create edges (connections between servers)
* Compute the shortest path between servers using **Dijkstra’s algorithm**
* Store and query route history
* Manage nodes and edges

---

# Tech Stack

* **Python**
* **Flask**
* **SQLAlchemy**
* **SQLite**
* **Dijkstra Shortest Path Algorithm**

---

# Project Structure

```
network-route-api/
│
├── app.py              # Flask application entry point
├── config.py           # Application configuration
├── extensions.py       # SQLAlchemy initialization
├── models.py           # Database models
├── routes.py           # API endpoints
├── algorithm.py        # Shortest path algorithm implementation
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── network.db          # SQLite database (created automatically)
```

---

# Installation & Setup

## 1. Clone or download the project

```
git clone <repository-url>
cd network-route-api
```

## 2. Create a virtual environment

```
python -m venv .venv
```

Activate it:

### Windows

```
.venv\Scripts\activate
```

### Mac/Linux

```
source .venv/bin/activate
```

---

## 3. Install dependencies

```
pip install -r requirements.txt
```

---

## 4. Run the application

```
python app.py
```

The server will start at:

```
http://127.0.0.1:5000
```

---

# Database

The application uses **SQLite**.

The database file is automatically created as:

```
network.db
```

Tables:

* `Node`
* `Edge`
* `RouteHistory`

---

# API Endpoints

## 1. Add Node

Create a new server node.

**Endpoint**

```
POST /nodes
```

**Request**

```json
{
  "name": "ServerA"
}
```

**Response**

```json
{
  "id": 1,
  "name": "ServerA"
}
```

---

# 2. Get All Nodes

**Endpoint**

```
GET /nodes
```

**Response**

```json
[
  {"id": 1, "name": "ServerA"},
  {"id": 2, "name": "ServerB"}
]
```

---

# 3. Add Edge

Create a connection between two nodes.

**Endpoint**

```
POST /edges
```

**Request**

```json
{
  "source": "ServerA",
  "destination": "ServerB",
  "latency": 12.5
}
```

**Response**

```json
{
  "id": 1,
  "source": "ServerA",
  "destination": "ServerB",
  "latency": 12.5
}
```

---

# 4. Get All Edges

**Endpoint**

```
GET /edges
```

**Response**

```json
[
  {
    "id": 1,
    "source": "ServerA",
    "destination": "ServerB",
    "latency": 12.5
  }
]
```

---

# 5. Get Shortest Route

Computes the shortest path between two nodes using **Dijkstra’s algorithm**.

**Endpoint**

```
POST /routes/shortest
```

**Request**

```json
{
  "source": "ServerA",
  "destination": "ServerD"
}
```

**Response**

```json
{
  "total_latency": 27.5,
  "path": ["ServerA", "ServerB", "ServerC", "ServerD"]
}
```

If no path exists:

```json
{
  "error": "No path exists between ServerA and ServerD"
}
```

---

# 6. Get Route History

Retrieve previous route queries.

**Endpoint**

```
GET /routes/history
```

Optional query parameters:

```
source
destination
limit
date_from
date_to
```

**Example**

```
GET /routes/history?source=ServerA
```

**Response**

```json
[
  {
    "id": 1,
    "source": "ServerA",
    "destination": "ServerD",
    "total_latency": 27.5,
    "path": ["ServerA","ServerB","ServerC","ServerD"],
    "created_at": "2026-03-17T15:30:00"
  }
]
```

---

# 7. Delete Node

```
DELETE /nodes/{id}
```

Example:

```
DELETE /nodes/1
```

---

# 8. Delete Edge

```
DELETE /edges/{id}
```

Example:

```
DELETE /edges/1
```

---

# Algorithm

The shortest route is computed using **Dijkstra’s Algorithm**, which finds the minimum total latency between two nodes in a weighted graph.

Steps:

1. Build a graph from the stored edges
2. Use a priority queue to explore nodes
3. Track the shortest latency
4. Return the optimal path

---

# Testing the API

You can test the APIs using:

* Postman
* curl
* PyCharm HTTP client

Example curl request:

```
curl -X POST http://127.0.0.1:5000/nodes \
-H "Content-Type: application/json" \
-d '{"name":"ServerA"}'
```

---

# Future Improvements

* Authentication
* Swagger / OpenAPI documentation
* Graph visualization
* Docker support
* Edge validation for existing nodes

---

# Author

Backend assignment implementation using **Flask and SQLAlchemy**.
