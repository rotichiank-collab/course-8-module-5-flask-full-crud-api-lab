from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# Task 1 - Define the Problem
# Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    # Task 2 - Design and Develop the Code: Get JSON data from request
    data = request.get_json()
    
    # Task 3 - Implement the Loop and Process Each Element
    # Generate a new ID (max ID + 1)
    new_id = max([event.id for event in events]) + 1 if events else 1
    
    # Task 4 - Return and Handle Results
    # Create new event and add to list
    new_event = Event(new_id, data["title"])
    events.append(new_event)
    return jsonify(new_event.to_dict()), 201

# Task 1 - Define the Problem
# Update the title of an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    # Task 2 - Design and Develop the Code: Find the event
    event = next((e for e in events if e.id == event_id), None)
    
    # Task 3 - Implement the Loop and Process Each Element
    if event is None:
        return jsonify({"error": "Event not found"}), 404
    
    # Task 4 - Return and Handle Results
    # Update the event title
    data = request.get_json()
    event.title = data["title"]
    return jsonify(event.to_dict()), 200

# Task 1 - Define the Problem
# Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    # Task 2 - Design and Develop the Code: Find the event
    event = next((e for e in events if e.id == event_id), None)
    
    # Task 3 - Implement the Loop and Process Each Element
    if event is None:
        return jsonify({"error": "Event not found"}), 404
    
    # Task 4 - Return and Handle Results
    # Remove the event from the list
    events.remove(event)
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)
