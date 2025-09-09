# Flask Application

This is a Flask application that serves as a template for building web applications using the Flask framework.

## Project Structure

```
flask-app
├── src
│   ├── __init__.py
│   ├── app.py
│   ├── routes
│   │   └── __init__.py
│   ├── models
│   │   └── __init__.py
│   ├── templates
│   │   └── base.html
│   └── static
│       └── css
│           └── style.css
├── tests
│   └── __init__.py
├── requirements.txt
├── config.py
└── README.md
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd flask-app
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```
   python src/app.py
   ```

## Usage

After running the application, you can access it at `http://127.0.0.1:5000/`. 

## Testing

To run the tests, ensure the virtual environment is activated and run:
```
python -m unittest discover -s tests
```

## License

This project is licensed under the MIT License.