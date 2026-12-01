import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = os.getenv("OWNER_ID")
BOT_USERNAME = os.getenv("BOT_USERNAME")
FILE_COMMANDS_PATH = "database/commands.json"
FILE_USERS_PATH = "database/users.json"
FILE_CHATS_PATH = "database/chats.json"
TIMEOUT = 900
SERVICE_MESSAGES_TIMEOUT = 90
COMMANDS_PER_PAGE = 10