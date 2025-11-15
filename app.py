from flask import Flask, render_template, jsonify
from flask_cors import CORS
from config import Config
from routes.customer_routes import customer_bp
from routes.product_routes import product_bp
from routes.transaction_routes import transaction_bp

app = Flask(__name__)
app.config.from_object(Config)

# Enable CORS
CORS(app)

# Register blueprints
app.register_blueprint(customer_bp)
app.register_blueprint(product_bp)
app.register_blueprint(transaction_bp)

# 🔧 PERBAIKAN: Tambahkan endpoint name yang explicit
@app.route('/')
def index_page():  # 🔧 Ganti nama function
    """Landing page dashboard"""
    return render_template('index.html')

@app.route('/customers')
def customers_page():
    """Customers management page"""
    return render_template('customers.html')

@app.route('/products')
def products_page():
    """Products management page"""
    return render_template('products.html')

@app.route('/transactions')
def transactions_page():
    """Transactions management page"""
    return render_template('transactions.html')

@app.route('/reports')
def reports_page():
    """Sales reports page"""
    return render_template('reports.html')

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Flask API is running successfully'
    })

if __name__ == '__main__':
    print("🚀 Starting WAOW Workshop Flask Application...")
    print("📍 Homepage: http://localhost:5000")
    print("📍 Customers: http://localhost:5000/customers")
    print("📍 Products: http://localhost:5000/products")
    print("📍 Transactions: http://localhost:5000/transactions")
    print("📍 Reports: http://localhost:5000/reports")
    print("\nPress Ctrl+C to stop the server")
    
    app.run(debug=True, host='localhost', port=5000)