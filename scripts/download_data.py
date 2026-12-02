from datasets import load_dataset   # клиент Hugging Face
from pathlib import Path

raw_dir = Path("data/raw")          # исходные данные храним здесь
raw_dir.mkdir(parents=True, exist_ok=True)
raw_path = raw_dir / "toxic_dialogue_raw.csv"

if raw_path.exists():               # raw не перезаписываем: качаем один раз
    print("Файл уже скачан:", raw_path)
else:
    ds = load_dataset("MarkProMaster229/toxic_dialogue")  # ~68 МБ, один раз
    df = ds["train"].to_pandas()    # переводим в таблицу pandas
    df.to_csv(raw_path, index=False)  # сохраняем без изменений и без индекса
    print("Сохранено строк:", len(df))  # ожидаем 658346