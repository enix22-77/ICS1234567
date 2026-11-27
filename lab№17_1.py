import pandas as pd

students = [
    'Іваненко',
    'Петренко',
    'Шевченко',
    'Коваленко',
    'Бондаренко',
    'Мельник',
    'Ткаченко',
    'Кравченко',
    'Савченко',
    'Олійник'
]

ages = [18, 19, 18, 20, 19, 18, 19, 20, 18, 19]

grades = [85, 91, 78, 88, 95, 82, 90, 76, 89, 93]

data = {
    'Прізвище': students,
    'Вік': ages,
    'Середній бал': grades
}

df = pd.DataFrame(data)

print(df)

df.to_csv('students.csv', index=False)
