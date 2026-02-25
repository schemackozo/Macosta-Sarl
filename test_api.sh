# Test API Endpoints for Admin Dashboard
# Run these commands in your terminal

# 1. Login to get token (replace with your credentials)
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "your_password"}'

# After login, you'll get a token. Use it in subsequent requests:
# TOKEN="your_token_here"

# 2. Get Categories (GET - no auth required for reading)
curl -X GET http://localhost:8000/api/categories/

# 3. Create Category (POST - requires auth)
curl -X POST http://localhost:8000/api/categories/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Category", "slug": "test-category", "description": "Test description"}'

# 4. Update Category (PUT - requires auth)
curl -X PUT http://localhost:8000/api/categories/test-category/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Category", "slug": "test-category", "description": "Updated description"}'

# 5. Delete Category (DELETE - requires auth)
curl -X DELETE http://localhost:8000/api/categories/test-category/ \
  -H "Authorization: Token $TOKEN"

# 6. Get Projects (GET)
curl -X GET http://localhost:8000/api/projects/ \
  -H "Authorization: Token $TOKEN"

# 7. Create Project (POST - requires category_id)
curl -X POST http://localhost:8000/api/projects/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Project", "slug": "test-project", "category_id": 1, "description": "Test", "client": "Test Client", "location": "Test Location", "status": "planning", "start_date": "2024-01-01"}'

# 8. Get Blog Posts (GET)
curl -X GET http://localhost:8000/api/blog-posts/ \
  -H "Authorization: Token $TOKEN"

# 9. Create Blog Post (POST - requires category_ids array)
curl -X POST http://localhost:8000/api/blog-posts/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test Post", "slug": "test-post", "content": "Test content", "category_ids": [1], "is_published": true}'

# 10. Get Users (GET)
curl -X GET http://localhost:8000/api/users/ \
  -H "Authorization: Token $TOKEN"

# 11. Create User (POST)
curl -X POST http://localhost:8000/api/users/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "first_name": "Test", "last_name": "User", "password": "testpass123", "role": "viewer"}'

# 12. Get Current User Profile
curl -X GET http://localhost:8000/api/users/me/ \
  -H "Authorization: Token $TOKEN"
