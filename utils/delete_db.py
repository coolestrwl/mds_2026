import os


db_path = "models.db"
    

if os.path.exists(db_path):
    os.remove(db_path)
