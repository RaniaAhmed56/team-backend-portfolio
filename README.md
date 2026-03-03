# Team Backend Portfolio

Django REST API for managing team project portfolio.

## Features

- ✅ Project management with categories (Mobile, Web, Full Stack, Front-End, Back-End, Other)
- ✅ Project images gallery support
- ✅ Optional fields: GitHub, Demo, APK, Drive, LinkedIn URLs
- ✅ Skills tracking for each project
- ✅ Filtering projects by category
- ✅ Admin interface for project management
- ✅ Single API endpoint for fetching published projects
- ✅ CORS support for frontend integration

## Installation

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Get All Projects (with optional category filter)
```
GET /api/v1/projects/
GET /api/v1/projects/?category=mobile
GET /api/v1/projects/?category=web
GET /api/v1/projects/?category=frontend
GET /api/v1/projects/?category=backend
GET /api/v1/projects/?category=full-stack
```

### Get Available Categories
```
GET /api/v1/projects/categories/
```

### Get Specific Project
```
GET /api/v1/projects/{id}/
```

### Upload Project Image
```
POST /api/v1/projects/{id}/upload_image/
```

### Get Project Images
```
GET /api/v1/projects/{id}/images/
```

## Admin Interface

Access the admin panel at: `http://localhost:8000/admin/`

- Login with your superuser credentials
- Add/Edit/Delete projects
- Manage project images
- Control project publishing status

## Project Model Fields

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| title | CharField | ✓ | Project title |
| description | TextField | ✓ | Project description |
| category | CharField | ✓ | Project category |
| skills | TextField | - | Comma-separated skills |
| github_url | URLField | - | GitHub repository URL |
| demo_url | URLField | - | Live demo URL |
| apk_url | URLField | - | APK download URL (for mobile apps) |
| drive_url | URLField | - | Google Drive video/files URL |
| linkedin_url | URLField | - | LinkedIn project URL |
| is_published | BooleanField | - | Publish/unpublish projects |
| created_at | DateTimeField | - | Auto-generated creation date |
| updated_at | DateTimeField | - | Auto-generated update date |

## Example API Response

```json
{
  "id": 1,
  "title": "Chat Application",
  "description": "A real-time chat app built with Django and React",
  "category": "full-stack",
  "category_display": "Full Stack",
  "skills": "Django, React, WebSocket, PostgreSQL",
  "github_url": "https://github.com/user/chat-app",
  "demo_url": "https://chat-app-demo.com",
  "apk_url": null,
  "drive_url": "https://drive.google.com/...",
  "linkedin_url": "https://linkedin.com/...",
  "images": [
    {
      "id": 1,
      "image": "https://example.com/media/projects/2024/01/image.jpg",
      "alt_text": "Dashboard screenshot",
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "is_published": true,
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

## Project Structure

```
team-backend-portfolio/
├── manage.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── portfolio/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── projects/
    ├── migrations/
    ├── __init__.py
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── admin.py
    ├── apps.py
    └── urls.py
```

## Configuration

Edit `.env` file to configure:
- `DEBUG` - Enable/disable debug mode
- `SECRET_KEY` - Django secret key
- `ALLOWED_HOSTS` - Allowed host domains
- `CORS_ALLOWED_ORIGINS` - CORS allowed origins for frontend

## Notes

- Only administrators can add/edit/delete projects through the admin panel
- Public API only returns published projects (`is_published=True`)
- All URL fields are optional
- Projects are ordered by creation date (newest first)
