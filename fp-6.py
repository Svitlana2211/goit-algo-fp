from typing import Dict, List, Tuple

# Жадібний алгоритм: вибирає страви з найбільшим співвідношенням калорій до вартості
def greedy_algorithm(items: Dict[str, Dict[str, int]], budget: int) -> Tuple[List[str], int]:
    sorted_items = sorted(items.items(), key=lambda x: x[1]["calories"] / x[1]["cost"], reverse=True)

    total_cost = 0
    total_calories = 0
    selected_items = []

    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            selected_items.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return selected_items, total_calories


# Динамічне програмування: знаходить оптимальний набір страв
def dynamic_programming(items: Dict[str, Dict[str, int]], budget: int) -> Tuple[List[str], int]:
    item_names = list(items.keys())
    n = len(item_names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = item_names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for b in range(budget + 1):
            dp[i][b] = dp[i-1][b]
            if cost <= b:
                dp[i][b] = max(dp[i][b], dp[i-1][b - cost] + calories)

    b = budget
    selected_items = []
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i-1][b]:
            name = item_names[i - 1]
            selected_items.append(name)
            b -= items[name]["cost"]

    selected_items.reverse()
    return selected_items, dp[n][budget]


# Дані про страви: вартість і калорійність
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

budget = 100 # доступний бюджет

# Виклик жадібного алгоритму
greedy_result = greedy_algorithm(items, budget)
print("Жадібний алгоритм:")
print(f"Страви: {greedy_result[0]}")
print("Вартість:", sum(items[i]['cost'] for i in greedy_result[0]))
print("Сумарна калорійність:", greedy_result[1])

# Виклик динамічного програмування
dp_result = dynamic_programming(items, budget)
print("\nДинамічне програмування:")
print(f"Страви: {dp_result[0]}")
print("Вартість:", sum(items[i]['cost'] for i in dp_result[0]))
print("Сумарна калорійність:", dp_result[1])


# Жадібний алгоритм — швидкий, але може не дати оптимального результату, не гарантує повне використання бюджету.

# Динамічне програмування — повільніше, але знаходить найкраще рішення, максимізує калорійність і повністю використовує бюджет.