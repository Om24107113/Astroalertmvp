from flask import Flask

app = Flask(__name__)

# Load configuration from config.py
app.config.from_pyfile('config.py')

# Import routes
from src.routes import *

if __name__ == '__main__':
    app.run(debug=True)