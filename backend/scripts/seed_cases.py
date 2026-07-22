import asyncio
import sys
import os
import uuid

# Add backend to sys.path so we can import app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database.session import SessionLocal
from app.models.complaint import Complaint
from app.models.user import User

async def seed_cases():
    async with SessionLocal() as db:
        # Get citizen user
        result = await db.execute(select(User).filter(User.email == "citizen@test.com"))
        citizen = result.scalars().first()
        
        if not citizen:
            print("Citizen user not found. Please run seed.py first.")
            return

        # 1. Phishing & Fraud Case
        case1 = Complaint(
            title="Fraudulent Banking Link via SMS",
            description="I received an SMS claiming my bank account would be blocked if I didn't update my KYC. I clicked the link http://secure-login-hdfcbank-update.com/login and entered my details. 15 minutes later, 15,000 was debited.",
            category="Financial Fraud",
            status="pending",
            citizen_id=citizen.id,
            extracted_entities={
                "phones": ["+91-9876543210"],
                "urls": ["http://secure-login-hdfcbank-update.com/login"],
                "amounts": ["15000"],
                "mitre_tactics": ["TA0001", "T1566"]
            },
            ai_summary="User fell victim to a phishing attack (T1566) via SMS, leading to unauthorized access and a financial loss of 15,000."
        )

        # 2. Tech Support Scam
        case2 = Complaint(
            title="Tech Support Refund Scam",
            description="I received a call from someone claiming to be Amazon support about a fake order. They asked me to download a remote desktop app and tricked me into transferring 49,999 to their account to 'refund' me.",
            category="Impersonation / Scam",
            status="investigating",
            citizen_id=citizen.id,
            extracted_entities={
                "phones": ["+91-8888888888"],
                "organizations": ["Amazon"],
                "amounts": ["49999"],
                "mitre_tactics": ["TA0001", "T1566"]
            },
            ai_summary="Impersonation attack where the victim was socially engineered into installing remote access tools and making a fraudulent transfer."
        )

        db.add_all([case1, case2])
        await db.commit()
        print("Database synthetic cases seeding completed successfully.")

if __name__ == "__main__":
    asyncio.run(seed_cases())
