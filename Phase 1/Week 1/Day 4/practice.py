'''
Problem 1: Streaming Packet Formatter (Escape Sequences)
Your Task:
Write a single print() statement using escape sequences (\n) without using triple quotes (""") to produce exactly this output:
event: message
data: "Hello from Tensor"
'''
print("event:message\ndata: \"Hello From Tensor\"\n")

'''
Problem 2: Windows Local Model Path (Escape Sequences)
Given path:
C:\tensor\new_models\test_v1\deepseek.gguf
Your Tasks:
1. Store the exact path in a variable named model_path.
2. Ensure \n and \t are not interpreted as escape sequences.
3. Print model_path so the output matches the original path exactly.
'''

model_path = r"C:\tensor\new_models\test_v1\deepseek.gguf"
# model_path = "C:\\tensor\\new_models\\test_v1\\deepseek.gguf"
print(model_path)

'''
Problem 3: Buggy Backend Config Fix (Comments)
Given code:
provider = "nvidia"
provider = "groq"  Main backup provider
print(provider)
Your Tasks:
1. Use a single-line comment (#) to temporarily disable the old nvidia provider without deleting it.
2. Add a comment to explain that groq is the main backup provider.
3. Fix the syntax error using comments.
4. Ensure the output is groq.
'''

# provider = "nvidia"
provider = "groq" # Main backup provider
print(provider)
