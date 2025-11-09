# Test Buildpacks Python App

Simple Flask application to test Cloud Native Buildpacks deployment.

## Features

- ✅ Flask web framework
- 📊 Health check endpoint
- 🔍 API info endpoint
- 🎨 Beautiful landing page with CSS

## Endpoints

- `GET /` - Landing page
- `GET /health` - Health check
- `GET /api/info` - Application information

## Local Development
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Visit http://localhost:8080

## Deploy with Buildpacks

This app is designed to work with Cloud Native Buildpacks:
```bash
pack build myapp --builder paketobuildpacks/builder:base
docker run -p 8080:8080 myapp
```

## Environment Variables

- `PORT` - Server port (default: 8080)

## License

MIT