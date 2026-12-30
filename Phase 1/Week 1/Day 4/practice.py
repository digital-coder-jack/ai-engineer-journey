'''
Question: 1
Write a single print() statement (without using triple quotes """) that produces this exact output:
> event: message
> data: "Hello from Tensor"
> A blank line
'''
print("event:message\ndata: \"Hello From Tensor\"\n")

'''
Question: 2
Store the Windows file path C:\tensor\new_models\test_v1\deepseek.gguf in a variable named model_path and print it so that the exact path is displayed on the screen without breaking due to escape sequences like \n or \t (no accidental new lines or tab spaces).
'''

model_path = r"C:\tensor\new_models\test_v1\deepseek.gguf"
# model_path = "C:\\tensor\\new_models\\test_v1\\deepseek.gguf"
print(model_path)

'''
Question: 3
Fix the two bugs in the backend config below using comments:
> Temporarily disable the old provider (nvidia) without deleting it so that groq is used instead.
> Fix the syntax error caused by the explanation text (Main backup provider) on the second line.
'''

# provider = "nvidia"
provider = "groq" # Main backup provider
print(provider)
