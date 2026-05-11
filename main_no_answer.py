from kanren import run, var, membero, lall

# Допоміжна функція для визначення відношення "праворуч від"
def right_of(a, b, servers):
    return membero((b, a), list(zip(servers, servers[1:])))

# Змінні трьох серверів
s1, s2, s3 = var(), var(), var()
servers = (s1, s2, s3)

# Описуємо правила
rules = lall(
    # Структура сервера: (Назва, ОС, Рівень_захисту)
    (membero, (var(), var(), var()), servers),
    (membero, (var(), var(), var()), servers),
    (membero, (var(), var(), var()), servers),

    # 1. Ubuntu-сервер має рівень захисту "High"
    (membero, (var(), 'Ubuntu', 'High'), servers),

    # 2. Протиріччя тому що Windows також має захист High
    (membero, (var(), 'Windows', 'High'), servers),

    # 3. Протиріччя розташування
    (right_of, ('Mail', var(), var()), ('Web', var(), var()), servers),
    (right_of, ('Web', var(), var()), ('Mail', var(), var()), servers),

    # Додаткова умова
    (membero, ('DB', 'BSD', var()), servers)
)

# Питання: Яка ОС на Web-сервері?
solutions = list(run(0, servers, rules))

# Вивід у консоль
if solutions:
    print("Конфігурація інфраструктури:")
    for s in solutions[0]:
        print(f"Сервер: {s[0]}, ОС: {s[1]}, Захист: {s[2]}")
    
    for s in solutions[0]:
        if s[0] == 'Web':
            print(f"Відповідь: На Web-сервері встановлено ОС {s[1]}.")
else:
    print("Рішення не знайдено.")
