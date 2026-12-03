# Import Flask modules used to create web pages and process form data.
from flask import Flask, render_template, request

# Import database functions used throughout the website.
import database_manager as dbHandler
# Import SQLite error handling for duplicate email subscriptions.
import sqlite3

# Create the Flask web application.
app = Flask(__name__)


# Home page route.
# Displays all teams or filtered teams based on the selected state.
@app.route('/index.html', methods=['GET'])
@app.route('/', methods=['GET', 'POST'])
def index():

    # Retrieve state filter from the URL.
    state = request.args.get('state')

    # Display filtered teams if a state is selected.
    if state:
        data = dbHandler.listTeamBystate(state)

    # Otherwise display all teams.
    else:
        data = dbHandler.listTeam()

    return render_template('index.html', content=data)


# Subscription page route.
# Displays the form and processes newsletter submissions.
@app.route('/add.html', methods=['GET', 'POST'])
def add():

    # Check if the user has submitted the form.
    if request.method == 'POST':

        # Retrieve entered form data.
        email = request.form['email']
        name = request.form['name']

        try:

            # Save subscription details to the database.
            dbHandler.insertContact(email, name)

            # Display success message.
            return render_template(
                'add.html',
                is_done=True
            )

        except sqlite3.IntegrityError:

            # Display duplicate email message.
            return render_template(
                'add.html',
                already_exists=True
            )

    # Display the subscription form.
    return render_template('add.html')


# Run the Flask development server.
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)