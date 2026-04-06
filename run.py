import os
from dotenv import load_dotenv
from app import create_app, db

# Load environment variables
load_dotenv()

# Create app
app = create_app(os.getenv('FLASK_CONFIG') or 'default')

# 🔥 Auto create DB tables (important for Render)
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',  # IMPORTANT for deployment
        port=int(os.getenv('PORT', 5000)),
        debug=False  # Production me debug off
    )