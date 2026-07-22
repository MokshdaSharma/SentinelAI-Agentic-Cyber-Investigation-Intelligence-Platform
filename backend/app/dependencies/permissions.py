from fastapi import Depends, HTTPException, status
from app.models.user import User
from app.dependencies.auth import get_current_user

def require_role(required_role_name: str):
    async def role_checker(current_user: User = Depends(get_current_user)):
        # We assume the user relationship `role` is eager loaded or we lazily load it.
        # But async lazy loading might fail. Let's assume the user has role.name access.
        if current_user.role.name != required_role_name:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions"
            )
        return current_user
    return role_checker

require_admin = require_role("Admin")
require_police = require_role("Police")
require_citizen = require_role("Citizen")
