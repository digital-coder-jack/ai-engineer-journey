# Tensor has a daily free limit of 25 messages. A user sent 9 in the morning and 7 in the evening. Store these as int variables, calculate remaining_messages using + and -, store has_quota_left using >, and print both.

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

# Set is_logged_in = True, is_pro = False, and has_byok = True, combine them as can_use_deep_mode = is_logged_in and (is_pro or has_byok), and print both its value and type().

is_logged_in = True
is_pro = False
has_byok = True
can_use_deep_mode = is_logged_in and (is_pro or has_byok)

print(can_use_deep_mode)
print(type(is_logged_in), type(is_pro), type(has_byok), type(can_use_deep_mode))

# Tensor had 1,047 API requests today and saves a DB backup every 100 requests. Use // for completed_backups, % for pending_requests, and print both.

total_api_request = 1047
backup_intervel = 100
pending_requests = total_api_request % backup_intervel
completed_backups = total_api_request // backup_intervel

print(pending_requests)
print(completed_backups)



