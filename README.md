# 🤖 JobSearch Telegram Bot - GitHub Edition

A powerful multilingual Telegram bot that helps users find job opportunities worldwide with real-time notifications, admin commands, and easy GitHub deployment.

## ✨ Features

- 🌍 **Multi-language support** - English, Hindi, Spanish, French, German, and more
- 🇮🇳 **India support** - Full support with ₹ currency and Hindi language
- 💼 **Smart job search** - Integration with Adzuna API or mock data
- 🔔 **Real-time notifications** - Job alerts for users
- 👑 **Admin commands** - Broadcast, statistics, user management
- 💾 **SQLite database** - No external database required
- ☁️ **Multiple deployment options** - Heroku, Railway, Render, Docker

## 🚀 Quick Deploy to Free Hosting

### Deploy to Heroku (Free Tier)
[![Deploy](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy)

### Deploy to Railway (Free Tier)
[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app/new/template)

### Deploy to Render (Free Tier)
[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

## 📋 Setup Instructions

### 1. Get Bot Token
1. Message [@BotFather](https://t.me/BotFather) on Telegram
2. Send `/newbot` and follow instructions
3. Copy your bot token

### 2. Get Your User ID (for admin commands)
1. Message [@userinfobot](https://t.me/userinfobot) on Telegram
2. Copy your user ID number

### 3. Fork and Deploy

#### Option A: Deploy to Heroku
1. **Fork this repository** to your GitHub account
2. **Create Heroku account** (free tier available)
3. **Create new Heroku app** from GitHub
4. **Set environment variables** in Heroku dashboard:
   - `BOT_TOKEN` - Your Telegram bot token
   - `ADMIN_USER_ID` - Your Telegram user ID
   - `WEBHOOK_URL` - `https://your-app-name.herokuapp.com`
5. **Deploy** and your bot will be live!

#### Option B: Deploy to Railway
1. **Sign up at [Railway.app](https://railway.app)**
2. **Connect your GitHub account**
3. **Deploy from GitHub** - select this repository
4. **Add environment variables**:
   - `BOT_TOKEN` - Your Telegram bot token
   - `ADMIN_USER_ID` - Your Telegram user ID
5. **Deploy** and get your webhook URL

#### Option C: Deploy to Render
1. **Create account at [Render.com](https://render.com)**
2. **Create new Web Service** from GitHub
3. **Connect this repository**
4. **Set environment variables** in Render dashboard
5. **Deploy** your bot

### 4. Set Webhook
After deployment, set your webhook:
```bash
curl -X POST "https://api.telegram.org/bot<YOUR_BOT_TOKEN>/setWebhook?url=<YOUR_APP_URL>"
```

## 🔧 Local Development

### Prerequisites
- Python 3.9+
- Git

### Setup
```bash
# Clone repository
git clone https://github.com/yourusername/jobsearch-telegram-bot.git
cd jobsearch-telegram-bot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your bot token and user ID

# Run bot locally
python main.py
```

## 🐳 Docker Deployment

### Build and Run
```bash
# Build image
docker build -t jobsearch-bot .

# Run container
docker run -d \
  -e BOT_TOKEN=your_token \
  -e ADMIN_USER_ID=your_user_id \
  -p 8080:8080 \
  --name jobsearch-bot \
  jobsearch-bot
```

### Using Docker Compose
```bash
# Create .env file with your credentials
# Then run:
docker-compose up -d
```

## 🌐 Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `BOT_TOKEN` | Yes | Telegram bot token from @BotFather |
| `ADMIN_USER_ID` | Yes | Your Telegram user ID (for admin commands) |
| `WEBHOOK_URL` | No | Webhook URL (for production deployment) |
| `ADZUNA_APP_ID` | No | Adzuna API app ID (optional) |
| `ADZUNA_APP_KEY` | No | Adzuna API key (optional) |
| `DATABASE_URL` | No | SQLite database path (default: bot_data.db) |

## 🤖 Bot Commands

### User Commands
- `/start` - Initialize bot and select language/country
- `/help` - Show help and available commands
- `/search` - Start new job search
- `/notifications` - Manage job alerts

### Admin Commands (Only for ADMIN_USER_ID)
- `/broadcast <message>` - Send message to all users
- `/stats` - Show bot statistics
- `/listusers` - Show total user count

## 🌍 Supported Features

### Languages
- 🇺🇸 English
- 🇮🇳 हिन्दी (Hindi) - **Perfect for Indian users**
- 🇪🇸 Español
- 🇫🇷 Français
- 🇩🇪 Deutsch
- 🇧🇷 Português
- 🇷🇺 Русский
- 🇨🇳 中文
- 🇯🇵 日本語

### Countries
- 🇺🇸 United States
- **🇮🇳 India** - **Full support with ₹ currency**
- 🇬🇧 United Kingdom
- 🇨🇦 Canada
- 🇩🇪 Germany
- 🇫🇷 France
- 🇦🇺 Australia
- And 8 more countries...

## 💾 Database

Uses **SQLite** database (file-based) which is perfect for:
- ✅ Free hosting platforms
- ✅ No external database required
- ✅ Zero configuration
- ✅ Persistent user data

## 📊 Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Telegram      │    │   Your Bot       │    │   Job APIs      │
│   Users         │◄──►│   (Python)       │◄──►│   (Adzuna)      │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                              │
                       ┌──────────────────┐
                       │   SQLite DB      │
                       │   (User Data)    │
                       └──────────────────┘
```

## 🔒 Security Features

- ✅ Admin authentication by user ID
- ✅ Environment variable protection
- ✅ Input sanitization
- ✅ Error handling and logging
- ✅ Secure webhook handling

## 📈 Scalability

- **Free tier friendly** - Optimized for free hosting limits
- **SQLite database** - No external dependencies
- **Efficient polling** - Minimal resource usage
- **Error recovery** - Automatic restart capabilities

## 🐛 Troubleshooting

### Bot Not Responding
1. Check if `BOT_TOKEN` is correctly set
2. Verify webhook URL is accessible
3. Check application logs

### Admin Commands Not Working
1. Confirm `ADMIN_USER_ID` matches your Telegram user ID
2. Get your ID from [@userinfobot](https://t.me/userinfobot)
3. Redeploy with correct user ID

### Database Issues
1. Check if SQLite file is writable
2. Verify disk space availability
3. Check file permissions

## 📞 Support

- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/repo/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/repo/discussions)
- 📧 **Email**: your-email@example.com

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) - Telegram Bot API wrapper
- [Adzuna](https://developer.adzuna.com/) - Job search API
- Free hosting providers for making deployment accessible

---

**Made with ❤️ for the global job search community**

### Quick Start Commands

```bash
# 1. Fork this repo
# 2. Deploy to your chosen platform
# 3. Set environment variables
# 4. Test your bot!

# Local testing:
python main.py

# Docker:
docker-compose up

# Deploy:
git push heroku main
```

**Your bot will be live and helping users find jobs worldwide! 🚀🌍**