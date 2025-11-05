from flask import Blueprint

# Initialize the routes blueprint
routes = Blueprint('routes', __name__)

# Import the routes to register them
from .auth import *
from .products import *
from .orders import *