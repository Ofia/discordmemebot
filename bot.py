import discord
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv() 

def get_meme():
  response = requests.get('https://meme-api.com/gimme')
  json_data = json.loads(response.text)
  return json_data['url']


class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))

    async def on_message(self, message):
        if message.author == self.user:
         return

        if message.content.startswith('$meme'):
         await message.channel.send(get_meme())

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)

# use this:
# client.run('Add your token here') # Replace with your own token.

#or:
# client.run(os.getenv(f'DISCORD_TOKEN'))

#or:
token = os.getenv('DISCORD_TOKEN')
print(f"Token found: {token}")
client.run(token)