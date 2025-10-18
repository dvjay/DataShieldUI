from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from app.schemas.user import UserCreate, UserUpdate, UserLogin, UserResponse, TokenResponse
from app.services.user_service import UserService
from app.core.security import token_required
from app.core.exceptions import BadRequestException

users_bp = Blueprint('users', __name__, url_prefix='/api/v1/users')


@users_bp.route('/register', methods=['POST'])
def register():
    """Register a new user."""
    try:
        user_data = UserCreate(**request.get_json())
    except ValidationError as e:
        raise BadRequestException(str(e))
    
    user = UserService.create_user(user_data)
    return jsonify(user.to_dict()), 201


@users_bp.route('/login', methods=['POST'])
def login():
    """Authenticate user and return access token."""
    try:
        login_data = UserLogin(**request.get_json())
    except ValidationError as e:
        raise BadRequestException(str(e))
    
    token = UserService.authenticate_user(login_data.email, login_data.password)
    return jsonify(TokenResponse(access_token=token).model_dump()), 200


@users_bp.route('/me', methods=['GET'])
@token_required
def get_current_user():
    """Get current authenticated user."""
    user = UserService.get_user_by_id(request.user_id)
    return jsonify(user.to_dict()), 200


@users_bp.route('/me', methods=['PUT'])
@token_required
def update_current_user():
    """Update current authenticated user."""
    try:
        user_data = UserUpdate(**request.get_json())
    except ValidationError as e:
        raise BadRequestException(str(e))
    
    user = UserService.update_user(request.user_id, user_data)
    return jsonify(user.to_dict()), 200


@users_bp.route('/', methods=['GET'])
@token_required
def get_users():
    """Get all users with pagination."""
    skip = request.args.get('skip', 0, type=int)
    limit = request.args.get('limit', 100, type=int)
    
    users = UserService.get_all_users(skip, limit)
    return jsonify([user.to_dict() for user in users]), 200


@users_bp.route('/<int:user_id>', methods=['GET'])
@token_required
def get_user(user_id: int):
    """Get user by ID."""
    user = UserService.get_user_by_id(user_id)
    return jsonify(user.to_dict()), 200


@users_bp.route('/<int:user_id>', methods=['DELETE'])
@token_required
def delete_user(user_id: int):
    """Delete user by ID."""
    UserService.delete_user(user_id)
    return jsonify({"message": "User deleted successfully"}), 200

