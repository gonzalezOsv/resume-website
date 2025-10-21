# 📦 Git Repository Guide - What to Commit

## ✅ FILES TO COMMIT (Include in Repository)

### Core Application Files
```
✅ app.py                          # Main Flask application
✅ requirements.txt                # Python dependencies
✅ Procfile                        # Deployment configuration
✅ runtime.txt                     # Python version
✅ .gitignore                      # Git ignore rules
```

### Templates & HTML
```
✅ templates/
   ✅ index.html                   # Main page
   ✅ projects.html                # Projects page
```

### Static Assets (CSS, JavaScript, Images)
```
✅ static/
   ✅ css/
      ✅ style.css                 # Main stylesheet
      ✅ projects.css              # Projects stylesheet
   ✅ js/
      ✅ main.js                   # Main JavaScript
      ✅ projects.js               # Projects JavaScript
   ✅ profile_pic.jpg              # Your profile photo
   ✅ projects/
      ✅ repJournal_main.png       # Project screenshots
      ✅ repJournal_homePage.png
      ✅ repJournal_create.png
   ✅ resume/
      ✅ resume.pdf                # Your resume PDF
```

### Documentation
```
✅ README.md                       # Project description (create this!)
✅ DEPLOYMENT.md                   # Deployment guide
✅ GIT_COMMIT_GUIDE.md            # This file
```

---

## ❌ FILES TO EXCLUDE (Already in .gitignore)

### Python Cache & Environments
```
❌ __pycache__/                   # Python cache (auto-generated)
❌ *.pyc                          # Compiled Python files
❌ venv/                          # Virtual environment
❌ env/                           # Virtual environment
❌ .venv/                         # Virtual environment
```

### IDE & Editor Files
```
❌ .vscode/                       # VS Code settings
❌ .idea/                         # PyCharm settings
❌ *.swp                          # Vim swap files
```

### OS Files
```
❌ .DS_Store                      # Mac OS files
❌ Thumbs.db                      # Windows thumbnails
❌ desktop.ini                    # Windows folder config
```

### Environment Variables & Secrets
```
❌ .env                           # Environment variables
❌ .env.local                     # Local env vars
```

### Personal Files
```
❌ resume.txt                     # Your raw resume text (optional)
❌ notes.txt                      # Personal notes
❌ full_Osvaldo_Gonzalez_Resume.pdf  # Original resume (optional)
```

---

## 🖼️ IMAGES - YES, COMMIT THEM!

**Why include images?**
- ✅ They're essential for the website to display
- ✅ Not generated/temporary files
- ✅ Reasonable file sizes
- ✅ Part of your website's content

**Which images to include:**
- ✅ `profile_pic.jpg` - Your profile photo
- ✅ `static/profile_pic.jpg` - Same profile photo
- ✅ `static/projects/*.png` - Project screenshots
- ✅ `static/resume/resume.pdf` - Your resume

**Images to exclude (if any):**
- ❌ Raw/unedited source files (like .psd or huge .raw files)
- ❌ Temporary image backups
- ❌ Very large files (>5MB) - consider optimizing first

---

## 📝 Recommended: Create a README.md

You should add a README to describe your project:

```markdown
# Osvaldo Gonzalez - Professional Resume Website

Modern, responsive portfolio website built with Flask, featuring dynamic content, 
beautiful UI, and comprehensive project showcase.

## 🚀 Live Demo
[View Live Site](https://your-site-url.com)

## 🛠️ Technologies
- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript
- **Deployment:** Render.com / PythonAnywhere
- **Design:** Responsive, Mobile-First

## 📦 Local Setup
\`\`\`bash
# Clone the repository
git clone https://github.com/gonzalezOsv/resume-website.git

# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py
\`\`\`

Visit `http://localhost:5050`

## 🌟 Features
- Responsive design for all devices
- Interactive timeline for work experience
- Project showcase with image gallery
- Skills visualization
- Downloadable resume

## 📄 License
© 2025 Osvaldo Gonzalez. All rights reserved.
```

---

## 🔍 Quick Check Before Committing

Run this command to see what will be committed:
```bash
git status
```

Should show:
- ✅ Green files = Good to commit
- ❌ Files in .gitignore = Won't be committed (correct!)

---

## 📤 Initial Git Commands

```bash
# Initialize repository (if not done)
git init

# Add all files (respects .gitignore)
git add .

# Check what's being committed
git status

# Commit with a message
git commit -m "Initial commit: Professional resume website"

# Create main branch
git branch -M main

# Add remote repository
git remote add origin https://github.com/gonzalezOsv/resume-website.git

# Push to GitHub
git push -u origin main
```

---

## 🎯 What You'll Push to GitHub

Your repository will contain:
```
resume-website/
├── app.py
├── requirements.txt
├── Procfile
├── runtime.txt
├── .gitignore
├── README.md
├── DEPLOYMENT.md
├── templates/
│   ├── index.html
│   └── projects.html
└── static/
    ├── css/
    │   ├── style.css
    │   └── projects.css
    ├── js/
    │   ├── main.js
    │   └── projects.js
    ├── profile_pic.jpg
    ├── projects/
    │   ├── repJournal_main.png
    │   ├── repJournal_homePage.png
    │   └── repJournal_create.png
    └── resume/
        └── resume.pdf
```

**Total size:** Approximately 1-5 MB (perfect for GitHub!)

---

## ⚠️ NEVER COMMIT

- ❌ API keys or passwords
- ❌ `.env` files
- ❌ Database files
- ❌ Virtual environments
- ❌ Personal information not meant to be public

---

## 💡 Pro Tips

1. **Check file sizes:** `du -sh *` (Mac/Linux) or `dir` (Windows)
2. **Optimize large images** before committing (use tools like TinyPNG)
3. **Review changes:** `git diff` before committing
4. **Write clear commit messages:** Describe what changed and why

---

**Ready to commit? Your .gitignore is now properly configured!** 🎉

