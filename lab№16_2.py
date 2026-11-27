import matplotlib.pyplot as plt

continents = [
    'Євразія',
    'Африка',
    'Північна Америка',
    'Південна Америка',
    'Антарктида',
    'Австралія'
]

areas = [
    54759000,
    30370000,
    24709000,
    17840000,
    14000000,
    7692000
]

plt.bar(continents, areas)

plt.xlabel('Материки')
plt.ylabel('Площа, км²')
plt.title('Площі материків')

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
