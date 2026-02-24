from flask import Flask, request, jsonify
import requests
from functools import lru_cache

app = Flask(__name__)

#Configuración
API_KEY = "f30c13a01f4ad7679a0efb205b5f385fa7744cb1d0e3c8391682161a2c9536d3" 
VT_URL = "https://www.virustotal.com/api/v3/domains/"

@lru_cache(maxsize=30)
def consultar_virustotal(dominio):
    headers = {"x-apikey": API_KEY}
    try:
        response = requests.get(f"{VT_URL}{dominio}", headers=headers)
        return response.json() if response.status_code == 200 else None
    except:
        return None
    
@app.route('/api/dominio/<dominio>', methods=['GET'])
def obtener_dominio(dominio):
    resultado = consultar_virustotal(dominio)
    if resultado:
        return jsonify({"dominio": dominio, "datos": resultado, "estado": "ok"})
    return jsonify({"dominio": dominio, "error": "No encontrado", "estado": "error"}), 404

@app.route('/api/verificar', methods=['POST'])
def verificar_dominio():
    data = request.get_json()
    if not data or 'dominio' not in data:
        return jsonify({"error": "Se requiere dominio"}), 400
    
    resultado = consultar_virustotal(data['dominio'])
    if resultado:
        return jsonify({"dominio": data['dominio'], "datos": resultado, "estado": "ok"})
    return jsonify({"dominio": data['dominio'], "error": "No encontrado", "estado": "error"}), 404

if __name__ == '__main__':
    app.run(port=8080, debug=True)
