from flask import Flask, render_template, redirect, url_for
from forms import FeedbackForm
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = '44c61288e5b70dbf21d793fae93ba71d'

FEEDBACK_FILE = 'feedbacks.json'

def load_feedbacks():
    try:
        with open(FEEDBACK_FILE, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_feedbacks(feedback_data):
    feedbacks = load_feedbacks()
    feedbacks.append(feedback_data)
    with open(FEEDBACK_FILE, 'w', encoding='utf-8') as f:
        json.dump(feedbacks, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        feedback_data = {
            'name': form.name.data,
            'email': form.email.data,
            'feedback': form.feedback.data,
            'feedback_type': form.feedback_type.data
        }
        save_feedbacks(feedback_data)
        return redirect(url_for('all_feedbacks'))
    return render_template('feedback.html', form=form)

@app.route('/all_feedbacks')
def all_feedbacks():
    feedbacks = load_feedbacks()
    return render_template('all_feedbacks.html', feedbacks=feedbacks)


@app.errorhandler(404)
def page_not_found(e):
    return "araswor adgilas moxvdit"


if __name__ == '__main__':
    app.run(debug=True)




















