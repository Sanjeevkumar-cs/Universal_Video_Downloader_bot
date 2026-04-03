import telebot
from dotenv import load_dotenv
import yt_dlp
import os

# 1. Load the environment variables from the .env file
load_dotenv() 

# 2. Get the token from the environment variables
BOT_TOKEN = os.getenv("BOT_TOKEN")

# 3. Initialize the bot using the token
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "👋 Welcome to the Video Downloader Bot!\n\n"
        "Just paste a link, and I will send you the video.\n"
        "Type /help to see detailed instructions and limitations."
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = (
        "🛠️ *How to use this bot:*\n\n"
        "1. Copy a video link from an app (YouTube, TikTok, X/Twitter, Instagram, etc.).\n"
        "2. Paste the link into this chat and press send.\n"
        "3. Wait a few moments while I download and process the video.\n\n"
        "⚠️ *Important Limitations:*\n"
        "• *File Size:* Telegram strictly limits bot uploads to *50MB*. If a video is too long or extremely high quality, I might not be able to send it.\n"
        "• *Private Accounts:* I cannot download videos from private profiles, private groups, or age-restricted content.\n"
        "• *Playlists:* I am currently set up to only download single videos, not entire playlists.\n\n"
        "If you get an error, the video is likely too large or restricted!"
    )
    # Notice we added parse_mode='Markdown' here to make the text bold/italic!
    bot.reply_to(message, help_text, parse_mode='Markdown')
    
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    url = message.text.strip()
    
    # Basic check to see if the message is a link
    if not url.startswith('http'):
        bot.reply_to(message, "Please send a valid URL starting with http or https.")
        return

    # Notify the user that we are searching
    processing_msg = bot.reply_to(message, "🔍 Extracting the direct video link... please wait.")

    # Configure yt-dlp options
    ydl_opts = {
        'format': 'best', # Get the best single file that has both video AND audio
        'noplaylist': True, 
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # MAGIC CHANGE: download=False. We only want the data, not the file!
            info = ydl.extract_info(url, download=False)
            
            # Extract the title and the secret direct URL from the info
            title = info.get('title', 'Unknown Video')
            direct_url = info.get('url')

        # Create a nice message with the title and the link
        success_text = f"✅ *{title}*\n\n🔗 *Direct Link:* \n[Click here to View/Download]({direct_url})\n\n_Note: This link comes directly from the source server and will expire in a few hours._"

        # Send it to the user
        bot.edit_message_text(success_text, chat_id=message.chat.id, message_id=processing_msg.message_id, parse_mode='Markdown', disable_web_page_preview=True)

    except Exception as e:
        bot.edit_message_text(f"❌ Could not extract the link. It might be private or restricted.", chat_id=message.chat.id, message_id=processing_msg.message_id)