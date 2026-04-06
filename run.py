import os
from dotenv import load_dotenv
from app import create_app, db

# Load env
load_dotenv()

app = create_app(os.getenv('FLASK_CONFIG') or 'default')

# 🔥 AUTO DB + SEED (IMPORTANT)
with app.app_context():
    db.create_all()

    # import yaha karo (circular issue avoid)
    from seed_data import seed_database
    seed_database()

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=False
    )