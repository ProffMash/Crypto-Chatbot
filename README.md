CryptoBuddy — simple sustainability-aware crypto helper

![CryptoBuddy screenshot or logo](images/img1.png)

Figure: CryptoBuddy demo image (images/img1.png)

What this project is
- A tiny Python CLI chatbot (`src/crypto_chatbot.py` + `src/run_chatbot.py`) that recommends cryptocurrencies based on simple profitability and sustainability heuristics using a small local `data/crypto_db.py`.
- Includes a trivial test suite (`tests/test_bot.py`) and a small optional `src/api_integration.py` for live data (currently empty).

Quick start (Windows PowerShell)
1. Create and activate a virtual environment

```powershell
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

3. Run the chatbot

```powershell
python run_chatbot.py
```

4. Run tests

```powershell
python -m pytest -q
```

Files of interest
- `run_chatbot.py` — small top-level launcher (calls `src.run_chatbot.main`).
- `src/run_chatbot.py` — the real interactive loop.
- `src/crypto_chatbot.py` — chatbot logic and scoring heuristics.
- `data/crypto_db.py` — sample database of coins.
- `tests/test_bot.py` — unit tests for core logic.

Notes and next steps
- `src/api_integration.py` is a placeholder for live data integration (e.g., CoinGecko via `pycoingecko`).
- If you want nicer CLI controls, I can add `argparse` to support non-interactive queries and an option to load live data.
- Consider adding CI (GitHub Actions) that runs `pytest` and optionally linting.

License
- No license included in this repo. Add an appropriate LICENSE file if you plan to publish.
