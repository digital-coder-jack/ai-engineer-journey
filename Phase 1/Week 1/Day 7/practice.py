'''
Problem 1: API Settings Parser
Convert raw_max_tokens = "1500" to int and raw_temperature = "0.7" to float.
1. Add 500 bonus tokens to raw_max_tokens.
2. Create and print this message using str():
Model ready with 2000 tokens at temp 0.7
'''

raw_max_tokens = int("1500")
bonus_tokens = (500 + raw_max_tokens)
raw_temperature = "0.7"

print(bonus_tokens) 
print(float(raw_temperature))
print("Model ready with", bonus_tokens,"tokens at temp", raw_temperature)

'''
Problem 2: Empty Prompt Gatekeeper
Given:
user_prompt = ""
byok_api_key = "gsk_12345abcde"
1. Use bool() to check whether user_prompt is valid (is_prompt_valid) and byok_api_key exists (has_valid_key).
2. Use the and operator to create can_send_request based on both conditions.
3. Print all three variables.
'''

user_prompt = ""
byok_api_key = "gsk_12345abcde"
is_prompt_valid = bool(user_prompt)
has_valid_api_key = bool(byok_api_key)
can_send_request = bool(is_prompt_valid and has_valid_api_key)

print(is_prompt_valid)
print(has_valid_api_key)
print(can_send_request)

'''
Problem 3: Token Billing & Decimal Precision
Given:
tokens_used = 3450
cost_per_token = 0.0025
1. Calculate total_paise using multiplication.
2. Convert total_paise directly to int() and print it.
3. Use round() followed by int() and print the result.
4. Compare both results to understand the difference between truncation and rounding.
'''

token_used = 3450
per_token_cost = 0.0025
total_cost = token_used * per_token_cost

print(total_cost)
print(int(total_cost))
print(int(round(total_cost)))