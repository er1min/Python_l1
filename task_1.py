import random

scores = [random.randint(1, 100) for _ in range(random.randint(7, 10))] "список случ оценок=число от 1 до 100 случ колво оценок от 7 до 10"
print("баллы:", scores)

min_score = min(scores)
max_score = max(scores)
print(f"Удаляем минимум ({min_score}) и максимум ({max_score}).")


print("Оставшиеся баллы:", scores)
average = sum(scores) / len(scores) if scores else 0 "СР АРИФМ = ВСЕ ОЦЕНКИ И ИХ КОЛВО ЕСЛИ ПУСТОЙ СПИСОК ТО 0"
print("Средний рейтинг:", average)
