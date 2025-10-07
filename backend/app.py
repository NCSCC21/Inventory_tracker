from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# In-memory DB (temporary for simplicity)
inventory = [
    {"id": 1, "item": "Laptop", "quantity": 5},
    {"id": 2, "item": "Mouse", "quantity": 15}
]

@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(inventory)

@app.route('/items', methods=['POST'])
def add_item():
    data = request.json
    new_item = {
        "id": len(inventory) + 1,
        "item": data["item"],
        "quantity": data["quantity"]
    }
    inventory.append(new_item)
    return jsonify({"message": "Item added"}), 201

@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.json
    for item in inventory:
        if item['id'] == item_id:
            item['quantity'] = data['quantity']
            return jsonify({"message": "Item updated"})
    return jsonify({"error": "Item not found"}), 404

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global inventory
    inventory = [i for i in inventory if i['id'] != item_id]
    return jsonify({"message": "Item deleted"})

if __name__ == '__main__':
    app.run(debug=True)
