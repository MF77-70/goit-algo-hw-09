import time

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount, coins=COINS):
    """
    Жадібний алгоритм: спочатку беремо найбільші номінали.
    Повертає словник {номінал: кількість}.
    """
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")

    result = {}
    remaining = amount

    for coin in coins:
        if remaining == 0:
            break

        count = remaining // coin
        if count > 0:
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount, coins=COINS):
    """
    Динамічне програмування: мінімальна кількість монет.
    Повертає словник {номінал: кількість}.
    """
    if amount < 0:
        raise ValueError("Сума не може бути від'ємною")
    if amount == 0:
        return {}

    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0

    prev_coin = [-1] * (amount + 1)

    for current_sum in range(1, amount + 1):
        for coin in coins:
            if coin <= current_sum:
                candidate = dp[current_sum - coin] + 1
                if candidate < dp[current_sum]:
                    dp[current_sum] = candidate
                    prev_coin[current_sum] = coin

    if dp[amount] == inf:
        return {}

    result = {}
    remaining = amount

    while remaining > 0:
        coin = prev_coin[remaining]
        if coin == -1:
            return {}

        result[coin] = result.get(coin, 0) + 1
        remaining -= coin

    return result


def measure_time(func, amount, repeats=5):
    """
    Вимірює середній час виконання функції.
    repeats — кількість повторів (щоб результат був стабільнішим).
    """
    total = 0.0
    for _ in range(repeats):
        start = time.perf_counter()
        func(amount)
        total += time.perf_counter() - start
    return total / repeats


def benchmark(amounts, repeats=5):
    print(f"Повторів на кожну суму: {repeats}")
    print("-" * 60)

    for amount in amounts:
        t_greedy = measure_time(find_coins_greedy, amount, repeats)
        t_dp = measure_time(find_min_coins, amount, repeats)

        print(f"Сума: {amount}")
        print(f"  greedy: {t_greedy:.6f} s")
        print(f"  dp:     {t_dp:.6f} s")
        print("-" * 60)


# Демонстрація на прикладі з умови
print("Greedy 113:", find_coins_greedy(113))
print("DP     113:", find_min_coins(113))
print()

# Бенчмарк на більших сумах (можеш змінити список)
benchmark([113, 1_000, 10_000, 50_000], repeats=5)
