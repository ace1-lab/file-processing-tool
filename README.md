# File Processing Tool

A Flask-based web application for uploading, processing, and managing files.

## Features

- Upload files (TXT, PDF, MD, CSV)
- View all uploaded files
- Process files (word count)
- Download files
- Delete files

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Access the application:**
   Open your browser and navigate to `http://localhost:5000`

## Project Structure

- `app.py` - Main application entry point
- `config.py` - Configuration settings
- `models.py` - Database models
- `controllers.py` - Route handlers
- `repositories.py` - Data access layer
- `services.py` - Business logic
- `templates/` - HTML templates
- `static/` - CSS styles
- `uploads/` - Directory for uploaded files

## Database

The application uses SQLite by default. The database file (`data.db`) will be created automatically on first run.

