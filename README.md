# Spy Cat Agency Management System 🐱‍👤

A Django REST API for managing spy cats, missions, and targets for the Spy Cat Agency (SCA).

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip
- Git

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/121mlvin/spy-cat-agency.git
cd spy-cat-agency
```

2. **Create and activate virtual environment**

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run database migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create superuser (optional, for admin panel)**
```bash
python manage.py createsuperuser
```

6. **Start the development server**
```bash
python manage.py runserver
```

The API will be available at: **http://localhost:8000/api/**

Admin panel: **http://localhost:8000/admin/**

## 📖 API Documentation

### Base URL
```
http://localhost:8000/api/
```

### Endpoints

#### Spy Cats

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/cats/` | List all spy cats |
| GET | `/cats/{id}/` | Get single spy cat |
| POST | `/cats/` | Create new spy cat |
| PATCH | `/cats/{id}/` | Update cat salary |
| DELETE | `/cats/{id}/` | Delete spy cat |

#### Missions

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/missions/` | List all missions |
| GET | `/missions/{id}/` | Get single mission |
| POST | `/missions/` | Create mission with targets |
| PATCH | `/missions/{id}/assign-cat/` | Assign cat to mission |
| PATCH | `/missions/{id}/targets/{target_id}/` | Update target |
| PATCH | `/missions/{id}/complete/` | Complete mission |
| DELETE | `/missions/{id}/` | Delete mission |

### Example Requests

#### Create a Spy Cat
```json
POST /api/cats/
{
  "name": "Agent Whiskers",
  "years_of_experience": 5,
  "breed": "Siamese",
  "salary": 50000.00
}
```

**Valid Breeds**: Must match TheCatAPI breeds (e.g., "Siamese", "Persian", "Maine Coon", "British Shorthair", "Abyssinian")

#### Create a Mission
```json
POST /api/missions/
{
  "targets": [
    {
      "name": "Target Alpha",
      "country": "USA",
      "notes": "High priority intelligence target"
    },
    {
      "name": "Target Beta",
      "country": "UK",
      "notes": "Secondary surveillance target"
    }
  ]
}
```

**Constraints**: 
- Minimum 1 target, maximum 3 targets per mission

#### Assign Cat to Mission
```json
PATCH /api/missions/1/assign-cat/
{
  "cat_id": 1
}
```

#### Update Target
```json
PATCH /api/missions/1/targets/1/
{
  "notes": "Target located. Under surveillance.",
  "complete": false
}
```

#### Complete Target
```json
PATCH /api/missions/1/targets/1/
{
  "complete": true
}
```

## 🧪 Testing

### Manual Testing

1. **Using Postman**
   - Import the Postman collection
   - Run requests in sequence

2. **Using Django REST Framework Browsable API**
   - Navigate to http://localhost:8000/api/
   - Use the web interface to test endpoints


### Test Workflow Example

1. Create 2 spy cats
2. Create a mission with 2 targets
3. Assign first cat to the mission
4. Try assigning second cat (should fail - mission already assigned)
5. Update notes on target 1
6. Mark target 1 as complete
7. Try updating notes on target 1 (should fail - target frozen)
8. Complete target 2
9. Complete the mission
10. Try deleting the mission (should fail - assigned to cat)


