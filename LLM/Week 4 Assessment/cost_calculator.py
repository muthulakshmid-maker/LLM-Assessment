def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    """
    Calculate cost using prices per 1 million tokens.
    """
    input_cost = (input_tokens / 1_000_000) * price_in
    output_cost = (output_tokens / 1_000_000) * price_out

    return input_cost + output_cost


price_in = 2.00
price_out = 8.00

input_tokens = 1500
output_tokens = 400

cost_per_chat = estimate_cost(
    input_tokens,
    output_tokens,
    price_in,
    price_out,
)


chats_per_day = 1000
days_per_month = 30

daily_cost = cost_per_chat * chats_per_day
monthly_cost = daily_cost * days_per_month

print("COST CALCULATION")
print("-" * 35)
print(f"Cost per chat: ${cost_per_chat:.6f}")
print(f"Daily cost:    ${daily_cost:.2f}")
print(f"Monthly cost:  ${monthly_cost:.2f}")
