# **Server Manager**

A simplified version of distributed server management system built with Django REST Framework that allows user to manage virtual servers across multiple devices. The system provides a way to deploy, monitor and manage servers with automatic device assignment and health monitoring.

# **Features**

Server management: Create, update and monitor virtual servers
Device management : Register and track available devices
Automatic assignment: Servers are automatically assigned to online devices
Status management: State machine type for server lifecycle
RESTful API: Clear API endpoints for all operations
Docker Support: Easy deployment with Docker Compose
Auto-subdomain generation: Unique subdomains with conflict resolution

# **Architecture**

#Core Models

##Device

- Purpose: Represents physical/virtual machines that can host servers
- Fields: 'name', 'is_online', 'last_seen'
- Role: Infrastructure layer for server deployment

## Server

- Purpose: Represents virtual servers that can be deployed on devices
- Fields: 'name', 'subdomain', 'status', 'device', 'created_at'
- Role: Application layer for service management
# Server Lifecycle

"""
stopped → starting → running → stopped
↓ ↓
← error ←
"""

## **Project Structure**

"""
server_manager/
├── api/ # Main application
│ ├── models.py # Database models
│ ├── views.py # API views
│ ├── serializer.py # Data serializers
│ ├── urls.py # URL routing
│ └── migrations/ # Database migrations
├── server_manager/ # Django project settings
│ ├── settings.py # Configuration
│ └── urls.py # Main URL routing
├── compose.yaml # Docker Compose configuration
├── Dockerfile # Backend container definition
├── requirements.txt # Python dependencies
└── .env # Environment variables
"""

# **Prerequisites**

- Docker and Docker Compose

# **Environment Setup**

The project includes a ".env" file for security puposes of the database. So, make sure to create .env file as per the template .env.example with your own credentials

# **Starting the application**

1. Start with the docker compose:
   """ docker compose up --build """

2. Run database migrations:
   """ docker compose exec backend python3 manage.py migrate

## **API Endpoints**

### Servers

- `GET /api/servers/` - List all servers
- `POST /api/servers/` - Create a new server
- `GET /api/servers/{id}/` - Get server details
- `PATCH /api/servers/{id}/` - Update server (especially status)

### Devices

- `GET /api/devices/` - List all devices
- `POST /api/devices/` - Register a new device
- `PATCH /api/devices/{id}/` - Update device status

## EXAMPLES:

# Creating a device

POST /api/devices/
{"name": "test"}

# Response

{
"id": 1,
"name": "test",
"is_online": true,
"last_seen": "2025-01-15T10:30:00Z"
}

# Update a device's state & info

PATCH /api/devices/1/
{
"name": "test",
"is_online": false
}

# Response showing device is now offline

{
"id": 1,
"name": "test",
"is_online": false,
"last_seen": "2025-01-16T12:10:30Z"
}

# Create a server

POST /api/servers/
{"name": "goodServer"}

# Response:

{
"id": 1,
"name": "goodServer",
"subdomain": "goodserver",
"status": "stopped",
"created_at": "2025-01-15T10:30:00Z",
"device_id": null
}

# Starting the server

PATCH /api/servers/1/
{"status": "starting"}

# Response shows automatic device assignment and server status is set to running;

{
"id": 1,
"name": "goodServer",
"subdomain": "goodserver",
"status": "running",
"created_at": "2025-01-15T10:30:00Z",
"device_id": 1
}
