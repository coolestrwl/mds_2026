Учебный проект, который объединяет ML-сервис на Streamlit с эндпоинтами на FastAPI

Для запуска: 
* > uvicorn backend.api::app --reload
* > streamlit run frontend/Main.py

Смотрим:
* > http://localhost:8501/
* > http://localhost:8000/docs

Команды:
* > python utils/init_db.py