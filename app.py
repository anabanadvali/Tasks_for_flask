import json

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/multiply/<int:n1>/<int:n2>/<int:n3>/<int:n4>')
def multiply_four(n1, n2, n3, n4):
    resulte = n1 * n2 * n3 *n4
    return (f'<h1>{n1} * {n2} * {n3} * {n4} = {resulte}</h1>')

@app.route ('/json-info')
def json_info():
    data = {
        "student_name": "ana",
        "course": "Python basics",
        "project": "flask"
    }
    return json.dumps(data)

@app.route ('/greet/<string:name>')
def greet_user(name):
    return f'<h1>გამარჯობა, {name}! </h1>'

@app.errorhandler(404)
def not_found_error(error):
    return "თქვენ მოხვდით არარსებულ გვერდზე, გთხოვთ დაბრუნდეთ მთავარ გვერდზე!", 404

if __name__ == '__main__':
    app.run(debug=True)