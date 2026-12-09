from pathlib import Path

import numpy as np
import pandas as pd


folder = Path(__file__).resolve().parent
source = folder / "train.csv"
if not source.is_file():
    raise SystemExit("Положи train.csv рядом с программой.")

original = pd.read_csv(source, dtype={"Ticket": str})
start_size = original.shape
data = original.copy()  # Обрабатываем копию, не исходную таблицу.
try:
    rows = int(input("Сколько первых строк показать? "))
    if rows < 0:
        raise ValueError("Число строк не может быть отрицательным.")
except (ValueError, EOFError):
    rows = 5

print("\nЗнакомство с таблицей")
print(data.head(rows))
print("\nПоследние пять строк")
print(data.tail())
print("Начальный размер:", start_size)
print("Столбцы:", ", ".join(data.columns))
print("Типы данных:")
print(data.dtypes)
print("Числовые признаки: Age, Fare, SibSp, Parch")
print("Категории: Pclass, Sex, Embarked, Survived, Cabin")
print(data[["Age", "Fare", "SibSp", "Parch"]].describe().round(2))
print("Пассажиров по классам:")
print(data["Pclass"].value_counts().sort_index())
print("Портов посадки:", data["Embarked"].nunique())

print("\nПропущенные значения")
missing = data.isna().sum()
print(pd.DataFrame({"Пропусков": missing, "Процент": (missing / len(data) * 100).round(2)}))
print("Больше всего пропусков в", missing.idxmax())
age_before = data["Age"].describe()
median_age = data["Age"].median()
data["Age"] = data["Age"].fillna(median_age)
print("Медиана для заполнения возраста:", median_age)
print(pd.DataFrame({"До": age_before, "После": data["Age"].describe()}).round(2))

data = data.dropna(subset=["Embarked"])
if data["Cabin"].isna().mean() > 0.5:
    data = data.drop(columns="Cabin")
    print("Убран столбец Cabin.")
print("Размер после обработки:", data.shape)
print("Оставшиеся пропуски:")
print(data.isna().sum())

print("\nРасчёты NumPy")
survived = data["Survived"].to_numpy()
sex = data["Sex"].to_numpy()
age = data["Age"].to_numpy()
fare = data["Fare"].dropna().to_numpy()
print(f"Общая выживаемость: {np.mean(survived) * 100:.2f}%")
for code, label in [("male", "Мужчины"), ("female", "Женщины")]:
    mask = sex == code
    if mask.any():
        print(f"{label}: выжило {np.mean(survived[mask]) * 100:.2f}%, средний возраст {np.mean(age[mask]):.2f}")
    for outcome, description in [(1, "выжили"), (0, "погибли")]:
        ages = age[mask & (survived == outcome)]
        if len(ages):
            print(f"  {description}: средний возраст {np.mean(ages):.2f}")
        else:
            print(f"  {description}: нет записей")
if len(fare):
    print(f"Цена билета: минимум {np.min(fare):.2f}, максимум {np.max(fare):.2f}, средняя {np.mean(fare):.2f}")
print(f"Разброс возраста (стандартное отклонение): {np.std(age):.2f}")

print("\nФильтры")
men_first = data[(data["Sex"] == "male") & (data["Age"] > 30) & (data["Pclass"] == 1)]
print("Мужчины старше 30 в первом классе:", len(men_first))
print(men_first.head(10))
children_or_women = data[(data["Age"] < 18) | ((data["Sex"] == "female") & (data["Survived"] == 1))]
print("Пассажиры младше 18 или выжившие женщины:", len(children_or_women))
third = data[data["Pclass"] == 3]
print("Пассажиры третьего класса с билетом дороже среднего по классу:",
      len(third[third["Fare"] > third["Fare"].mean()]))
southampton = data[(data["Embarked"] == "S") & data["Age"].between(20, 40)]
print("Пассажиры 20–40 лет из порта S:", len(southampton))

print("\nГруппы")
groups = data.groupby(["Pclass", "Sex"]).agg(
    Пассажиров=("PassengerId", "size"),
    Средний_возраст=("Age", "mean"),
    Выжило_процентов=("Survived", "mean"),
    Средняя_цена=("Fare", "mean"),
)
groups["Выжило_процентов"] *= 100
groups = groups.round(2)
print(groups)
ports = data.groupby("Embarked").agg(Пассажиров=("PassengerId", "size"),
                                     Выжило_процентов=("Survived", "mean"))
ports["Выжило_процентов"] *= 100
print("\nПо порту посадки:")
print(ports.round(2))
by_class = data.groupby("Pclass")["Survived"].mean() * 100
print(f"Самая высокая выживаемость: класс {by_class.idxmax()}, {by_class.max():.2f}%")

clean_file = folder / "titanic_processed.csv"
stats_file = folder / "titanic_statistics.csv"
data.to_csv(clean_file, index=False, encoding="utf-8-sig")
groups.to_csv(stats_file, encoding="utf-8-sig")
print("\nСохранены", clean_file.name, "и", stats_file.name)
print("Размер сохранённой таблицы:", pd.read_csv(clean_file).shape)
