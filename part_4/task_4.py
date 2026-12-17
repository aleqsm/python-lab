import pandas as pd
import plotly.express as px

SHABLON = "plotly_white"

df = pd.read_csv("train.csv")

print(df.head())
print(df.dtypes)
print(df.describe())
print("пропуски:")
print(df.isnull().sum())

for col in df.columns:
    if df[col].isnull().sum() > 0:
        if df[col].dtype == "object":
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df[col] = df[col].fillna(df[col].median())

print("пропуски после заполнения:", df.isnull().sum().sum())
print("дубликатов:", df.duplicated().sum())
df = df.drop_duplicates()

corr = df.corr(numeric_only=True)
print("матрица корреляции:")
print(corr.round(2))

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

gruppy = df.groupby("Pclass")["Fare"].agg(["count", "mean", "median"])
print("по классам:")
print(gruppy.round(2))

svodnaya = df.pivot_table(values="Fare", index="Pclass", columns="Sex", aggfunc="mean").round(2)
print("сводная таблица:")
print(svodnaya)

vyzhivshie = df[df["Survived"] == 1]
top5 = vyzhivshie.sort_values("Fare", ascending=False).head(5)
print("топ 5 самых дорогих билетов среди выживших:")
print(top5[["Name", "Pclass", "Age", "Fare"]])

fig = px.bar(svodnaya, barmode="group", text_auto=True, template=SHABLON,
             title="Средняя цена билета по классам и полу")
fig.update_layout(xaxis_title="Класс", yaxis_title="Средняя цена")
fig.write_html("bar.html")
fig.show()

fig = px.box(df, x="Pclass", y="Fare", color="Pclass", template=SHABLON,
             title="Разброс цены билета по классам")
fig.update_layout(xaxis_title="Класс", yaxis_title="Цена")
fig.write_html("box.html")
fig.show()

fig = px.scatter(df, x="Age", y="Fare", trendline="ols", template=SHABLON,
                 title="Возраст и цена билета")
fig.update_layout(xaxis_title="Возраст", yaxis_title="Цена")
fig.write_html("scatter.html")
fig.show()

fig = px.imshow(svodnaya, text_auto=True, template=SHABLON,
                title="Тепловая карта средней цены билета")
fig.update_layout(xaxis_title="Пол", yaxis_title="Класс")
fig.write_html("heatmap.html")
fig.show()
