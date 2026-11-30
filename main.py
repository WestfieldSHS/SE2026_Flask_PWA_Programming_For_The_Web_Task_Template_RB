from flask import Flask, render_template, request
import database_manager as dbHandler
import sqlite3

app = Flask(__name__)


@app.route("/index.html", methods=["GET"])
@app.route("/", methods=["POST", "GET"])
def index():
    state = request.args.get('state')
    if state:
        data = dbHandler.listTeamBystate(state)
    else:
        data = dbHandler.listTeam()
    return render_template("/index.html", content=data)


@app.route('/add.html', methods=['POST', 'GET'])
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

    else:

        return render_template('add.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)