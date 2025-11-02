from flask import Flask, jsonify, make_response, request

app = Flask(__name__)


@app.route("/")
def hello_from_root():
    return jsonify(message='API Calculadora Serverless - Endpoints disponibles: /calcular (POST)')


@app.route("/calcular", methods=['POST'])
def calcular():
    try:
        data = request.get_json()
        
        # Validar que vengan los datos necesarios
        if not data:
            return make_response(jsonify(error='No se recibieron datos'), 400)
        
        operacion = data.get('operacion')
        a = data.get('a')
        b = data.get('b')
        
        # Validar que vengan todos los campos
        if operacion is None or a is None or b is None:
            return make_response(jsonify(error='Faltan parámetros: operacion, a, b'), 400)
        
        # Convertir a números
        try:
            a = float(a)
            b = float(b)
        except ValueError:
            return make_response(jsonify(error='Los valores a y b deben ser números'), 400)
        
        # Realizar la operación
        resultado = None
        
        if operacion == 'suma':
            resultado = a + b
        elif operacion == 'resta':
            resultado = a - b
        elif operacion == 'multiplicacion':
            resultado = a * b
        elif operacion == 'division':
            if b == 0:
                return make_response(jsonify(error='Error: división por cero'), 400)
            resultado = a / b
        else:
            return make_response(jsonify(error='Operación no válida. Use: suma, resta, multiplicacion, division'), 400)
        
        return jsonify({
            'operacion': operacion,
            'a': a,
            'b': b,
            'resultado': resultado
        })
    
    except Exception as e:
        return make_response(jsonify(error=f'Error en el servidor: {str(e)}'), 500)


# Endpoints individuales opcionales (bonus)
@app.route("/suma", methods=['GET', 'POST'])
def suma():
    try:
        if request.method == 'POST':
            data = request.get_json()
            a = float(data.get('a'))
            b = float(data.get('b'))
        else:  # GET
            a = float(request.args.get('a'))
            b = float(request.args.get('b'))
        
        return jsonify({'operacion': 'suma', 'a': a, 'b': b, 'resultado': a + b})
    except (TypeError, ValueError):
        return make_response(jsonify(error='Parámetros inválidos'), 400)


@app.route("/resta", methods=['GET', 'POST'])
def resta():
    try:
        if request.method == 'POST':
            data = request.get_json()
            a = float(data.get('a'))
            b = float(data.get('b'))
        else:  # GET
            a = float(request.args.get('a'))
            b = float(request.args.get('b'))
        
        return jsonify({'operacion': 'resta', 'a': a, 'b': b, 'resultado': a - b})
    except (TypeError, ValueError):
        return make_response(jsonify(error='Parámetros inválidos'), 400)


@app.route("/multiplicacion", methods=['GET', 'POST'])
def multiplicacion():
    try:
        if request.method == 'POST':
            data = request.get_json()
            a = float(data.get('a'))
            b = float(data.get('b'))
        else:  # GET
            a = float(request.args.get('a'))
            b = float(request.args.get('b'))
        
        return jsonify({'operacion': 'multiplicacion', 'a': a, 'b': b, 'resultado': a * b})
    except (TypeError, ValueError):
        return make_response(jsonify(error='Parámetros inválidos'), 400)


@app.route("/division", methods=['GET', 'POST'])
def division():
    try:
        if request.method == 'POST':
            data = request.get_json()
            a = float(data.get('a'))
            b = float(data.get('b'))
        else:  # GET
            a = float(request.args.get('a'))
            b = float(request.args.get('b'))
        
        if b == 0:
            return make_response(jsonify(error='Error: división por cero'), 400)
        
        return jsonify({'operacion': 'division', 'a': a, 'b': b, 'resultado': a / b})
    except (TypeError, ValueError):
        return make_response(jsonify(error='Parámetros inválidos'), 400)


@app.errorhandler(404)
def resource_not_found(e):
    return make_response(jsonify(error='Endpoint no encontrado'), 404)