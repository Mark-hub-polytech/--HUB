Проект: Аналитика интернет-магазина — функциональный учебный проект (Labs 1–4) Запуск:

python -m venv .venv
.venv\Scripts\Activate.ps1 (Windows PowerShell) или source .venv/bin/activate
pip install -r requirements.txt
python tools/gen_seed.py
streamlit run app/main.py Тесты: pytest -q
