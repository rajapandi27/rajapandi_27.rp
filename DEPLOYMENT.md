# Free Hosting Deployment Guide

This guide provides step-by-step instructions for deploying your portfolio website on free hosting platforms.

## Option 1: PythonAnywhere (Recommended for Beginners)

**Pros:** Easy setup, free tier includes everything, Django-friendly  
**Free Tier:** Always free with some limitations  
**URL:** yourusername.pythonanywhere.com

### Steps:

1. **Create Account**
   - Go to https://www.pythonanywhere.com
   - Click "Start running Python online in less than a minute!"
   - Create free account

2. **Upload Code**
   - Option A: Upload ZIP file using Files tab
   - Option B: Clone from GitHub:
     ```bash
     git clone https://github.com/yourusername/portfolio.git
     ```

3. **Open Bash Console**
   - Click "Consoles" → "Bash"
   - Navigate to project: `cd portfolio`

4. **Create Virtual Environment**
   ```bash
   mkvirtualenv --python=/usr/bin/python3.10 myportfolio
   pip install -r requirements.txt
   ```

5. **Setup Database**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. **Configure Web App**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Manual configuration"
   - Select Python 3.10

7. **Set Up WSGI File**
   - Click on WSGI configuration file
   - Replace content with:
   ```python
   import os
   import sys
   
   path = '/home/yourusername/portfolio'
   if path not in sys.path:
       sys.path.append(path)
   
   os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_project.settings'
   
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

8. **Configure Settings**
   - Update `settings.py`:
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']
   ```

9. **Setup Static Files**
   - In Web tab, add static files mapping:
     - URL: `/static/`
     - Directory: `/home/yourusername/portfolio/staticfiles`
   - Run: `python manage.py collectstatic`

10. **Setup Media Files**
    - Add media files mapping:
      - URL: `/media/`
      - Directory: `/home/yourusername/portfolio/media`

11. **Reload Web App**
    - Click green "Reload" button
    - Visit your site!

---

## Option 2: Render.com

**Pros:** Git-based deployment, automatic HTTPS  
**Free Tier:** 750 hours/month (enough for always-on)  
**URL:** your-app.onrender.com

### Steps:

1. **Prepare Code for Render**
   - Install gunicorn: `pip install gunicorn`
   - Update requirements.txt
   - Create `build.sh`:
   ```bash
   #!/usr/bin/env bash
   pip install -r requirements.txt
   python manage.py collectstatic --no-input
   python manage.py migrate
   ```
   - Make it executable: `chmod +x build.sh`

2. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/portfolio.git
   git push -u origin main
   ```

3. **Create Render Account**
   - Go to https://render.com
   - Sign up with GitHub

4. **Create Web Service**
   - Click "New" → "Web Service"
   - Connect your repository
   - Configure:
     - Name: rajapandian-portfolio
     - Environment: Python 3
     - Build Command: `./build.sh`
     - Start Command: `gunicorn portfolio_project.wsgi:application`

5. **Add Environment Variables**
   - SECRET_KEY: (generate new one)
   - PYTHON_VERSION: 3.11.0
   - DEBUG: False

6. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (5-10 minutes)

7. **Create Superuser**
   - Go to Shell tab
   - Run: `python manage.py createsuperuser`

---

## Option 3: Railway.app

**Pros:** Very simple, automatic deployments  
**Free Tier:** $5 credit/month (usually enough)  
**URL:** your-app.railway.app

### Steps:

1. **Prepare Code**
   - Add `runtime.txt`:
   ```
   python-3.11.0
   ```
   - Add `Procfile`:
   ```
   web: gunicorn portfolio_project.wsgi --log-file -
   ```

2. **Push to GitHub** (if not already done)

3. **Create Railway Account**
   - Go to https://railway.app
   - Sign in with GitHub

4. **Create New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

5. **Add Environment Variables**
   - Click on your service
   - Go to "Variables" tab
   - Add:
     - SECRET_KEY
     - DEBUG=False
     - ALLOWED_HOSTS=your-app.railway.app

6. **Generate Domain**
   - Go to Settings
   - Click "Generate Domain"

7. **Deploy**
   - Railway auto-deploys
   - Click "View Logs" to monitor

---

## Option 4: Vercel (Static Frontend + Serverless Backend)

**Pros:** Fast CDN, good for static sites  
**Note:** Django works but with limitations  
**URL:** your-app.vercel.app

### Steps:

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Create `vercel.json`**
   ```json
   {
     "version": 2,
     "builds": [
       {
         "src": "portfolio_project/wsgi.py",
         "use": "@vercel/python",
         "config": { "maxLambdaSize": "15mb" }
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "portfolio_project/wsgi.py"
       }
     ]
   }
   ```

3. **Deploy**
   ```bash
   vercel
   ```
   - Follow prompts
   - Configure settings

**Note:** For Django with database, PythonAnywhere or Render recommended.

---

## Comparison Table

| Platform | Ease of Use | Always Free? | Custom Domain | Database | Best For |
|----------|-------------|--------------|---------------|----------|----------|
| PythonAnywhere | ⭐⭐⭐⭐⭐ | ✅ Yes | Free subdomain | ✅ SQLite | Beginners |
| Render | ⭐⭐⭐⭐ | ✅ Yes (750hr) | Free subdomain | ✅ PostgreSQL | Production |
| Railway | ⭐⭐⭐⭐⭐ | ⚠️ $5 credit | Free subdomain | ✅ PostgreSQL | Quick deploy |
| Vercel | ⭐⭐⭐ | ✅ Yes | Free subdomain | ⚠️ Serverless only | Static sites |

---

## Post-Deployment Checklist

After deploying to any platform:

- [ ] Test homepage loads correctly
- [ ] Check admin panel works (yourdomain.com/admin)
- [ ] Upload test project through admin
- [ ] Verify images display correctly
- [ ] Test contact form submission
- [ ] Check all navigation links
- [ ] Test on mobile devices
- [ ] Verify social media links work
- [ ] Set up custom domain (optional)
- [ ] Enable HTTPS (usually automatic)

---

## Adding Custom Domain (Optional)

Most platforms allow free custom domains:

1. **Buy domain** (Namecheap, GoDaddy, Google Domains)
2. **Add to hosting platform** (varies by platform)
3. **Update DNS settings:**
   - Add CNAME record pointing to platform URL
   - Wait for propagation (up to 48 hours)

---

## Troubleshooting Common Issues

### Static files not loading
```bash
python manage.py collectstatic --clear
```

### Database not accessible
- Check environment variables
- Run migrations on server
- Ensure database file has write permissions

### 500 Internal Server Error
- Check error logs on hosting platform
- Verify SECRET_KEY is set
- Ensure DEBUG=False for production
- Check ALLOWED_HOSTS includes your domain

### Admin panel CSS missing
- Run `collectstatic`
- Check static files mapping in config
- Verify STATIC_URL and STATIC_ROOT settings

---

## Maintenance Tips

1. **Regular Backups**
   - Download database regularly
   - Backup media files
   - Keep code in Git

2. **Monitoring**
   - Check error logs weekly
   - Monitor contact form submissions
   - Test functionality after updates

3. **Updates**
   - Keep Django updated
   - Update dependencies regularly
   - Test locally before deploying

---

## Need Help?

- **PythonAnywhere:** https://help.pythonanywhere.com
- **Render:** https://render.com/docs
- **Railway:** https://docs.railway.app
- **Django:** https://docs.djangoproject.com

Good luck with your deployment! 🚀
