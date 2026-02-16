# Resume Analyzer Backend

A FastAPI backend for analyzing and comparing resumes with job descriptions using Google's free Gemini API.

## Features

- **Resume Analysis**: Upload PDF resume and job description to get AI-powered recommendations
- **Smart Comparison**: Uses Google's Gemini API to compare resume content with job requirements
- **Detailed Recommendations**: Provides specific suggestions to improve resume for the target job
- **Key Matching**: Identifies skills and experiences that match the job description
- **Gap Analysis**: Highlights missing elements from the job description
- **CORS Enabled**: Ready to integrate with React frontend
- **Fast and Efficient**: Async FastAPI implementation

## Tech Stack

- **FastAPI**: Modern Python web framework
- **Uvicorn**: ASGI server
- **PyPDF2**: PDF text extraction
- **Google Generative AI**: Gemini API for intelligent analysis
- **Pydantic**: Data validation

## Setup

### Prerequisites

- Python 3.10+
- Free Google Gemini API key (get it from [Google AI Studio](https://aistudio.google.com/app/apikey))

### Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd smart-assistant
```

2. Create a virtual environment:

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set up environment variables:

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_actual_api_key_here
```

### Running the Server

```bash
uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`

- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Alternative Docs**: http://localhost:8000/redoc (ReDoc)
- **Health Check**: http://localhost:8000/health

## API Endpoints

### Health Check

```
GET /health
```

Returns the health status of the API.

### Analyze Resume

```
POST /api/comparison/analyze
```

**Request:**

- `resume`: PDF file (multipart/form-data)
- `job_description`: Job description text (form data)

**Response:**

```json
{
  "recommendations": [
    "Add specific metrics to your achievements",
    "Include relevant keywords from the job description"
  ],
  "summary": "Your resume has good foundational skills but lacks specific metrics...",
  "key_matches": [
    "Python programming experience",
    "API development background"
  ],
  "missing_elements": ["Experience with FastAPI", "Cloud deployment experience"]
}
```

## Environment Variables

| Variable          | Description                            | Example                                       |
| ----------------- | -------------------------------------- | --------------------------------------------- |
| `GEMINI_API_KEY`  | Google Generative AI API key           | `AIzaSy...`                                   |
| `ALLOWED_ORIGINS` | CORS allowed origins (comma-separated) | `http://localhost:3000,http://localhost:5173` |

## Project Structure

```
smart-assistant/
├── app/
│   ├── models/
│   │   └── schemas.py          # Pydantic models
│   ├── routes/
│   │   ├── comparison.py        # Comparison endpoints
│   │   └── health.py            # Health check
│   ├── services/
│   │   └── gemini_service.py    # Gemini API integration
│   ├── utils/
│   │   └── pdf_processor.py     # PDF text extraction
│   ├── config.py                # Configuration
│   └── main.py                  # FastAPI app
├── requirements.txt
├── .env.example
└── README.md
```

## Usage Example

```python
import requests

# Prepare files
files = {
    'resume': open('resume.pdf', 'rb'),
    'job_description': (None, "Job description text...")
}

# Make request
response = requests.post(
    'http://localhost:8000/api/comparison/analyze',
    files=files
)

# Get recommendations
recommendations = response.json()
print(recommendations)
```

## React Integration

```javascript
const formData = new FormData();
formData.append("resume", resumePdfFile);
formData.append("job_description", jobDescriptionText);

fetch("http://localhost:8000/api/comparison/analyze", {
  method: "POST",
  body: formData,
})
  .then((res) => res.json())
  .then((data) => console.log(data))
  .catch((err) => console.error(err));
```

## Error Handling

The API returns appropriate HTTP status codes:

- `200`: Successful analysis
- `400`: Invalid input (missing file, invalid PDF, empty job description)
- `500`: Server error

## Security Notes

- Keep your `.env` file with API keys **private** and never commit it
- Use environment variables for sensitive data
- The CORS middleware is configured for specified origins only
- Add authentication/authorization if needed for production

## Future Enhancements

- [ ] Batch resume analysis
- [ ] Resume template suggestions
- [ ] Job description improvement recommendations
- [ ] Interview preparation tips based on resume vs job fit
- [ ] Database to store analysis history
- [ ] User authentication system

## License

MIT

## Support

For issues and questions, please open an issue in the repository.
