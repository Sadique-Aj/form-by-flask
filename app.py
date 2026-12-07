from flask import Flask, render_template, request

import pymysql as sql

def database_connection():
    return sql.connect(
        host = 'localhost',
        user = 'root',
        password = 'xxx--xxx',  # Add your MySql password 
        database = 'flaskproject'
    )

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/portfolio')
def portfoliio():
    return render_template("portfolio.html")

@app.route('/services')
def services():
    return render_template("services.html")

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/formsubmit', methods=['GET', 'POST'])
def formsubmit():
    name = request.form.get("username")
    email = request.form.get("email-id")
    phone = request.form.get("phone-number")
    message = request.form.get("message")

    connection = database_connection()
    cur = connection.cursor()
    query = f"insert into contacts values('{name}', '{email}', {phone}, '{message}')"

    cur.execute(query)

    connection.commit()
    cur.close()
    connection.close()

    return render_template("contact.html")
    
    # return f"""<p>DAta Received Successfully {name}, {email}, {phone}, {message}"""


if __name__ == '__main__':
    app.run(debug=True)