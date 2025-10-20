# Flask Resume Website

A modern, responsive resume website built with Flask, featuring smooth animations, mobile-first design, and professional styling.

## Features

- 🎨 **Modern Design**: Clean, professional layout with gradient backgrounds and smooth animations
- 📱 **Mobile-First**: Fully responsive design that works perfectly on all devices
- ⚡ **Fast Performance**: Optimized for speed with lazy loading and efficient animations
- 🎯 **SEO Optimized**: Meta tags, structured data, and semantic HTML
- ♿ **Accessible**: WCAG compliant with keyboard navigation and screen reader support
- 🌙 **Dark Mode Ready**: Prepared for dark/light theme switching

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Modern CSS with Flexbox/Grid, CSS Variables, Animations
- **Icons**: Font Awesome 6
- **Fonts**: Inter (primary), JetBrains Mono (code)
- **Deployment**: Gunicorn + WSGI

## Project Structure

```
flask-resume-website/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku/Render deployment
├── runtime.txt           # Python version
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── static/
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   ├── js/
│   │   └── main.js       # JavaScript functionality
│   └── resume/
│       └── resume.pdf    # PDF resume
└── templates/
    └── index.html        # Main template
```

## Local Development

### Prerequisites

- Python 3.8+
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd flask-resume-website
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   Navigate to `http://localhost:5000`

## Deployment Options

### Free Hosting Platforms

#### 1. **Render** (Recommended)
- **URL**: https://render.com
- **Free Tier**: 750 hours/month
- **Setup**:
  1. Connect your GitHub repository
  2. Select "Web Service"
  3. Build Command: `pip install -r requirements.txt`
  4. Start Command: `gunicorn app:app`
  5. Deploy!

#### 2. **Railway**
- **URL**: https://railway.app
- **Free Tier**: $5 credit monthly
- **Setup**:
  1. Connect GitHub repository
  2. Auto-detects Flask app
  3. Deploys automatically

#### 3. **Heroku**
- **URL**: https://heroku.com
- **Free Tier**: No longer available (paid only)
- **Setup**:
  1. Install Heroku CLI
  2. `heroku create your-app-name`
  3. `git push heroku main`

#### 4. **PythonAnywhere**
- **URL**: https://pythonanywhere.com
- **Free Tier**: Limited but functional
- **Setup**:
  1. Upload files via web interface
  2. Configure WSGI file
  3. Reload web app

#### 5. **Vercel** (with serverless functions)
- **URL**: https://vercel.com
- **Free Tier**: Generous limits
- **Setup**: Requires converting to serverless functions

### Deployment Steps (Render Example)

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy on Render**
   - Sign up at render.com
   - Connect GitHub repository
   - Create new Web Service
   - Configure:
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
   - Deploy!

## Customization

### Updating Resume Content

Edit the `resume_data` dictionary in `app.py`:

```python
resume_data = {
    'name': 'Your Name',
    'title': 'Your Title',
    'email': 'your.email@example.com',
    # ... update other fields
}
```

### Styling

Modify `static/css/style.css` to customize:
- Colors (CSS variables in `:root`)
- Typography
- Layout and spacing
- Animations

### Adding Sections

1. Add new section to HTML template
2. Add corresponding CSS styles
3. Update navigation menu
4. Add JavaScript functionality if needed

## Performance Optimization

- **Images**: Optimize and use WebP format
- **CSS**: Minify for production
- **JavaScript**: Minify and use CDN for libraries
- **Caching**: Implement browser caching headers
- **CDN**: Use Cloudflare or similar for static assets

## Browser Support

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For questions or support, please open an issue on GitHub or contact [your-email@example.com](mailto:your-email@example.com).

---

**Built with ❤️ using Flask and modern web technologies**
