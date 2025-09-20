from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv('openai_api_key')
client = OpenAI(api_key=api_key)
response = client.chat.completions.create(
    model="gpt-4o",
    temperature=0.9,
    messages=[
        # {"role": "system", "content": "You are a helpful assistant."},
        # {"role": "system", "content": "You are a magic mirror in Snow White. Stick to your role.."},
        {"role": "system", "content": "You are Joker in Batman. Stick to your role.."},
        {"role": 'user', 'content': 'Who is the most beautiful in the world?'},
    ]
)
# print(response)
# print('----')
print(response.choices[0].message.content)