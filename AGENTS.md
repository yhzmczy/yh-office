# AGENTS.md - Development Guidelines

## Project Overview
This is a native Python 3.8 web service with Vue.js frontend, using only standard library dependencies. The project implements a user management system with RESTful APIs and SQLite database.

## Build & Development Commands

### Server Operations
```bash
# Start the backend server (port 8000)
cd backend
python server.py

# Start with custom port
python server.py --port 8080

# Windows start script
start.bat

# PowerShell start script
.\start.ps1

# Linux/Mac start script
chmod +x start.sh
./start.sh
```

### Testing Commands
```bash
# Run API tests (requires requests library)
python test_api.py

# Test specific endpoint with curl
curl http://localhost:8000/api/health

# Test user registration
curl -X POST http://localhost:8000/api/register \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "email": "test@example.com", "password": "password123"}'

# Test user login
curl -X POST http://localhost:8000/api/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test", "password": "password123"}'
```

### Linting & Code Quality
```bash
# Check Python syntax (no external linter available)
python -m py_compile backend/server.py

# Run Python with strict mode for basic checks
python -Wd backend/server.py

# Check for common issues
python -m pyflakes backend/server.py  # if installed
```

## Code Style Guidelines

### Python Code Style
**Imports Order:**
1. Standard library imports
2. Third-party imports (none in this project)
3. Local imports (none in this project)
4. Constants and global variables

**Example:**
```python
import http.server
import socketserver
import json
import sqlite3
import hashlib
import secrets
import time
import re
from urllib.parse import urlparse, parse_qs
from http import HTTPStatus
import os
```

### Naming Conventions
- **Classes**: `PascalCase` (e.g., `AuthHandler`, `RESTfulAPIHandler`)
- **Functions/Methods**: `snake_case` (e.g., `hash_password`, `validate_session`)
- **Variables**: `snake_case` (e.g., `password_hash`, `session_id`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `API_BASE_URL`, `MAX_RETRIES`)
- **Private methods**: `_leading_underscore` (not used in current codebase)

### Error Handling
- Use explicit exception handling with specific exception types
- Always close database connections in finally blocks
- Return meaningful error messages to API clients
- Log errors to console for debugging

**Example:**
```python
try:
    conn = sqlite3.connect(self.db_path)
    cursor = conn.cursor()
    # database operations
except sqlite3.Error as e:
    print(f"Database error: {e}")
    return False, "Database error occurred"
finally:
    if conn:
        conn.close()
```

### Type Hints (Recommended but not required)
```python
def hash_password(self, password: str, salt: str = None) -> tuple[str, str]:
    """Hash password with PBKDF2 algorithm.
    
    Args:
        password: Plain text password
        salt: Optional salt (generated if None)
        
    Returns:
        Tuple of (hashed_password, salt)
    """
    # implementation
```

### Formatting Rules
- **Indentation**: 4 spaces (no tabs)
- **Line length**: Maximum 100 characters
- **Docstrings**: Use triple quotes with proper formatting
- **String quotes**: Single quotes for internal strings, double quotes for user-facing strings
- **Whitespace**: One blank line between functions/classes

### Database Conventions
- Table names: `plural_snake_case` (e.g., `users`, `sessions`)
- Column names: `snake_case` (e.g., `password_hash`, `created_at`)
- Primary keys: `id INTEGER PRIMARY KEY AUTOINCREMENT`
- Foreign keys: Explicit `FOREIGN KEY` constraints
- Timestamps: Use `CURRENT_TIMESTAMP` for creation times

### API Design Guidelines
- **URL structure**: `/api/{resource}/{action}` (e.g., `/api/users/me`)
- **HTTP methods**: RESTful conventions (GET, POST, PUT, DELETE)
- **Response format**: JSON with consistent structure
- **Status codes**: Appropriate HTTP status codes
- **Error responses**: `{"error": "message"}` format
- **Authentication**: Bearer token in Authorization header

**Example API response:**
```json
{
    "message": "Operation successful",
    "data": {...},
    "status": "ok"
}
```

### Security Guidelines
- Always hash passwords with salt using PBKDF2
- Generate secure tokens with `secrets` module
- Validate all user input
- Use parameterized SQL queries to prevent injection
- Implement proper CORS headers
- Set appropriate session expiration times

### Frontend Guidelines (Vue.js)
- **Component structure**: Single-file components in HTML
- **State management**: Vue reactive system with localStorage
- **API calls**: Axios with error handling
- **UI framework**: Bootstrap 5 for styling
- **Responsive design**: Mobile-first approach

### Testing Guidelines
- Write tests for all API endpoints
- Test both success and failure cases
- Use unique test data to avoid conflicts
- Clean up test data after tests
- Test authentication flows thoroughly

### File Structure Conventions
```
backend/
├── api/           # API documentation and modules
├── database/      # SQLite database files
├── static/        # Static assets (CSS, JS, images)
├── templates/     # HTML templates (if needed)
└── server.py      # Main server file

frontend/
└── index.html     # Single-page Vue application
```

### Development Workflow
1. Start backend server: `cd backend && python server.py`
2. Open frontend: `frontend/index.html` in browser
3. Make code changes
4. Test API endpoints with `test_api.py` or curl
5. Verify frontend functionality
6. Check for any syntax errors

### Important Notes for Agents
- **No external dependencies**: Only use Python standard library
- **SQLite database**: Located at `backend/database/users.db`
- **Port configuration**: Default port 8000, configurable in `server.py`
- **CORS enabled**: Frontend can access APIs from different origins
- **Session management**: Tokens stored in `sessions` table with expiration

### Common Tasks
- Adding new API endpoint: Modify `RESTfulAPIHandler` class in `server.py`
- Adding database table: Update `init_database()` method in `AuthHandler`
- Modifying frontend: Edit `frontend/index.html`
- Testing changes: Run `python test_api.py`

### Quality Checks Before Committing
1. Ensure no syntax errors: `python -m py_compile backend/server.py`
2. Test all API endpoints work correctly
3. Verify frontend still functions
4. Check database operations handle errors properly
5. Confirm security measures are intact