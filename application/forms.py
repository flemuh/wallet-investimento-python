from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired


# class AtivoForm(FlaskForm):
#     titulo_id = StringField('titulo_id', validators=[DataRequired()])
#     titulo_quantidade = StringField('titulo_quantidade', validators=[DataRequired()])
#     titulo_tipo = SelectField('titulo_tipo', choices=[], validators=[DataRequired()])
#     titulo_data_investimento = StringField('titulo_data_investimento', validators=[DataRequired()])
#     titulo_data_vencimento = StringField('titulo_data_vencimento', validators=[DataRequired()])
#     titulo_valor = StringField('titulo_valor', validators=[DataRequired()])
#     titulo_nome = TextAreaField('titulo_nome', validators=[DataRequired()])
#     titulo_prefixado = TextAreaField('titulo_prefixado', validators=[DataRequired()])
#     titulo_posfixado = TextAreaField('titulo_posfixado', validators=[DataRequired()])
#
#     submit = SubmitField('Submit')