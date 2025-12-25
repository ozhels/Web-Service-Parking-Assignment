from flask import Flask, jsonify, request

app = Flask(__name__)

# Data Mockup (Simulasi Database Sistem Parkir)
parking_slots = [
    {"id": 1, "code": "A1", "status": "available", "type": "VIP"},
    {"id": 2, "code": "A2", "status": "occupied", "type": "Regular"}
]

# 1. READ (Get All Slots)
@app.route('/api/slots', methods=['GET'])
def get_slots():
    return jsonify({"message": "Success", "data": parking_slots})

# 2. CREATE (Add New Slot)
@app.route('/api/slots', methods=['POST'])
def add_slot():
    new_slot = request.get_json()
    parking_slots.append(new_slot)
    return jsonify({"message": "Slot created", "data": new_slot}), 201

# 3. UPDATE (Update Status - Simulasi Kendaraan Masuk)
@app.route('/api/slots/<string:code>', methods=['PUT'])
def update_slot(code):
    data = request.get_json()
    for slot in parking_slots:
        if slot['code'] == code:
            slot['status'] = data['status']
            return jsonify({"message": "Slot updated", "data": slot})
    return jsonify({"message": "Slot not found"}), 404

# 4. DELETE (Hapus Slot)
@app.route('/api/slots/<string:code>', methods=['DELETE'])
def delete_slot(code):
    global parking_slots
    parking_slots = [s for s in parking_slots if s['code'] != code]
    return jsonify({"message": "Slot deleted"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)