from flask import Flask, render_template, request
import database_manager as dbHandler
import sqlite3

app = Flask(__name__)


@app.route('/index.html', methods=['GET'])
@app.route('/', methods=['GET', 'POST'])
def index():
    content = dbHandler.listTeams()
    return render_template(
        'index.html',
        content=content
    )


@app.route('/add.html', methods=['GET', 'POST'])
def add():

    if request.method == 'POST':

        email = request.form['email']
        name = request.form['name']

        try:
            dbHandler.insertContact(email, name)

            return render_template(
                'add.html',
                is_done=True
            )

        except sqlite3.IntegrityError:

            return render_template(
                'add.html',
                already_exists=True
            )

    return render_template('add.html')


if __name__ == '__main__':
    app.run(
        debug=True,
        host='0.0.0.0',
        port=5000
    )