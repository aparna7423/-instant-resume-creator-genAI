# backend/run.py
# This is the new entry point to start your Flask application.

from app import create_app

# Create an instance of the Flask application
app = create_app()

if __name__ == '__main__':
    # Run the app. Debug mode is on for development.
    # Host '0.0.0.0' makes it accessible on your local network.
    app.run(host='0.0.0.0', port=5001, debug=True)