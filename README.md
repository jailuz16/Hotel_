
# Hotel Oasis - Proyecto entregable (variante)

Estructura:
- reservation_app/: codigo Flask (app diferente)
- data/dataset_defects.csv: 500 registros simulados
- analytics/: metrics different implementation
- tools/: scripts para poblar DB and simulate executions
- Matriz_Riesgo_RPN_oasis.xlsx
- Presentacion_Release_Oasis.pptx

Uso rapido:
1. Crear y activar venv
2. pip install -r requirements.txt
3. python tools/setup_db.py
4. python -m reservation_app.app
5. pytest --html=outputs/oasis_report.html
6. python tools/simulate_oasis.py
7. python tools/generate_oasis_dash.py
