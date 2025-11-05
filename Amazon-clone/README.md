# Shopping Website

This is a simple shopping website built with Python and Flask. It allows users to browse products, add them to a cart, and proceed to checkout.

## Project Structure

```
shopping-website
├── src
│   ├── static
│   │   ├── css
│   │   │   └── styles.css
│   │   └── js
│   │       └── main.js
│   ├── templates
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── products.html
│   │   ├── cart.html
│   │   └── checkout.html
│   ├── models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── product.py
│   │   └── order.py
│   ├── routes
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── products.py
│   │   └── orders.py
│   └── app.py
├── tests
│   ├── __init__.py
│   └── test_routes.py
├── requirements.txt
├── config.py
└── README.md
```

## Setup Instructions

1. Ensure you have Python installed on your machine.
2. Create a virtual environment (optional but recommended):
   - Run `python -m venv venv` in your terminal.
   - Activate the virtual environment:
     - On Windows: `venv\Scripts\activate`
     - On macOS/Linux: `source venv/bin/activate`
3. Install the required packages:
   - Run `pip install -r requirements.txt` in your terminal.
4. Run the application:
   - Execute `python src/app.py` in your terminal.
5. Open your web browser and go to `http://127.0.0.1:5000` to see the website.