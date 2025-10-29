from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class FeedbackForm(FlaskForm):
    name = StringField('name', validators=[DataRequired()])
    email = StringField('e-mail', validators=[DataRequired(), Email()])
    feedback = TextAreaField('feedback', validators=[DataRequired(), Length(min=20)])
    feedback_type = SelectField('feedback type',
                                choices=[('positive', 'Positive'), ('neutral', 'Neutral'), ('negative', 'Negative')])
    submit = SubmitField('submit')

