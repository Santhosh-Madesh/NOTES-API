# Notes API

A RESTful API built with Django and Django REST Framework for managing notes. This API provides full CRUD (Create, Read, Update, Delete) operations for notes.

## Features

- **Create** new notes with title and content
- **Read** all notes or a specific note by ID
- **Update** existing notes
- **Delete** notes
- RESTful API design following best practices
- JSON-based communication
- SQLite database for easy setup and development

## Tech Stack

- **Django** 5.2.7
- **Django REST Framework**
- **SQLite** (development database)

## Project Structure

```
NOTES-API/
├── NOTESAPI/
│   ├── API/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py          # Notes model definition
│   │   ├── serializer.py      # DRF serializers
│   │   ├── urls.py            # API URL routing
│   │   ├── views.py           # API views/controllers
│   │   └── migrations/        # Database migrations
│   ├── NOTESAPI/
│   │   ├── settings.py        # Django settings
│   │   ├── urls.py            # Main URL configuration
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── db.sqlite3             # SQLite database
│   └── manage.py              # Django management script
├── requirements.txt           # Python dependencies
└── README.md
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Santhosh-Madesh/NOTES-API.git
   cd NOTES-API
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   cd NOTESAPI
   pip install -r ../requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for admin access)
   ```bash
   python manage.py createsuperuser
   ```

## Running the Server

From the `NOTESAPI` directory:

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

### Base URL
```
http://127.0.0.1:8000/api/
```

### Endpoints

#### 1. Get All Notes
- **URL:** `/api/notes/`
- **Method:** `GET`
- **Description:** Retrieve all notes
- **Response:**
  ```json
  [
    {
      "id": 1,
      "title": "My First Note",
      "content": "This is the content of my note"
    },
    {
      "id": 2,
      "title": "Another Note",
      "content": "More content here"
    }
  ]
  ```

#### 2. Create a Note
- **URL:** `/api/notes/`
- **Method:** `POST`
- **Description:** Create a new note
- **Request Body:**
  ```json
  {
    "title": "New Note Title",
    "content": "Note content here"
  }
  ```
- **Success Response:**
  ```json
  {
    "id": 1,
    "title": "New Note Title",
    "content": "Note content here"
  }
  ```
- **Error Response:**
  ```json
  {
    "detail": "Invalid JSON format"
  }
  ```

#### 3. Get a Specific Note
- **URL:** `/api/notes/<id>/`
- **Method:** `GET`
- **Description:** Retrieve a specific note by ID
- **Example:** `/api/notes/1/`
- **Success Response:**
  ```json
  {
    "id": 1,
    "title": "My First Note",
    "content": "This is the content of my note"
  }
  ```
- **Error Response:**
  ```json
  {
    "details": "Error DoesNotExist occured"
  }
  ```

#### 4. Update a Note
- **URL:** `/api/notes/<id>/`
- **Method:** `PUT`
- **Description:** Update an existing note
- **Example:** `/api/notes/1/`
- **Request Body:**
  ```json
  {
    "title": "Updated Title",
    "content": "Updated content"
  }
  ```
- **Success Response:**
  ```json
  {
    "id": 1,
    "title": "Updated Title",
    "content": "Updated content"
  }
  ```
- **Error Response:**
  ```json
  {
    "details": "Invalid JSON format"
  }
  ```

#### 5. Delete a Note
- **URL:** `/api/notes/<id>/`
- **Method:** `DELETE`
- **Description:** Delete a note by ID
- **Example:** `/api/notes/1/`
- **Success Response:**
  ```json
  {
    "detail": "Objects successfully deleted"
  }
  ```
- **Error Response:**
  ```json
  {
    "details": "error DoesNotExist occured"
  }
  ```

## Data Model

### Notes Model

```python
class Notes(models.Model):
    id = models.AutoField(primary_key=True)  # Auto-generated
    title = models.CharField(max_length=50)   # Required
    content = models.CharField(max_length=300) # Required
```

**Fields:**
- `id`: Auto-generated primary key
- `title`: Note title (max 50 characters)
- `content`: Note content (max 300 characters)

## Example Usage

### Using cURL

**Get all notes:**
```bash
curl http://127.0.0.1:8000/api/notes/
```

**Create a note:**
```bash
curl -X POST http://127.0.0.1:8000/api/notes/ \
  -H "Content-Type: application/json" \
  -d '{"title": "My Note", "content": "This is my note content"}'
```

**Get a specific note:**
```bash
curl http://127.0.0.1:8000/api/notes/1/
```

**Update a note:**
```bash
curl -X PUT http://127.0.0.1:8000/api/notes/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title", "content": "Updated content"}'
```

**Delete a note:**
```bash
curl -X DELETE http://127.0.0.1:8000/api/notes/1/
```

### Using Python Requests

```python
import requests

# Base URL
base_url = "http://127.0.0.1:8000/api"

# Create a note
response = requests.post(
    f"{base_url}/notes/",
    json={"title": "My Note", "content": "Note content"}
)
print(response.json())

# Get all notes
response = requests.get(f"{base_url}/notes/")
print(response.json())

# Get a specific note
response = requests.get(f"{base_url}/notes/1/")
print(response.json())

# Update a note
response = requests.put(
    f"{base_url}/notes/1/",
    json={"title": "Updated Title", "content": "Updated content"}
)
print(response.json())

# Delete a note
response = requests.delete(f"{base_url}/notes/1/")
print(response.json())
```

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to manage notes through the web interface.

You'll need to create a superuser first if you haven't already:
```bash
python manage.py createsuperuser
```

## Development

### Running Tests

```bash
python manage.py test
```

### Creating New Migrations

After modifying models:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Database Reset

To reset the database:
```bash
# Delete the database file
rm NOTESAPI/db.sqlite3

# Recreate migrations
python manage.py migrate
```

## Dependencies

- **Django**: Web framework
- **djangorestframework**: REST API toolkit

See `requirements.txt` for specific versions.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Future Enhancements

- User authentication and authorization
- Note categories/tags
- Search functionality
- Pagination for large datasets
- Rate limiting
- Documentation with Swagger/OpenAPI
- Docker containerization
- PostgreSQL support for production

## Support

For issues, questions, or contributions, please open an issue on the repository.

