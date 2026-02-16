# Resume Analyzer - FastAPI Backend Setup

## Project Completed ✓

This is a complete FastAPI backend for resume analysis using Google's Gemini API.

### What's Included

✅ **FastAPI Framework** - Modern async Python web framework
✅ **PDF Processing** - Extract text from resume PDFs
✅ **Gemini API Integration** - AI-powered resume analysis
✅ **CORS Enabled** - Ready for React frontend integration
✅ **Error Handling** - Comprehensive error handling and validation
✅ **Environment Configuration** - Easy setup with .env files
✅ **API Documentation** - Swagger UI and ReDoc automatically generated

### Quick Start

1. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Setup Environment**

   ```bash
   cp .env.example .env
   # Edit .env and add your Gemini API key from https://aistudio.google.com/app/apikey
   ```

3. **Run the Server**

   ```bash
   uvicorn app.main:app --reload
   ```

4. **Access API**
   - Main API: http://localhost:8000
   - Swagger Docs: http://localhost:8000/docs
   - ReDoc Docs: http://localhost:8000/redoc
   - Health Check: http://localhost:8000/health

### API Features

#### POST /api/comparison/analyze

Upload a resume PDF and job description text to get AI-powered recommendations.

**Returns:**

- List of specific recommendations to improve resume
- Overall fit summary
- Key matches with job requirements
- Missing skills/experience gaps

### Project Structure

```
app/
├── main.py                 # FastAPI application
├── config.py              # Configuration management
├── models/
│   └── schemas.py         # Pydantic models
├── routes/
│   ├── comparison.py      # Resume comparison endpoints
│   └── health.py          # Health check endpoint
├── services/
│   └── gemini_service.py  # Gemini API integration
└── utils/
    └── pdf_processor.py   # PDF extraction utilities
```

### Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key
- `ALLOWED_ORIGINS`: CORS allowed origins (default: http://localhost:3000,http://localhost:5173)

### Next Steps

1. Get your free Gemini API key: https://aistudio.google.com/app/apikey
2. Add it to `.env`
3. Run the server and test with the Swagger UI
4. Connect your React frontend

### React Integration

The API is CORS-enabled for React applications on ports 3000 and 5173. You can easily integrate it with your React app using fetch or axios.

See README.md for complete documentation and examples.
