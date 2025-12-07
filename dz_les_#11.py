import math 
def make_report(title, **sections):
    print(f'==={title}===')
    total = 0
    for key, value in sections.items():
        print(f'{key}: {value}')
        total += value
    print(f'Total sum: {total}')

z = "отчет: продажи"
x = {"север":12000, "юг":8500, "запад":9000}

make_report(z, **x)
