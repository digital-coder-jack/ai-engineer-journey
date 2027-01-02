'''
Problem 1: Daily Free Message Quota Calculator
Given:
- Daily message limit = 25
- Morning messages = 9
- Evening messages = 7
Your Tasks:
1. Store all three values in suitable int variables.
2. Use + and - operators to calculate remaining_messages.
3. Use the comparison operator > to create a boolean variable has_quota_left.
4. Print remaining_messages and has_quota_left.
'''

total_limit = 25
morning_sent = 9
evening_sent = 7
remaining_limit = total_limit - (morning_sent + evening_sent)
has_limit_left = remaining_limit > 0

print("The number of total messages you have to sent", total_limit)
print("The number of messages you sent in morning", morning_sent)
print("The number of messages you sent in evening", evening_sent)
print("The number of remaining message", remaining_limit)
print(has_limit_left)

'''
Problem 2: Access Control Gatekeeper
Given:
is_logged_in = True
is_pro = False
has_byok = True
Your Tasks:
1. Create the three boolean variables.
2. Use and and or operators to create can_use_deep_mode.
3. Access is allowed only if the user is logged in and has either a Pro plan or their own API key (BYOK).
4. Print can_use_deep_mode and its data type using type().
'''

is_logged_in = True
is_pro = False
has_byok = True
can_use_deep_mode = is_logged_in and (is_pro or has_byok)

print(can_use_deep_mode)
print(type(is_logged_in), type(is_pro), type(has_byok), type(can_use_deep_mode))

'''
Problem 3: API Usage & Server Load Check
Given:
total_requests = 1047
requests_per_backup = 100
Your Tasks:
1. Use floor division (//) to calculate completed backups (completed_backups).
2. Use modulus (%) to calculate remaining requests (pending_requests).
3. Print both variables.
'''

total_api_request = 1047
backup_intervel = 100
pending_requests = total_api_request % backup_intervel
completed_backups = total_api_request // backup_intervel

print(pending_requests)
print(completed_backups)



