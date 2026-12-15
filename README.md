# PlateForward

A simple full-stack food-sharing web app aligned with UN SDG 2 (Zero Hunger) and SDG 12 (Responsible Consumption and Production).

## Features
- List surplus food donations with donor, food, quantity, location and contact details.
- Browse community food listings and their availability.
- Mark a listing as claimed to prevent repeated claiming.
- Dashboard counts for total, available and claimed listings.
- SQLite persistence and responsive interface.

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies: `pip install -r requirements.txt`
4. Start the app: `python app.py`
5. Open `http://127.0.0.1:5000`

The database is created automatically on first run with sample listings. This is an academic prototype; real deployments should add user authentication, verified organisations, food-safety workflows, privacy protections and secure contact handling.
