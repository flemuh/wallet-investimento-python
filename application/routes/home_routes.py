from datetime import datetime
from flask import jsonify, request, Blueprint
from application import mongo, app
from flask_bcrypt import Bcrypt

home_blueprint = Blueprint('home_routes', __name__)
bcrypt = Bcrypt()

@home_blueprint.route('/login', methods=['POST'])
def login():
    if request.method == 'POST':
        data = request.json
        email = data.get('email')
        senha = data.get('senha')

        # Verifique se o usuário existe
        usuario = mongo.db.usuarios.find_one({'email': email})

        if usuario:
            # Verifique se a senha está correta
            if bcrypt.check_password_hash(usuario['senha'], senha):
                return jsonify({'message': 'Login bem-sucedido!', 'token': bcrypt.check_password_hash(usuario['senha'], senha)})
            else:
                return jsonify({'error': 'Senha incorreta!'})
        else:
            return jsonify({'error': 'Usuário não encontrado!'})

    return 'Hello, World!'
