from flask import Flask, render_template
from routes import auth, products, orders

app = Flask(__name__)

# Register blueprints
app.register_blueprint(auth.bp)
app.register_blueprint(products.bp)
app.register_blueprint(orders.bp)

@app.route('/')
def home():
    return render_template('home.html')

if __name__ == '__main__':
    app.run(debug=True)