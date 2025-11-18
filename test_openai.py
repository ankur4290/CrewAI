import openai

print('OpenAI version:', openai.__version__)
client = openai.OpenAI(api_key='your_openai_api_key_here')
print('Client created')
try:
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[{'role': 'user', 'content': 'Hello'}],
        max_tokens=10
    )
    print('Response:', response)
except Exception as e:
    print('Error:', e)
