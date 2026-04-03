from flask import Flask
from flask_cors import CORS

from routes import register_routes
from database import init_db

app = Flask(__name__)
CORS(app)
# create table
init_db()

# register routes
register_routes(app)

import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000))) 