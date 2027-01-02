'''
Problem 1: Terminal BYOK Setup Wizard (input() + bool())
Your Tasks:
1. Use input() to ask for the username and store it in username.
2. Ask for the Groq API key and store it in api_key. Allow the user to skip by pressing Enter.
3. Use bool() to check whether the API key was entered and store the result in has_key.
4. Print the welcome message in this format:
Welcome <username>! BYOK Active: <True/False>
'''

user_username = input("Enter your username:")
api_key = input("Enter your groq api key:")
has_api_key = bool(api_key)

print("Welcome", user_username + "!", "BYOK Active:", has_api_key)

'''
Problem 2: Token & Rate Limit Simulator (input() + Typecasting + Arithmetic)
Your Tasks:
1. Use input() to get the user's total available token balance and store it as an int.
2. Use input() to get the number of words in the current prompt and store it as an int.
3. Assume 1 word costs 1.5 tokens.
4. Calculate:
   - used_tokens using multiplication (*) and float().
   - remaining_tokens by subtracting used tokens from the available balance.
5. Print both used_tokens and remaining_tokens.
'''

total_token_balance = int(input("Enter your total available token balance: "))
one_word_cost = 1.5
user_words = int(input("Enter words: "))
number_of_words = (user_words * one_word_cost)
used_tokens = number_of_words
remaining_tokens = (total_token_balance - used_tokens)

print(used_tokens)
print(remaining_tokens)

'''
Problem 3: AI Temperature Validator (input() + float() + Comparison Operators)
Your Tasks:
1. Use input() to ask the user for an AI temperature (0.0 to 2.0).
2. Convert the input into a float and store it in temperature.
3. Use >=, <=, and and operators to check whether the temperature is within the valid range.
4. Store the result in a boolean variable named is_valid_temp.
5. Print is_valid_temp.
'''

ai_temp = float(input("Enter your AI temperature: "))
valid_temp = ai_temp >= 0.0 and ai_temp <= 2.0

print(bool(valid_temp))



