# Company API Documentation

## Overview
This API provides CRUD operations for the Company model. The API automatically handles Party creation when creating a Company, so you don't need to provide a `party_id` - instead, you provide the Party fields directly.

## Endpoints

### Base URL
```
/api/companies/
```

## API Endpoints

### 1. Create Company
**POST** `/api/companies/`

Creates a new company with an associated party.

**Request Body:**
```json
{
    "name": "Acme Corporation",
    "party": {
        "code": "ACME001",
        "first_name": "John",
        "last_name": "Doe",
        "document_type": "ruc",
        "document_number": "12345678901",
        "date_of_birth": "1980-01-01",
        "place_of_birth": "New York",
        "nationality": "American",
        "gender": "Male",
        "marital_status": "Single",
        "type": "legal",
        "origin": "domestic"
    }
}
```

**Response:**
```json
{
    "id": 1,
    "name": "Acme Corporation",
    "party": {
        "id": 1,
        "code": "ACME001",
        "first_name": "John",
        "last_name": "Doe",
        "document_type": "ruc",
        "document_number": "12345678901",
        "date_of_birth": "1980-01-01",
        "place_of_birth": "New York",
        "nationality": "American",
        "gender": "Male",
        "marital_status": "Single",
        "type": "legal",
        "origin": "domestic"
    }
}
```

### 2. List Companies
**GET** `/api/companies/`

Returns a list of all companies with their associated party information.

**Response:**
```json
[
    {
        "id": 1,
        "name": "Acme Corporation",
        "party": {
            "id": 1,
            "code": "ACME001",
            "first_name": "John",
            "last_name": "Doe",
            "document_type": "ruc",
            "document_number": "12345678901",
            "date_of_birth": "1980-01-01",
            "place_of_birth": "New York",
            "nationality": "American",
            "gender": "Male",
            "marital_status": "Single",
            "type": "legal",
            "origin": "domestic"
        }
    }
]
```

### 3. Get Company Details
**GET** `/api/companies/{id}/`

Returns detailed information about a specific company.

**Response:**
```json
{
    "id": 1,
    "name": "Acme Corporation",
    "party": {
        "id": 1,
        "code": "ACME001",
        "first_name": "John",
        "last_name": "Doe",
        "document_type": "ruc",
        "document_number": "12345678901",
        "date_of_birth": "1980-01-01",
        "place_of_birth": "New York",
        "nationality": "American",
        "gender": "Male",
        "marital_status": "Single",
        "type": "legal",
        "origin": "domestic"
    }
}
```

### 4. Update Company
**PUT** `/api/companies/{id}/`

Updates a company and its associated party information.

**Request Body:**
```json
{
    "name": "Acme Corporation Updated",
    "party": {
        "code": "ACME001",
        "first_name": "John",
        "last_name": "Smith",
        "document_type": "ruc",
        "document_number": "12345678901",
        "date_of_birth": "1980-01-01",
        "place_of_birth": "Los Angeles",
        "nationality": "American",
        "gender": "Male",
        "marital_status": "Married",
        "type": "legal",
        "origin": "domestic"
    }
}
```

### 5. Partial Update Company
**PATCH** `/api/companies/{id}/`

Updates specific fields of a company.

**Request Body:**
```json
{
    "name": "New Company Name",
    "party": {
        "last_name": "New Last Name"
    }
}
```

### 6. Delete Company
**DELETE** `/api/companies/{id}/`

Deletes a company (note: this will not delete the associated party).

### 7. Get Party Details for Company
**GET** `/api/companies/{id}/party_details/`

Returns only the party information for a specific company.

**Response:**
```json
{
    "id": 1,
    "code": "ACME001",
    "first_name": "John",
    "last_name": "Doe",
    "document_type": "ruc",
    "document_number": "12345678901",
    "date_of_birth": "1980-01-01",
    "place_of_birth": "New York",
    "nationality": "American",
    "gender": "Male",
    "marital_status": "Single",
    "type": "legal",
    "origin": "domestic"
}
```

## Party Model Fields

The Party model includes the following fields:

- `code`: Unique identifier code (optional)
- `first_name`: First name (optional)
- `last_name`: Last name (optional)
- `document_type`: Type of document (choices: passport, dni, ci, ruc, other)
- `document_number`: Document number
- `date_of_birth`: Date of birth (YYYY-MM-DD format)
- `place_of_birth`: Place of birth
- `nationality`: Nationality
- `gender`: Gender
- `marital_status`: Marital status
- `type`: Person type
- `origin`: Person origin

## Authentication

All endpoints require authentication. Make sure to include the appropriate authentication headers in your requests.

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful GET, PUT, PATCH requests
- `201 Created`: Successful POST request
- `204 No Content`: Successful DELETE request
- `400 Bad Request`: Invalid data provided
- `401 Unauthorized`: Authentication required
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Example Usage with curl

```bash
# Create a new company
curl -X POST http://localhost:8000/api/companies/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "name": "Tech Solutions Inc",
    "party": {
        "code": "TECH001",
        "first_name": "Jane",
        "last_name": "Smith",
        "document_type": "ruc",
        "document_number": "98765432109",
        "type": "legal",
        "origin": "domestic"
    }
}'

# Get all companies
curl -X GET http://localhost:8000/api/companies/ \
  -H "Authorization: Bearer YOUR_TOKEN"

# Get specific company
curl -X GET http://localhost:8000/api/companies/1/ \
  -H "Authorization: Bearer YOUR_TOKEN"

# Update company
curl -X PUT http://localhost:8000/api/companies/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "name": "Updated Tech Solutions Inc",
    "party": {
        "code": "TECH001",
        "first_name": "Jane",
        "last_name": "Johnson",
        "document_type": "ruc",
        "document_number": "98765432109",
        "type": "legal",
        "origin": "domestic"
    }
}'

# Delete company
curl -X DELETE http://localhost:8000/api/companies/1/ \
  -H "Authorization: Bearer YOUR_TOKEN"
``` 