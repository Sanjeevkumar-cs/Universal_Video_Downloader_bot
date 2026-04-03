# 🎬 Telegram Video Downloader Bot

A fast, lightweight Telegram bot built with Python that extracts direct download links for videos from platforms like YouTube, TikTok, X (Twitter), and Instagram.

Instead of downloading heavy files locally and hitting Telegram's 50MB upload limit, this bot intelligently scrapes the backend source URL, allowing users to bypass size limits entirely and stream/download videos at lightning speed.

## ✨ Features

- **Bypasses 50MB Limit:** Returns the direct server URL instead of uploading the file to Telegram.
- **Lightning Fast:** Processes requests in seconds by acting as a web scraper (`download=False`).
- **Multi-Platform Support:** Powered by `yt-dlp`, supporting hundreds of video hosting sites.
- **Clean UI:** Uses Markdown formatting for clean, readable Telegram messages.

## 🛠️ Prerequisites

Before running this bot, ensure you have the following installed:

- **Python 3.8+**
- **Node.js** (Required by yt-dlp to solve YouTube's JavaScript challenges)

## 🚀 Installation & Setup

**1. Clone the repository:**

```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
```
⚠️ Disclaimer
This bot is created for educational purposes. Please respect the copyright and terms of service of the platforms you are extracting links from. Direct URLs extracted by this bot are temporary and will typically expire within a few hours.
