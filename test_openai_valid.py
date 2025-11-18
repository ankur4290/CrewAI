import os
os.environ['OPENAI_API_KEY'] = 'sk-test12345678901234567890123456789012'
print('Set test key')
import openai
client = openai.OpenAI()
try:
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[{'role': 'user', 'content': 'Hello'}],
        max_tokens=10
    )
    print('Success with test key')
except Exception as e:
    print('Error with test key:', e)
