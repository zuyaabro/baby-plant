# Baby Plant

An AI-powered houseplant identification and care app.

The idea for Baby Plant came from the plants around my house. My mother has been collecting houseplants for years, and I wanted to make it easier for her to care for them. I built Baby Plant so that I could upload a photo of a houseplant, identify it, and receive personalized care instructions in seconds.

## Features

- AI-powered houseplant identification
- Common and scientific plant names
- Plant descriptions and care instructions
- Watering, sunlight, soil, temperature, and humidity recommendations
- Plant care difficulty ratings
- Image upload, preview, and removal
- Client-side and server-side image validation
- Image preprocessing and compression
- Uncertainty and unsupported plant detection
- API error handling
- Responsive user interface

## Screenshots

<table>
  <tr>
    <th>Uploading a Plant Image</th>
    <th>Plant Identification Results</th>
    <th>Dark Mode</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/plantImage.png" width="400" alt="Plant upload"></td>
    <td><img src="docs/screenshots/results.png" width="400" alt="Plant identification results"></td>
    <td><img src="docs/screenshots/darkMode.png" width="400" alt="Dark Mode"></td>
  </tr>
</table>

## Tech Stack

### Frontend

- React
- TypeScript
- Vite
- SCSS

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pillow

### Artificial Intelligence

- Google Gemini API
- Google GenAI Python SDK
- Multimodal image analysis
- Prompt engineering
- Structured JSON outputs

### Development Tools

- Git and GitHub
- ESLint
- npm
- pip
- curl

## How It Works

1. The user uploads a photograph of a houseplant.
2. The frontend validates the image format and file size.
3. React sends the image to the FastAPI backend using multipart/form-data.
4. The backend validates the image's format, size, and integrity.
5. Pillow corrects the image orientation, resizes it, removes metadata,
   and converts it to JPEG.
6. The preprocessed image is Base64-encoded and sent to Gemini alongside
   a structured prompt.
7. Gemini analyzes the image and generates a structured response.
8. Pydantic validates the AI-generated response.
9. The frontend displays the plant information and care instructions.

# Structure

- plant.py — Defines and validates the response structure.
- image_validation.py — Determines whether an image is acceptable.
- image_processing.py — Prepares the image for AI analysis.
- analyze.py — Coordinates these operations and handles HTTP requests and responses.

## AI Analysis Outcomes

| Status            | Description                                            |
| ----------------- | ------------------------------------------------------ |
| identified        | A supported houseplant has been identified             |
| unsupported_plant | The plant is outside the application's scope           |
| uncertain         | The AI cannot confidently identify the plant           |
| not_a_plant       | The image does not contain a recognizable living plant |

The AI is instructed to acknowledge uncertainty rather than invent
plant information. Structured outputs and Pydantic validation help
enforce a consistent response format.

## Image Requirements

- Supported formats: JPEG, PNG, and WebP
- Maximum file size: 5 MiB
- Maximum processed image dimension: 1024 pixels
- Processed image format: JPEG

Images are processed in memory without permanent image storage
by the application.

## Getting Started

### Prerequisites

- Node.js
- npm
- Python 3.12
- A Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/zuyaabro/baby-plant.git
cd baby-plant
```

### 2. Set up the backend

```bash
cd server

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt

cp .env.example .env
```

Create an API key through [Google AI Studio](https://aistudio.google.com/)
and configure the following environment variables in `server/.env`:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-helium
```

Start the backend:

```bash
python -m uvicorn main:app --reload
```

The backend runs at `http://127.0.0.1:8000`.

### 3. Set up the frontend

Open a separate terminal from the project root:

```bash
cd client
npm install
cp .env.example .env
```

Configure `client/.env`:

```env
VITE_API_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Open `http://localhost:5173` in your browser.

## API Endpoints

| Method | Endpoint     | Description                     |
| ------ | ------------ | ------------------------------- |
| GET    | /api/health  | Check backend availability      |
| POST   | /api/analyze | Analyze an uploaded plant image |

The analysis endpoint accepts multipart/form-data with an image
field named `image`.

Interactive API documentation is available at:

http://127.0.0.1:8000/docs

## Decisions

- Separation of concerns through modular components, routes,
  schemas, services, and utilities.
- Runtime response validation using Pydantic.
- Client-side validation for immediate user feedback and
  server-side validation for reliability and security.
- Server-side environment variables to protect API credentials.
- Image preprocessing to reduce bandwidth and AI resource usage.
- Object URL cleanup to prevent unnecessary browser memory usage.
- Structured AI responses to maintain a consistent API contract.

## Limitations

- Currently supports common indoor houseplants only.
- AI-generated identifications and care recommendations may be inaccurate as it's subject to Gemini's capabilities.
- API usage is subject to Gemini's available quota.
- Uploaded images are transmitted to Google Gemini for analysis
  and are subject to Google's applicable data-use policies.

## Future Improvements

- Application-level rate limiting
- Improved network and timeout handling
- Support for additional plant species
- HEIC image support
- Plant disease identification

## Learning Objectives

This project allowed me to explore:

- Python backend development with FastAPI
- Integrating AI services into full-stack applications
- Multimodal AI models and prompt engineering
- Image processing and validation
- Structured AI outputs
- API reliability and error handling
