import os
import pandas as pd
from datetime import datetime

CSV_PATH = os.path.join("data", "attendance.csv")

def init_csv():
    os.makedirs("data", exist_ok=True)
    # Si no existe o está vacío, lo iniciamos correctamente
    if not os.path.exists(CSV_PATH) or os.path.getsize(CSV_PATH) == 0:
        df = pd.DataFrame(columns=["name", "date", "time"])
        df.to_csv(CSV_PATH, index=False)

def already_registered_today(name: str) -> bool:
    init_csv()  # asegurar que tenga encabezados
    df = pd.read_csv(CSV_PATH)
    if df.empty:
        return False
    today = datetime.now().strftime("%Y-%m-%d")
    return ((df["name"] == name) & (df["date"] == today)).any()

def register_attendance(name: str) -> bool:
    init_csv()
    if already_registered_today(name):
        return False
    now = datetime.now()
    df = pd.read_csv(CSV_PATH)
    new_row = pd.DataFrame([{
        "name": name,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S")
    }])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(CSV_PATH, index=False)
    return True
