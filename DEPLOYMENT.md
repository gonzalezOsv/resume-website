# 🚀 Deployment Guide - Osvaldo's Resume Website

This guide will help you deploy your Flask resume website to various hosting platforms.

---

## ✅ Pre-Deployment Checklist

Your project already includes:
- ✓ `requirements.txt` - Python dependencies
- ✓ `Procfile` - Deployment configuration
- ✓ `runtime.txt` - Python version specification
- ✓ `.gitignore` - Files to exclude from Git

---

## 🌟 Option 1: Render.com (RECOMMENDED - FREE)

**Best for:** Beginners, free hosting, automatic deployments

### Steps:

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Resume website"
   git branch -M main
   git remote add origin https://github.com/gonzalezOsv/resume-website.git
   git push -u origin main
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com) and sign up
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name:** `osvaldo-resume` (or your choice)
     - **Environment:** `Python 3`
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn app:app`
     - **Instance Type:** `Free`
   - Click "Create Web Service"

3. **Your site will be live at:**
   `https://osvaldo-resume.onrender.com` (or your chosen name)

**Pros:**
- ✅ Completely FREE
- ✅ Automatic HTTPS
- ✅ Auto-deploys on Git push
- ✅ No credit card required

**Cons:**
- ⚠️ Free tier spins down after inactivity (15-30 second cold start)

---

## 🐍 Option 2: PythonAnywhere (FREE - Easy)

**Best for:** Simple Python hosting, always-on free tier

### Steps:

1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Go to "Web" tab → "Add a new web app"
3. Choose "Flask" and Python 3.11
4. Upload your files via "Files" tab or use Git:
   ```bash
   cd ~
   git clone https://github.com/gonzalezOsv/resume-website.git
   ```
5. Configure WSGI file to point to your app
6. Click "Reload" on Web tab

**Your site:** `https://YOUR_USERNAME.pythonanywhere.com`

**Pros:**
- ✅ Always-on (no cold starts)
- ✅ Simple file upload
- ✅ SSH access

**Cons:**
- ⚠️ Custom domain requires paid plan
- ⚠️ Limited bandwidth on free tier

---

## 🔵 Option 3: Vercel (FREE)

**Best for:** Frontend-focused, serverless

### Steps:

1. Install Vercel CLI:
   ```bash
   npm install -g vercel
   ```

2. Create `vercel.json`:
   ```json
   {
     "version": 2,
     "builds": [
       {
         "src": "app.py",
         "use": "@vercel/python"
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "app.py"
       }
     ]
   }
   ```

3. Deploy:
   ```bash
   vercel
   ```

---

## 🟢 Option 4: Railway.app (FREE $5/month credit)

**Best for:** Modern deployment, database support

### Steps:

1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway auto-detects Flask and deploys

**Pros:**
- ✅ $5 monthly credit (enough for small site)
- ✅ Easy database integration
- ✅ Modern dashboard

---

## ☁️ Option 5: AWS / DigitalOcean (Paid - Advanced)

**Best for:** Full control, production applications

### AWS Elastic Beanstalk:
```bash
pip install awsebcli
eb init -p python-3.11 resume-app
eb create resume-env
eb open
```

### DigitalOcean App Platform:
- Connect GitHub repo
- Choose Python
- Deploy (starts at $5/month)

---

## 🔧 Environment Variables (For Production)

If using sensitive data, set these environment variables on your hosting platform:

```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
```

---

## 📝 Custom Domain Setup

After deployment, connect a custom domain:

### For Render:
1. Go to your service → Settings
2. Add Custom Domain
3. Update DNS records at your domain registrar:
   - Type: `CNAME`
   - Name: `www` or `@`
   - Value: Your Render URL

### Popular Domain Registrars:
- [Namecheap](https://www.namecheap.com)
- [Google Domains](https://domains.google.com)
- [Cloudflare](https://www.cloudflare.com) (also provides free CDN)

---

## 🔍 Post-Deployment Checklist

After deployment, verify:

- [ ] Website loads correctly
- [ ] All images display
- [ ] Navigation works
- [ ] Projects page loads
- [ ] Resume download works
- [ ] Mobile responsive
- [ ] HTTPS enabled (should be automatic)

---

## 🚨 Troubleshooting

### Issue: Site won't load
- Check Render/platform logs
- Verify `requirements.txt` has all dependencies
- Ensure `Procfile` is correct

### Issue: Static files not loading
- Make sure `static/` folder is committed to Git
- Check file paths are relative, not absolute

### Issue: 500 Error
- Check application logs
- Set `FLASK_ENV=production`
- Disable debug mode in production

---

## 💡 Recommended: **Render.com**

For your resume website, I recommend **Render.com** because:
1. ✅ Completely free
2. ✅ Dead simple setup
3. ✅ Auto HTTPS
4. ✅ Auto-deploys from Git
5. ✅ Professional URLs
6. ✅ No credit card needed

---

## 📞 Need Help?

- Render Docs: https://render.com/docs
- Flask Deployment: https://flask.palletsprojects.com/en/2.3.x/deploying/

---

**Your website is ready to deploy! 🎉**

Choose your platform and follow the steps above. Good luck!

