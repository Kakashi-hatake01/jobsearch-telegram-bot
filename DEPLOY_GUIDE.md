# 🚀 GitHub Deployment Guide

## Step-by-Step Instructions to Push Your Bot to GitHub

### 1. Create GitHub Account
- Go to [GitHub.com](https://github.com) and create account (free)

### 2. Create New Repository
1. Click **"New repository"** (green button)
2. Name: `jobsearch-telegram-bot`
3. Description: `Multilingual job search Telegram bot with admin commands`
4. Make it **Public** (for free hosting)
5. Check **"Add README file"**
6. Click **"Create repository"**

### 3. Prepare Your Local Project
```bash
# Navigate to your project folder
cd /path/to/your/jobsearch-bot

# Initialize git repository
git init

# Add all files
git add .

# Make first commit
git commit -m "Initial commit: JobSearch Telegram Bot with GitHub deployment"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/jobsearch-telegram-bot.git

# Push to GitHub
git push -u origin main
```

### 4. Set Up Environment Variables on Hosting Platform

#### For Heroku:
1. Create account at [Heroku.com](https://heroku.com)
2. Create new app: `your-bot-name`
3. Connect to GitHub repository
4. Go to **Settings** > **Config Vars**
5. Add variables:
   - `BOT_TOKEN` = your_telegram_bot_token
   - `ADMIN_USER_ID` = your_telegram_user_id
   - `WEBHOOK_URL` = https://your-app-name.herokuapp.com

#### For Railway:
1. Sign up at [Railway.app](https://railway.app)
2. Connect GitHub account
3. Deploy from repository
4. Add environment variables in Railway dashboard

### 5. Automatic Deployment
- Every time you push to GitHub, your bot will automatically redeploy!
- Check deployment status in your hosting platform dashboard

### 6. Test Your Bot
1. Find your bot on Telegram
2. Send `/start`
3. Test job search functionality
4. Try admin commands (if you're admin)

## Commands for Updates

```bash
# Make changes to your code
# Then commit and push:

git add .
git commit -m "Added new features"
git push origin main

# Your bot will automatically update!
```

## Free Hosting Options

1. **Heroku** - 550 hours/month free
2. **Railway** - $5 free credit monthly
3. **Render** - 750 hours/month free

Your bot is now live on GitHub and deployed to free hosting! 🎉