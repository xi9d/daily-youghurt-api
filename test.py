#  flask
from flask import *


# creating flask application
app = Flask(__name__)

@app.route('/api/home')
def home():
    return jsonify({"messsage":"Welcome to the home api"})


@app.route('/api/products', methods = ['GET'])
def products():
    return jsonify({"message":"Welcome to the products api"})

@app.route('/api/calc' , methods=['POST'])
def calc():
    if request.method == 'POST':
        num1 = request.form['num1']
        num2 = request.form['num2']
        print(num1)
        print(num2)
        answer = int(num1) + int(num2)
        return jsonify({"answer":answer})

if __name__ == '__main__':
    app.run(debug=True)
