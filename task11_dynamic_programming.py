"""
Assignment - Session 11: Dynamic Programming Case Studies
Course: Algorithm Complexity
Lecturer: Gina Purnama Insany, S.Si.T., M.Kom.

Implements:
1. Case Study 1: 0/1 Knapsack Problem (Selecting Equipment for a Computer Laboratory)
2. Case Study 2: Minimum Coin Change Problem (Making Change with Minimum Coins)
"""


# ==============================================================================
# CASE STUDY 1: 0/1 Knapsack - Selecting Equipment for a Computer Laboratory
# ==============================================================================

def knapsack_equipment(items, budget):
    """
    Solve the 0/1 Knapsack problem using bottom-up Dynamic Programming.

    Args:
        items (list of tuple): Each tuple is (name, cost_in_millions, benefit_score).
        budget (int): Maximum available budget in millions of rupiah.

    Returns:
        tuple: (max_benefit, selected_items, dp_table)
    """
    n = len(items)
    # dp[i][w] = maximum benefit using the first i items with budget capacity w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    # Build the DP table bottom-up
    for i in range(1, n + 1):
        name, cost, benefit = items[i - 1]
        for w in range(budget + 1):
            # Choice 1: Do not select item i
            dp[i][w] = dp[i - 1][w]
            # Choice 2: Select item i (only if its cost fits within capacity w)
            if cost <= w:
                dp[i][w] = max(dp[i][w], benefit + dp[i - 1][w - cost])

    # Backtrack from dp[n][budget] to determine which items were selected
    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        # If the value changed compared to row i-1, item i was included
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(items[i - 1])
            w -= items[i - 1][1]

    selected_items.reverse()
    return dp[n][budget], selected_items, dp


def print_knapsack_results(items, budget, max_benefit, selected_items, dp):
    print("=" * 72)
    print("CASE STUDY 1: 0/1 KNAPSACK - COMPUTER LABORATORY EQUIPMENT")
    print("=" * 72)

    # Print DP Table
    header = f"{'Item (i)':<22} | " + " ".join(f"w={w:>2}" for w in range(budget + 1))
    print("\nDynamic Programming Table dp[i][w]:")
    print("-" * len(header))
    print(header)
    print("-" * len(header))
    for i in range(len(items) + 1):
        label = "0 (None)" if i == 0 else f"{i} ({items[i - 1][0]})"
        row_vals = " ".join(f"{dp[i][w]:>4}" for w in range(budget + 1))
        print(f"{label:<22} | {row_vals}")
    print("-" * len(header))

    # Print Optimal Selection
    total_cost = sum(item[1] for item in selected_items)
    print(f"\nAvailable Budget      : Rp{budget} million")
    print(f"Maximum Benefit Score : {max_benefit}")
    print(f"Total Cost Used       : Rp{total_cost} million")
    print("Selected Equipment    :")
    for name, cost, benefit in selected_items:
        print(f"  - {name:<10} | Cost: Rp{cost} million | Benefit: {benefit}")
    print()


# ==============================================================================
# CASE STUDY 2: Minimum Coin Change
# ==============================================================================

def min_coins_dp(coins, target):
    """
    Solve the Minimum Coin Change problem using bottom-up Dynamic Programming.

    Args:
        coins (list of int): Available coin denominations (in thousands of rupiah).
        target (int): Target change amount (in thousands of rupiah).

    Returns:
        tuple: (min_coin_count, selected_coins, dp_array, choice_array)
    """
    # dp[x] = minimum number of coins required to make amount x
    dp = [float("inf")] * (target + 1)
    choice = [-1] * (target + 1)

    # Base case: 0 coins needed to make amount 0
    dp[0] = 0

    # Fill dp[1..target] iteratively
    for x in range(1, target + 1):
        for c in coins:
            if c <= x and dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
                choice[x] = c

    # Reconstruct the selected coin denominations
    selected_coins = []
    rem = target
    while rem > 0 and choice[rem] != -1:
        selected_coins.append(choice[rem])
        rem -= choice[rem]

    return dp[target], selected_coins, dp, choice


def print_coin_change_results(coins, target, min_count, selected_coins, dp, choice):
    print("=" * 72)
    print("CASE STUDY 2: MINIMUM COIN CHANGE")
    print("=" * 72)

    print("\nDynamic Programming Table (amounts in thousands of rupiah):")
    print("-" * 64)
    print(f"{'Amount x':<18} | " + " ".join(f"{x:>6}" for x in range(target + 1)))
    print(f"{'dp[x] (Min Coins)':<18} | " + " ".join(f"{dp[x]:>6}" for x in range(target + 1)))
    choice_str = [("-" if choice[x] == -1 else f"Rp{choice[x]}k") for x in range(target + 1)]
    print(f"{'Last Coin Chosen':<18} | " + " ".join(f"{s:>6}" for s in choice_str))
    print("-" * 64)

    formatted_coins = [f"Rp{c * 1000:,}" for c in selected_coins]
    print(f"\nTarget Change         : Rp{target * 1000:,}")
    print(f"Minimum Number Coins  : {min_count} coins")
    print(f"Selected Denominations: {', '.join(formatted_coins)}")
    print()


# ==============================================================================
# MAIN EXECUTION
# ==============================================================================

if __name__ == "__main__":
    # Case Study 1 Data
    equipment_list = [
        ("Laptop", 6, 9),
        ("Projector", 4, 6),
        ("Router", 2, 4),
        ("Printer", 3, 5),
        ("NAS", 5, 8),
    ]
    lab_budget = 10

    max_ben, chosen_equip, dp_knapsack = knapsack_equipment(equipment_list, lab_budget)
    print_knapsack_results(equipment_list, lab_budget, max_ben, chosen_equip, dp_knapsack)

    # Case Study 2 Data (in thousands of rupiah)
    denominations = [1, 3, 4]  # Rp1,000, Rp3,000, Rp4,000
    target_amount = 6          # Rp6,000

    min_coins, chosen_coins, dp_coins, coin_choice = min_coins_dp(denominations, target_amount)
    print_coin_change_results(denominations, target_amount, min_coins, chosen_coins, dp_coins, coin_choice)
