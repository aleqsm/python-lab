import numpy as np

FOND = 3000

studenty = ["Иванов", "Петров", "Сидорова", "Козлов", "Новикова", "Морозов",
            "Волкова", "Соколов", "Лебедева", "Кузнецов", "Попова", "Васильев",
            "Зайцева", "Павлов", "Семенова", "Голубев", "Виноградова", "Богданов",
            "Воробьева", "Федоров", "Михайлова", "Беляев"]

predmety = ["Матан", "Линал", "Программирование", "Базы данных", "Физика"]

np.random.seed(7)
ocenki = np.random.randint(3, 11, (len(studenty), len(predmety)))

print("таблица оценок:")
print(predmety)
for i in range(len(studenty)):
    print(studenty[i], ocenki[i])

sr_student = np.mean(ocenki, axis=1)
print("\nсредний балл студентов:")
for i in range(len(studenty)):
    print(studenty[i], round(float(sr_student[i]), 2))

print("\nлучшие:")
for i in np.where(sr_student == sr_student.max())[0]:
    print(studenty[i], round(float(sr_student[i]), 2))

print("худшие:")
for i in np.where(sr_student == sr_student.min())[0]:
    print(studenty[i], round(float(sr_student[i]), 2))

sr_predmet = np.mean(ocenki, axis=0)
print("\nсредний балл по предметам:")
for i in range(len(predmety)):
    print(predmety[i], round(float(sr_predmet[i]), 2))

print("самый простой предмет:", predmety[np.argmax(sr_predmet)])
print("самый сложный предмет:", predmety[np.argmin(sr_predmet)])

koef = np.zeros(len(studenty))
for i in range(len(studenty)):
    if ocenki[i].min() < 4:
        koef[i] = 0
    elif sr_student[i] >= 8:
        koef[i] = 1.5
    elif sr_student[i] >= 7:
        koef[i] = 1.25
    elif sr_student[i] >= 5:
        koef[i] = 1

stipendii = FOND * koef / koef.sum()

print("\nстипендии, фонд", FOND)
for i in range(len(studenty)):
    if stipendii[i] > 0:
        print(studenty[i], round(float(stipendii[i]), 2))
    else:
        print(studenty[i], "без стипендии")
