# Takeover Infinity Toolkit - Agent Guide

This document provides instructions for agents and developers working on the Takeover Infinity Toolkit.

## Project Structure

The project has been refactored for clarity and maintainability. Key directories and files include:

- **`app.py`**: The main Flask web application that serves the user interface and handles backend logic.
- **`config.py`**: Contains all configuration settings, including file paths and API keys. All paths are now relative to the project root.
- **`ai_planner.py`**: Home of the `AIPlanner` class, which is responsible for generating simulated attack plans.
- **`requirements.txt`**: Lists all Python dependencies. Use `pip install -r requirements.txt` to install them.
- **`Procfile`**: Defines the command to run the web application using `gunicorn`.
- **`templates/`**: Contains the `index.html` file for the web interface.
- **`static/`**: For any static assets like CSS or JavaScript files (currently empty).
- **`modules/`**: Contains the individual (simulated) tool scripts.
- **`logs/`**: Where the `operation.log` file is stored.

## Key Features

### AI Attack Planner

The core feature of this toolkit is the **AI Attack Planner**. It allows a user to describe a target in natural language (e.g., "a corporate file server"), and the AI will generate a step-by-step "attack plan" using the available tools from the `modules/` directory.

The `AIPlanner` class in `ai_planner.py` sends a structured prompt to a generative AI model, asking for a plan in JSON format. The web interface then displays this plan and allows the user to "execute" it, which runs the simulated tools in sequence.

## How to Run the Application

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Set Environment Variables**:
    The application requires an OpenAI API key. Set it as an environment variable:
    ```bash
    export OPENAI_API_KEY='your_actual_api_key'
    ```

3.  **Run the Application**:
    For development, you can run `app.py` directly:
    ```bash
    python3 app.py
    ```
    For production, use the `gunicorn` server as defined in the `Procfile`:
    ```bash
    gunicorn app:app
    ```
    The application will be available at `http://127.0.0.1:8000` (or `http://127.0.0.1:8080` in debug mode).

## Important Notes

- All "hacking" tools in the `modules/` directory are **simulations**. They do not perform any real attacks. Their purpose is to create a realistic narrative for the AI Attack Planner.
- The `config.py` file is designed to be the single source of truth for all configuration. If you add new paths or settings, add them there.