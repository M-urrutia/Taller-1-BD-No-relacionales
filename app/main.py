from flask import Flask, request, jsonify
import requests
import shelve
import os

app = Flask(__name__)

DB_FILE = 'data/data.db'
API_URL = 'https://www.swapi.tech/api/people'

# -----------------------
# Helpers
# -----------------------

def open_db():
    return shelve.open(DB_FILE, writeback=False)

def make_key(uid):
    return f"person:{uid}"

def validate_json(required_fields, data):
    if not data:
        return False, "JSON vacío"
    for field in required_fields:
        if field not in data:
            return False, f"Falta campo: {field}"
    return True, None

def db_exists():
    return os.path.exists('data') and len(os.listdir('data')) > 0

# -----------------------
# Inicialización automática
# -----------------------

def initialize_db():
    if not os.path.exists('data'):
        os.makedirs('data')

    if not db_exists():
        print("Inicializando DB con API...")

        url = API_URL
        total = 0

        try:
            with open_db() as db:
                while url:
                    response = requests.get(url, timeout=5)

                    if response.status_code != 200:
                        print("Error al obtener datos")
                        return

                    data = response.json()

                    for item in data.get('results', []):
                        key = make_key(item['uid'])
                        db[key] = item
                        total += 1

                    url = data.get('next')

            print(f"DB inicializada con {total} registros")

        except Exception as e:
            print(f"Error inicializando DB: {e}")
    else:
        print("DB ya contiene datos")

# -----------------------
# CRUD
# -----------------------

@app.route('/items', methods=['GET'])
def get_items():
    prefix = request.args.get('prefix', 'person:')

    try:
        with open_db() as db:
            items = {
                k: v for k, v in db.items()
                if k.startswith(prefix)
            }
        return jsonify(items), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/item/<key>', methods=['GET'])
def get_item(key):
    try:
        with open_db() as db:
            item = db.get(key)

        if not item:
            return jsonify({'error': 'No encontrado'}), 404

        return jsonify(item), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/item/<key>/<field>', methods=['GET'])
def get_field(key, field):
    try:
        with open_db() as db:
            item = db.get(key)

        if not item:
            return jsonify({'error': 'No encontrado'}), 404

        if field not in item:
            return jsonify({'error': 'Campo no existe'}), 404

        return jsonify(item[field]), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/item', methods=['POST'])
def create_item():
    data = request.get_json()
    valid, error = validate_json(['id'], data)

    if not valid:
        return jsonify({'error': error}), 400

    key = make_key(data['id'])

    try:
        with open_db() as db:
            if key in db:
                return jsonify({'error': 'Ya existe'}), 409

            db[key] = data

        return jsonify({'message': 'Creado', 'key': key}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/item/<key>', methods=['PUT'])
def update_item(key):
    data = request.get_json()

    if not data:
        return jsonify({'error': 'JSON vacío'}), 400

    try:
        with open_db() as db:
            if key not in db:
                return jsonify({'error': 'No existe'}), 404

            db[key] = data

        return jsonify({'message': 'Actualizado', 'key': key}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/item/<key>', methods=['DELETE'])
def delete_item(key):
    try:
        with open_db() as db:
            if key not in db:
                return jsonify({'error': 'No existe'}), 404

            del db[key]

        return jsonify({'message': 'Eliminado', 'key': key}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# -----------------------
# Health check
# -----------------------

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'}), 200


# -----------------------
# Main
# -----------------------

if __name__ == '__main__':
    initialize_db()
    app.run(host='0.0.0.0', port=5000)