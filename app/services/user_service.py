from app.core.database import db
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password, verify_password, create_access_token
from app.core.exceptions import NotFoundException, ConflictException, UnauthorizedException


class UserService:
    @staticmethod
    def create_user(user_data: UserCreate) -> User:
        """Create a new user."""
        existing_user = User.query.filter(
            (User.email == user_data.email) | (User.username == user_data.username)
        ).first()
        
        if existing_user:
            raise ConflictException("User with this email or username already exists")
        
        user = User(
            email=user_data.email,
            username=user_data.username,
            password_hash=hash_password(user_data.password),
            first_name=user_data.first_name,
            last_name=user_data.last_name,
        )
        
        db.session.add(user)
        db.session.commit()
