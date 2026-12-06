import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def read_users_csv():
    with open(DATA_DIR / "users.csv", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def read_valid_users():
    return [usuario for usuario in read_users_csv() if usuario["login_valido"].strip().lower() == "true"]


def read_invalid_users():
    return [usuario for usuario in read_users_csv() if usuario["login_valido"].strip().lower() == "false"]


def read_productos_json():
    with open(DATA_DIR / "products.json", encoding="utf-8") as file:
        return json.load(file)
