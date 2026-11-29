from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the Dashboard!"

@app.route('/api/customers')
def get_customers():
    # Placeholder for customer data
    customers = [{"id": 1, "name": "John Doe"}]
    return jsonify(customers)

if __name__ == '__main__':
    app.run(debug=True)