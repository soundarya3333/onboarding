# Onboarding

This is a Flask application for generating employee onboarding reports.

## Deploying to Render

You can easily deploy this application to [Render](https://render.com/).

### Option 1: Using the `render.yaml` file (Blueprint)

1. Connect your GitHub or GitLab repository to Render.
2. Render will automatically detect the `render.yaml` file.
3. Follow the prompts to create the web service.
4. Make sure to set the following Environment Variables in the Render dashboard:
   - `SENDGRID_API_KEY`
   - `GMAIL_ADDRESS`
   - `GMAIL_APP_PASS`

### Option 2: Manual Deployment

1. Create a new **Web Service** on Render.
2. Connect your repository.
3. Select **Python** as the runtime.
4. Set the **Build Command** to: `pip install -r requirements.txt`
5. Set the **Start Command** to: `gunicorn generate_report:app`
6. Add the following **Environment Variables**:
   - `SENDGRID_API_KEY`
   - `GMAIL_ADDRESS`
   - `GMAIL_APP_PASS`

## Running Locally

1. Install dependencies: `pip install -r requirements.txt`
2. Run the application: `python generate_report.py`
3. Access the portal at `http://localhost:5000`

## Running Tests

Run tests using pytest:

```bash
pytest test_app.py
```