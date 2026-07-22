from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.user import UserCreate
from app.schemas.auth import LoginRequest, Token
from app.models.user import User
from app.repositories.user_repository import user_repository
from app.core.security import get_password_hash, verify_password
from app.core.jwt import create_access_token
from sqlalchemy.future import select
from app.models.role import Role

class AuthService:
    async def register_user(self, db: AsyncSession, user_in: UserCreate) -> User:
        # Check if email exists
        existing_user = await user_repository.get_by_email(db, user_in.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Get role
        result = await db.execute(select(Role).filter(Role.name == user_in.role_name))
        role = result.scalars().first()
        if not role:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Role '{user_in.role_name}' not found"
            )

        # Create user
        user_dict = user_in.model_dump(exclude={"password", "role_name"})
        user_dict["hashed_password"] = get_password_hash(user_in.password)
        user_dict["role_id"] = role.id
        
        return await user_repository.create(db, obj_in=user_dict)

    async def authenticate(self, db: AsyncSession, login_req: LoginRequest) -> Token:
        user = await user_repository.get_by_email(db, login_req.email)
        if not user or not verify_password(login_req.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        if not user.is_active:
            raise HTTPException(status_code=400, detail="Inactive user")

        access_token = create_access_token(data={"sub": str(user.id)})
        return Token(access_token=access_token)

auth_service = AuthService()
