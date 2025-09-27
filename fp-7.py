import random
import matplotlib.pyplot as plt

# Фіксація зерна для стабільних результатів при кожному запуску
random.seed(42)

# Кількість симуляцій
n_simulations = 1_000_000

# Ініціалізація словника для підрахунку сум
sums_count = {i: 0 for i in range(2, 13)}

# Симуляція кидків кубиків
for _ in range(n_simulations):
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    sums_count[total] += 1

# Обчислення ймовірностей (у відсотках)
monte_carlo_prob = {
    s: round((count / n_simulations) * 100, 2)
    for s, count in sums_count.items()
}

# Вивід результатів у термінал
print("\nЙмовірності сум (Метод Монте-Карло):\n")
for s in sorted(monte_carlo_prob):
    print(f"{s}: {monte_carlo_prob[s]}%")

# Аналітичні ймовірності
analytical_prob = {
    2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89,
    7: 16.67, 8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
}

# Побудова графіка
sums = list(range(2, 13))
monte_probs = [monte_carlo_prob[s] for s in sums]
analytical_probs = [analytical_prob[s] for s in sums]

plt.figure(figsize=(10, 6))
plt.bar(sums, monte_probs, width=0.4, label='Монте-Карло', align='center')
plt.bar([s + 0.4 for s in sums], analytical_probs, width=0.4, label='Аналітичні', align='center')
plt.xticks(sums)
plt.xlabel('Сума на кубиках')
plt.ylabel('Ймовірність (%)')
plt.title('Порівняння ймовірностей (Монте-Карло vs Аналітичні)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()
