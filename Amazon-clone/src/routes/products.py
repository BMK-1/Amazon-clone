from flask import Blueprint, render_template

products_bp = Blueprint('products', __name__)

@products_bp.route('/products')
def show_products():
    # This function will render the products page
    return render_template('products.html')

@products_bp.route('/products/<int:product_id>')
def product_detail(product_id):
    # This function will render the detail page for a specific product
    return render_template('product_detail.html', product_id=product_id)