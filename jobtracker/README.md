# JobTrack — Job Application Tracker

A full-stack web application to track job applications during your job search. Built with Flask (Python) backend and vanilla JavaScript frontend with SQLite database.

## Features

- **Add & manage applications** — company, role, status, date, location, job URL, notes
- **Status tracking** — Applied, Interview, Offer, Rejected, Ghosted
- **Filter by status** — quickly view applications by stage
- **Live stats dashboard** — see counts by status at a glance
- **Full CRUD REST API** — Create, Read, Update, Delete via RESTful endpoints
- **Responsive UI** — clean, minimal interface

## Tech Stack

- **Backend:** Python, Flask, SQLite
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **API:** RESTful JSON API
- **Database:** SQLite with auto-initialization

## Getting Started

### Prerequisites
- Python 3.8+

### Installation

```bash
# Clone the repository
git clone https://github.com/Antinodee/job-application-tracker.git
cd job-application-tracker

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Then open http://localhost:5000 in your browser.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/applications` | Get all applications (optional `?status=` filter) |
| POST | `/api/applications` | Add new application |
| PUT | `/api/applications/:id` | Update application |
| DELETE | `/api/applications/:id` | Delete application |
| GET | `/api/stats` | Get application counts by status |

## Project Structure

```
jobtracker/
├── app.py              # Flask backend & REST API
├── requirements.txt    # Python dependencies
├── jobtracker.db       # SQLite database (auto-created)
└── templates/
    └── index.html      # Frontend UI
```
