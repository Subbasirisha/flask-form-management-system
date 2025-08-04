# Flask Form Management System

A simple web-based form management system built with Flask that allows users to add, view, search, filter, and delete form entries.

## Features

- ✅ Add new form entries with personal information
- ✅ View all entries with search and filtering capabilities
- ✅ Delete specific entries
- ✅ Search by name or email
- ✅ Filter by age range (min/max)
- ✅ In-memory data storage
- ✅ Docker containerization support

## Technologies Used

- **Backend**: Python 3.11, Flask 2.3.3
- **Frontend**: HTML (embedded in Flask routes)
- **Containerization**: Docker
- **Storage**: In-memory (list-based)

## Project Structure

```
flask-form-app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── .dockerignore         # Docker ignore file
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## Installation & Setup

### Option 1: Run with Docker (Recommended)

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd flask-form-app
   ```

2. **Build and run with Docker:**
   ```bash
   docker build -t flask-form-app .
   docker run -p 5000:5000 flask-form-app
   ```

3. **Or use Docker Compose:**
   ```bash
   docker-compose up --build
   ```

4. **Access the application:**
   Open your browser and go to `http://localhost:5000`

### Option 2: Run Locally

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd flask-form-app
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Access the application:**
   Open your browser and go to `http://localhost:5000`

## Usage

### Adding Entries
1. Go to the home page (`/`)
2. Fill out the form with:
   - Name (required)
   - Email (required)
   - Age (required)
   - Address (required)
   - Phone (required)
3. Click "Add Entry"

### Viewing Entries
1. Click "View All Entries" or go to `/view`
2. Use search box to find entries by name or email
3. Use age filters (min/max) to filter by age range

### Deleting Entries
1. Click "Delete Entries" or go to `/delete`
2. Find the entry you want to delete
3. Click "Delete" and confirm

## API Endpoints

| Method | Endpoint       | Description                         |
|--------|----------------|-------------------------------------|
| GET    | `/`            | Home page with add form             |
| POST   | `/add`         | Add new form entry                  |
| GET    | `/view`        | View all entries with search/filter |
| GET    | `/delete`      | Delete page with all entries        |
| GET    | `/delete/<id>` | Delete specific entry by ID         |

## Docker Configuration

The application includes Docker support with:
- **Dockerfile**: Multi-stage build with Python 3.11 slim
- **docker-compose.yml**: Easy development setup
- **.dockerignore**: Optimized build context

## Development

### Prerequisites
- Python 3.11+
- Flask 2.3.3+
- Docker (optional)

### Running in Development Mode
```bash
export FLASK_ENV=development
export FLASK_DEBUG=1
python app.py
```

## Data Storage

**Note**: This application uses in-memory storage. Data will be lost when the application restarts. For production use, consider integrating with a database like:
- SQLite (for simple use cases)
- PostgreSQL (for production)
- MongoDB (for document-based storage)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Future Enhancements

- [ ] Add database integration (SQLite/PostgreSQL)
- [ ] Implement user authentication
- [ ] Add data validation and error handling
- [ ] Create proper HTML templates
- [ ] Add CSS styling and responsive design
- [ ] Implement pagination for large datasets
- [ ] Add export functionality (CSV/PDF)
- [ ] Add unit tests

## License

This project is open source and available under the [MIT License]

## Contact

Your Name - your.email@example.com

Project Link: [https://github.com/yourusername/flask-form-app](https://github.com/yourusername/flask-form-app)