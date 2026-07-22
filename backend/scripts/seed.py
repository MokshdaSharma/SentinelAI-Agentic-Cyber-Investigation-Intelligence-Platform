import asyncio
import sys
import os

# Add backend to sys.path so we can import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database.session import SessionLocal
from app.models.role import Role
from app.models.user import User
from app.core.security import get_password_hash

async def seed():
    async with SessionLocal() as db:
        # 1. Create Roles
        roles_to_create = ["citizen", "police", "admin"]
        role_ids = {}
        for role_name in roles_to_create:
            result = await db.execute(select(Role).filter(Role.name == role_name))
            role = result.scalars().first()
            if not role:
                role = Role(name=role_name, description=f"{role_name.capitalize()} role")
                db.add(role)
                await db.flush()
                print(f"Created role: {role_name}")
            role_ids[role_name] = role.id

        # 2. Create Users
        test_users = [
            {
                "email": "citizen@test.com",
                "full_name": "John Doe",
                "role": "citizen",
                "phone": "555-0100"
            },
            {
                "email": "police@test.com",
                "full_name": "Officer Smith",
                "role": "police",
                "phone": "555-0101"
            },
            {
                "email": "admin@test.com",
                "full_name": "Admin Super",
                "role": "admin",
                "phone": "555-0102"
            }
        ]

        for user_data in test_users:
            result = await db.execute(select(User).filter(User.email == user_data["email"]))
            user = result.scalars().first()
            if not user:
                user = User(
                    email=user_data["email"],
                    hashed_password=get_password_hash("test"),
                    full_name=user_data["full_name"],
                    phone_number=user_data["phone"],
                    role_id=role_ids[user_data["role"]]
                )
                db.add(user)
                print(f"Created user: {user_data['email']} with password 'test'")
            else:
                print(f"User {user_data['email']} already exists.")
        
        await db.commit()
        print("Database seeding completed successfully.")

if __name__ == "__main__":
    asyncio.run(seed())
