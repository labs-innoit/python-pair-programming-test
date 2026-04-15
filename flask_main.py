"""
Flask Exercise Project
Implement the 3 endpoints described in README.md using Flask
"""

from flask import Flask

app = Flask(__name__)

# TODO: Implement the endpoints here
# 1. Create Pydantic models for Book and BookCreate
# 2. Create mock database (dictionary)
# 3. Implement POST /books, GET /books, GET /books/<id>


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000, use_reloader=True)