def test_register_new_user(client):
    """Test registering a new user"""
    response = client.post(
        "/auth/register",
        json={"email": "newuser@example.com", "password": "password123"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["email"] == "newuser@example.com"
    assert data["token_type"] == "bearer"


def test_register_duplicate_email(client, test_user):
    """Test registering with existing email"""
    response = client.post(
        "/auth/register", json={"email": "test@example.com", "password": "password123"}
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]


def test_login_success(client, test_user):
    """Test successful login"""
    response = client.post(
        "/auth/login", json={"email": "test@example.com", "password": "testpassword123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["email"] == "test@example.com"


def test_login_wrong_password(client, test_user):
    """Test login with wrong password"""
    response = client.post(
        "/auth/login", json={"email": "test@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
    assert "Invalid credentials" in response.json()["detail"]


def test_login_nonexistent_user(client):
    """Test login with non-existent user"""
    response = client.post(
        "/auth/login", json={"email": "notfound@example.com", "password": "password123"}
    )
    assert response.status_code == 401
    assert "Invalid credentials" in response.json()["detail"]


def test_register_invalid_email(client):
    """Test registration with invalid email"""
    response = client.post(
        "/auth/register", json={"email": "notanemail", "password": "password123"}
    )
    assert response.status_code == 422  # Validation error


def test_register_missing_password(client):
    """Test registration without password"""
    response = client.post("/auth/register", json={"email": "test@example.com"})
    assert response.status_code == 422
