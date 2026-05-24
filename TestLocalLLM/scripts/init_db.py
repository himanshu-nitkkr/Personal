import sys
import os

# Add the project root to path so we can import 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.database import engine
from app.models import Base  # This imports all models and makes them available to SQLAlchemy

def init_db():
    print("--- Database Initialization ---")
    try:
        # Create all tables defined in the models via the metadata
        Base.metadata.create_all(bind=engine)
        
        tables = Base.metadata.tables.keys()
        print("Status: Success")
        print(f"Tables created/verified: {', '.join(tables)}")
    except Exception as e:
        print(f"Status: Failed")
        print(f"Error: {e}")

if __name__ == "__main__":
    init_db()
