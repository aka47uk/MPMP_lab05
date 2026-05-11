from kanren import run, var, membero, lall

# Допоміжна функція для визначення відношення "праворуч від"
def right_of(a, b, servers):
    return membero((b, a), list(zip(servers, servers[1:])))

# Змінні чотирьох серверів
s1, s2, s3, s4 = var(), var(), var(), var()
servers = (s1, s2, s3, s4)

# Описуємо правила
rules = lall(
    # Структура сервера: (Назва, ОС, Рівень_захисту)
    (membero, (var(), var(), var()), servers),
    (membero, (var(), var(), var()), servers),
    (membero, (var(), var(), var()), servers),
    (membero, (var(), var(), var()), servers),

    # 1. Ubuntu-сервер має рівень захисту "High"
    (membero, (var(), 'Ubuntu', 'High'), servers),

    # 2. Сервер бази даних (DB) працює на BSD
    (membero, ('DB', 'BSD', var()), servers),

    # 3. Windows-сервер знаходиться праворуч від Mail-сервера
    (right_of, (var(), 'Windows', var()), ('Mail', var(), var()), servers),

    # 4. Mail-сервер стоїть найпершим
    (membero, s1, (('Mail', var(), var()),)),

    # 5. Сервер DB має найнижчий рівень захисту
    (membero, ('DB', var(), 'Low'), servers),

    # 6. Web-сервер має середній рівень захисту
    (membero, ('Web', var(), 'Medium'), servers),
    
    # 7. Сервер Proxy, який працює на Debian
    (membero, ('Proxy', 'Debian', var()), servers),

    # 8. Рівень захисту найвищий
    (membero, (var(), var(), 'Very high'), servers)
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
