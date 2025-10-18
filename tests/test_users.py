import json


def test_health_check(client):
    """Test health check endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'


def test_register_user(client):
    """Test user registration."""
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "password123",
        "first_name": "Test",
        "last_name": "User"
    }
    
    response = client.post(
        '/api/v1/users/register',
        data=json.dumps(user_data),
        content_type='application/json'
    )
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['email'] == user_data['email']
    assert data['username'] == user_data['username']
    assert 'password_hash' not in data


def test_login_user(client):
    """Test user login."""
    # First register
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "password123"
    }
    client.post(
        '/api/v1/users/register',
        data=json.dumps(user_data),
        content_type='application/json'
    )
    
    # Then login
    login_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    
    response = client.post(
        '/api/v1/users/login',
        data=json.dumps(login_data),
        content_type='application/json'
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'access_token' in data
    assert data['token_type'] == 'bearer'


def test_get_current_user(client):
    """Test getting current user info."""
    # Register and login
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "password123"
    }
    client.post(
        '/api/v1/users/register',
        data=json.dumps(user_data),
        content_type='application/json'
    )
    
    login_response = client.post(
        '/api/v1/users/login',
        data=json.dumps({"email": user_data["email"], "password": user_data["password"]}),
        content_type='application/json'
    )
    token = json.loads(login_response.data)['access_token']
    
    # Get current user
    response = client.get(
        '/api/v1/users/me',
        headers={'Authorization': f'Bearer {token}'}
    )
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['email'] == user_data['email']
        db.session.refresh(user)
        return user
    
@staticmethod
def authenticate_user(email: str, password: str) -> str:
    """Authenticate user and return access token."""
    user = User.query.filter_by(email=email).first()
    
    if not user or not verify_password(password, user.password_hash):
        raise UnauthorizedException("Invalid email or password")
    
    if not user.is_active:
        raise UnauthorizedException("User account is inactive")
    
    token = create_access_token({"user_id": user.id, "email": user.email})
    return token

@staticmethod
def get_user_by_id(user_id: int) -> User:
    """Get user by ID."""
    user = User.query.get(user_id)
    if not user:
        raise NotFoundException(f"User with ID {user_id} not found")
    return user

@staticmethod
def get_all_users(skip: int = 0, limit: int = 100) -> list[User]:
    """Get all users with pagination."""
    return User.query.offset(skip).limit(limit).all()

@staticmethod
def update_user(user_id: int, user_data: UserUpdate) -> User:
    """Update user information."""
    user = UserService.get_user_by_id(user_id)
    
    update_data = user_data.model_dump(exclude_unset=True)
    
    if "email" in update_data:
        existing = User.query.filter(User.email == update_data["email"], User.id != user_id).first()
        if existing:
            raise ConflictException("Email already in use")
    
    for key, value in update_data.items():
        setattr(user, key, value)
    
    db.session.commit()
    db.session.refresh(user)
    return user

@staticmethod
def delete_user(user_id: int) -> None:
    """Delete a user."""
    user = UserService.get_user_by_id(user_id)
    db.session.delete(user)
    db.session.commit()