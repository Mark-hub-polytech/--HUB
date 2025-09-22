Проект: Аналитика интернет-магазина — функциональный учебный проект (Labs 1–4)
Запуск:
1. python -m venv .venv
2. .venv\Scripts\Activate.ps1  (Windows PowerShell) или source .venv/bin/activate
3. pip install -r requirements.txt
4. python tools/gen_seed.py
5. streamlit run app/main.py
Тесты: pytest -q
