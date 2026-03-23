curriculum = []
for week in range(1, 17): "цикл по неделям"
    if week % 4 == 0: "делится ли номер недели на 4 без остатка"
        curriculum.append("Контроль") "если правда добавит слово контроль"
    else:
        curriculum.append(4)

print("Учебный план на семестр:")
print(curriculum) 