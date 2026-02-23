from flask import Flask, request, jsonify
import requests
import json

app = Flask(__name__)

MICROSERVICIO_URL = "http://localhost:5001"

@app.route('/api/dominios/<dominio>', methods=['GET'])
def consultar_dominio(dominio):
    try:
        response = requests.get(f"{MICROSERVICIO_URL}/api/dominio/{dominio}")
        return jsonify(response.json()), response.status_code
    except:
        return jsonify({"error": "Error conectando al microservicio"}), 503
    
@app.route('/api/dominios/verificar', methods=['POST'])
def verificar_nuevo_dominio():
    try:
        response = requests.post(
            f"{MICROSERVICIO_URL}/api/verificar",
            json=request.get_json()
        )
        return jsonify(response.json()), response.status_code
    except:
        return jsonify({"error": "Error conectando al microservicio"}), 503
    
    # Comandos curl para validar
@app.route('/api/ejemplos', methods=['GET'])
def ejemplos_curl():
    ejemplos = {
        "GET_request": "curl -X GET http://localhost:5000/api/dominios/google.com",
        "POST_request": "curl -X POST http://localhost:5000/api/dominios/verificar -H \"Content-Type: application/json\" -d '{\"dominio\":\"google.com\"}'"
    }
    return jsonify(ejemplos)

if __name__ == '__main__':
    app.run(port=5000, debug=True)