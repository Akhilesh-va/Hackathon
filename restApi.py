from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
items = [
    {'id': 1, 'name': 'Item 1', 'description': 'First item'},
    {'id': 2, 'name': 'Item 2', 'description': 'Second item'}
]

# GET all items
@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify(items)

# GET single item
@app.route('/api/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id'] == item_id), None)
    if item:
        return jsonify(item)
    return jsonify({'error': 'Item not found'}), 404

# POST new item
@app.route('/api/items', methods=['POST'])
def create_item():
    new_item = {
        'id': len(items) + 1,
        'name': request.json.get('name'),
        'description': request.json.get('description')
    }
    items.append(new_item)
    return jsonify(new_item), 201

# PUT update item
@app.route('/api/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    item = next((item for item in items if item['id'] == item_id), None)
    if item:
        item['name'] = request.json.get('name', item['name'])
        item['description'] = request.json.get('description', item['description'])
        return jsonify(item)
    return jsonify({'error': 'Item not found'}), 404

# DELETE item
@app.route('/api/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item['id'] != item_id]
    return jsonify({'message': 'Item deleted'}), 200

if __name__ == '__main__':
    app.run(debug=True)