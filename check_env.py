import os
from dotenv import load_dotenv

load_dotenv()

print('Environment variables check:')
for k, v in os.environ.items():
    if k.startswith(('OPENAI', 'TWITTER', 'LINKEDIN', 'INSTAGRAM')):
        print(f'{k}: {v[:10]}...' if len(v) > 10 else f'{k}: {v}')
