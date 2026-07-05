# Inventory Management System

## Project Overview

This project is a Flask-based REST API for managing inventory in a retail store. It supports full CRUD operations, integrates with the OpenFoodFacts API to retrieve product information by barcode, and includes a command-line interface (CLI) for interacting with the API.

---

## Features

- View all inventory items
- View a single inventory item
- Add a new inventory item
- Update an existing inventory item
- Delete an inventory item
- Search products using the OpenFoodFacts API
- Command Line Interface (CLI)
- Unit tests using pytest

---

## Technologies Used

- Python
- Flask
- Requests
- Pytest

---

## Installation

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Navigate into the project:

```bash
cd inventory-management-system
```

3. Create and activate a virtual environment.

4. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Flask server:

```bash
python app.py
```

In another terminal, run the CLI:

```bash
python cli.py
```

---

## Running Tests

```bash
pytest
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home route |
| GET | /inventory | Get all inventory |
| GET | /inventory/<id> | Get one inventory item |
| POST | /inventory | Add inventory item |
| PATCH | /inventory/<id> | Update inventory item |
| DELETE | /inventory/<id> | Delete inventory item |
| GET | /search/<barcode> | Search OpenFoodFacts |

---

## Author

Stephen Muasya