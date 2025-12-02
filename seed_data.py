import hashlib

from database import Base, SessionLocal, engine
from models import User


def hash_password(password: str) -> str:
    """Simple SHA256 hashing for demo purposes"""
    return hashlib.sha256(password.encode()).hexdigest()


def seed_users():
    db = SessionLocal()
    try:
        # Check if users already exist
        existing_users = db.query(User).count()
        if existing_users > 0:
            print(f"Database already has {existing_users} users. Skipping seed.")
            return

        # Create dummy users
        dummy_users = [
            User(
                email="john@example.com", hashed_password=hash_password("password123")
            ),
            User(
                email="jane@example.com", hashed_password=hash_password("password123")
            ),
            User(email="admin@example.com", hashed_password=hash_password("admin123")),
            User(email="test@example.com", hashed_password=hash_password("test123")),
        ]

        db.add_all(dummy_users)
        db.commit()
        print(f"✅ Successfully seeded {len(dummy_users)} users")

        for user in dummy_users:
            print(f"   - {user.email}")

    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("Seeding users...")
    seed_users()
