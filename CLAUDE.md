# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Film Recommender System that recommends movies based on:
- Number of people watching together
- Type of evening/mood desired
- Genre preferences

**Architecture:**
- **Backend:** Python-based recommendation engine that processes the TMDB dataset
- **Frontend:** Angular application with a form-based UI
- **Output:** Top 10 movie recommendations

## Dataset

**File:** `TMDB_all_movies.csv` (1.1M+ movies, ~670MB)

**Key columns:**
- Basic info: `id`, `title`, `release_date`, `runtime`, `status`
- Ratings: `vote_average`, `vote_count`, `imdb_rating`, `imdb_votes`, `popularity`
- Content: `genres`, `overview`, `tagline`, `original_language`
- People: `cast`, `director`, `writers`, `producers`, `director_of_photography`, `music_composer`
- Production: `production_companies`, `production_countries`, `budget`, `revenue`
- Media: `poster_path`, `imdb_id`

**Note:** Genre and cast fields are comma-separated strings that need parsing.

## Project Structure (To Be Created)

Expected directory layout:
```
backend/          # Python recommendation engine
  ├── src/
  ├── tests/
  └── requirements.txt
frontend/         # Angular application
  ├── src/
  └── angular.json
```

## Development Commands

### Backend (Python)
```bash
# Install dependencies
pip install -r backend/requirements.txt

# Run recommendation engine
python backend/src/main.py

# Run tests
pytest backend/tests/
```

### Frontend (Angular)
```bash
# Install dependencies
cd frontend && npm install

# Development server
ng serve

# Build for production
ng build

# Run tests
ng test

# Run linter
ng lint
```

## Implementation Considerations

### Recommendation Engine
- The system receives user input (number of people, evening type, genre preferences)
- Should return exactly 10 movie recommendations
- Consider filtering by:
  - Genre matching
  - Rating thresholds (vote_average, imdb_rating)
  - Runtime appropriateness for the type of evening
  - Popularity and vote_count for quality assurance

### Frontend Requirements
- Form-based interface for collecting:
  - Number of people (dropdown/number input)
  - Type of evening (radio buttons/dropdown)
  - Genre preferences (multi-select checkboxes)
- Display results as a list of 10 movies with relevant details
- Consider showing: title, poster, overview, rating, runtime, genres

### Data Processing
- CSV parsing will be required in Python (use pandas)
- Genre field contains comma-separated values (e.g., "Comedy, Drama, Romance")
- Cast and crew fields are also comma-separated
- Handle missing values appropriately (many fields have empty strings or 0.0)

## API Design

Consider a simple REST API structure:
```
POST /api/recommend
Request: {
  "numPeople": 2,
  "eveningType": "romantic",
  "genres": ["Romance", "Comedy"]
}
Response: {
  "recommendations": [
    {
      "id": "...",
      "title": "...",
      "overview": "...",
      "genres": "...",
      "rating": ...,
      "runtime": ...,
      "posterPath": "..."
    }
  ]
}
```
