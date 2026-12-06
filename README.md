# LungCare

LungCare is a student-built lung health education project. It brings together a multi-page health information website and a small survey-model demonstration. The survey model is an educational prototype, not a clinical tool: it is not validated for diagnosis or personal risk assessment. The image classifier referenced by older backend code is not included in this repository, so image analysis is unavailable.

## Features

- Browse pages covering lung health, symptoms, precautions, diet, and project information.
- Complete an interactive survey that demonstrates the included model in the browser.
- Explore a Flask backend and model-training scripts maintained with the project.
- Open the site on desktop or mobile browsers.

## Repository layout

- `Frontend/` contains the static website, survey interface, and browser model data.
- `backend/` contains the Flask application, survey-model artifacts, and training utilities.
- `space-publish/` contains the static files prepared for the hosted survey demo.

## Run the website locally

The main website is static. From the repository root, run:

```bash
python -m http.server 8000 --directory Frontend
```

Then open `http://localhost:8000` in a browser. The survey demo is also available at [Hugging Face Spaces](https://huggingface.co/spaces/khizarali07/lungcare-demo).

## Backend

The backend source is provided for development and model experimentation. Install the Python packages used by `backend/app.py` and configure any required environment values before running it. No dependency lockfile or complete backend setup guide is currently included, so the static website is the straightforward local entry point.

## Scope and health information

Content and model output are for education only. They do not provide medical advice, diagnose cancer, or estimate an individual's medical risk. Contact a qualified healthcare professional about health concerns.
