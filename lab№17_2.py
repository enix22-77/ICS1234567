import pandas as pd

data = pd.read_csv('data.txt', sep=r'\s+', header=None)

array1 = pd.Series(data[0])
array2 = pd.Series(data[1])

common = array1[array1.isin(array2)].drop_duplicates()

common.to_csv('result.txt', index=False, header=False)

print('Спільні числа:')
print(common)
