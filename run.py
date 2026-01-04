from application import app
from apscheduler.schedulers.background import BackgroundScheduler
from itsdangerous import URLSafeTimedSerializer  # Para gerar tokens seguros
from application.cron import meu_cron_job
from flask_cors import CORS
from application.routes.home_routes import home_blueprint
from application.routes.cadastro_routes import cadastro_blueprint

# Configurar chaves secretas e configurações de e-mail
app.config['SECRET_KEY'] = '12315665'
app.config['MAIL_SERVER'] = 'smtp.example.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@example.com'
app.config['MAIL_PASSWORD'] = 'your-email-password'

# Configurar o serializador para gerar tokens seguros
s = URLSafeTimedSerializer(app.config['SECRET_KEY'])

app.secret_key = ''

@app.errorhandler(Exception)
def handle_exception(e):
    print(e)

if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    scheduler.add_job(meu_cron_job, 'interval', minutes=10)
    scheduler.start()
    CORS(app, supports_credentials=True)
    app.register_blueprint(home_blueprint)
    app.register_blueprint(cadastro_blueprint)
    app.run(debug=True, port=6009)