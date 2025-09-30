
print()
print("** UNIT CONVERTER **")
print()

conversions_available = [(1, 'km', 'm'),
                         (2, 'm', 'km'),
                         (3, 'kg', 'lbs'),
                         (4, 'lbs', 'kg'),
                         (5, '°F', '°C'),
                         (6, '°C', '°F')
                        ]
print('Conversions Available:')
print()

for conversion_number, from_unit, to_unit in conversions_available:
    print(f'{conversion_number}. {from_unit} -> {to_unit}')

print()
conversions = int(input('Enter The number of the conversion to use --> ')) - 1

conversion_number, from_unit, to_unit = conversions_available[conversions]
print()
from_value = float(input(f'Enter The {from_unit} value --> '))
print()

if conversion_number == 1:
    to_value = from_value * 0.62
    print(f'{from_value} {from_unit} -> {to_value:.2f} {to_unit}')

elif conversion_number == 2:
    to_value = from_value * 1.61
    print(f'{from_value} {from_unit} -> {to_value:.2f} {to_unit}')

elif conversion_number == 3:
    to_value = from_value * 0.45
    print(f'{from_value} {from_unit} -> {to_value:.2f} {to_unit}')

elif conversion_number == 4:
    to_value = from_value * 2.22
    print(f'{from_value} {from_unit} -> {to_value:.2f} {to_unit}')

elif conversion_number == 5:
    to_value = (from_value) / 1.8
    print(f'{from_value} {from_unit} -> {to_value:.2f} {to_unit}')

elif conversion_number == 6:
    to_value = from_value * 1.8 + 32
    print(f'{from_value} {from_unit} -> {to_value:.2f} {to_unit}')
