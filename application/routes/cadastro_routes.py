from datetime import datetime
from flask import jsonify, request, Blueprint
from application import mongo, app
from flask_bcrypt import Bcrypt

cadastro_blueprint = Blueprint('cadastro_routes', __name__)
bcrypt = Bcrypt()

@cadastro_blueprint.route('/cadastrar', methods=['POST'])
def cadastrar():
    print('respondendo options')

    if request.method == 'POST':
        data = request.json
        email = data.get('email')
        senha = data.get('password')

        # Verifique se o usuário já existe
        if mongo.db.usuarios.find_one({'email': email}):
            return jsonify({'error': 'Usuário já cadastrado!'}), 400

        # Verifique se a senha não está vazia
        if not senha:
            return jsonify({'error': 'A senha não pode ser vazia!'}), 400

        # Criptografe a senha antes de armazená-la no banco de dados
        senha_criptografada = bcrypt.generate_password_hash(senha).decode('utf-8')

        # Insira o usuário no banco de dados
        novo_usuario = {
            'email': email,
            'senha': senha_criptografada,
            'data_criacao': datetime.now()
        }
        mongo.db.usuarios.insert_one(novo_usuario)

        headers = {
            'Access-Control-Allow-Origin': '*',  # Permita todas as origens
            'Access-Control-Allow-Methods': 'POST',  # Permita apenas solicitações POST
            'Access-Control-Allow-Headers': 'Content-Type',  # Permita apenas o cabeçalho Content-Type
        }

        return ('Usuário cadastrado com sucesso!', 200, headers)
