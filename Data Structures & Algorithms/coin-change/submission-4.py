class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amounts = [amount + 1] * (amount + 1)
        amounts[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    amounts[a] = min(amounts[a], amounts[a - c] + 1)

        return amounts[amount] if amounts[amount] !=  amount + 1 else -1