# MLB Stats Searcher

A web app for looking up MLB players and viewing their batting or pitching stats by season. The Python backend uses FastAPI to serve the site and fetch data from the MLB Stats API. The frontend uses HTML, CSS, and JavaScript.

## Run locally

1. Clone the repository and enter the project folder.

   ```bash
   git clone https://github.com/OB123229/mlb-stats-searcher.git
   cd mlb-stats-searcher
   ```

2. With Python 3 installed, create and activate a virtual environment.

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, use `py -m venv .venv` and then `.\.venv\Scripts\Activate.ps1`.

3. Install the dependencies and start FastAPI from the project folder.

   ```bash
   python -m pip install fastapi uvicorn requests
   python -m uvicorn finalback:app --reload
   ```

4. Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser. Search for a player, pick a season, and select the stats you want to see.

Player searches and stats require an internet connection.
