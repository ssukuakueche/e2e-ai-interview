import os
from openai import OpenAI

def getClient():
    client = OpenAI(api_key=os.getenv('DEEP_SEEK_API_KEY'),
                    base_url="https://api.deepseek.com"
                    )
    return client
