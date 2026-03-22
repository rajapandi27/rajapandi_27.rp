# Rajapandian Portfolio Website

A modern, dynamic portfolio website built with Django, featuring a powerful admin panel for managing projects, skills, and content.

## Features

- 🎨 **Pixel-perfect dark theme** matching your UI design
- 📱 **Fully responsive** design for all devices
- ⚡ **Dynamic content management** through Django admin
- 🖼️ **Automatic project pages** generated from admin data
- 📧 **Contact form** with email notifications
- 🎯 **SEO-friendly** URLs and structure
- 🔒 **Secure** Django backend
- 📊 **Easy content management** - no coding required

## Technology Stack

- **Backend:** Django 5.0.1
- **Database:** SQLite (can be upgraded to PostgreSQL)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Image Processing:** Pillow

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Extract the Project

```bash
cd rajapandian_portfolio
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Admin Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account:
- Username: (your choice)
- Email: (your email)
- Password: (secure password)

### Step 6: Create Initial Profile Data

```bash
python manage.py shell
```

Then in the Python shell:

```python
from portfolio_app.models import Profile

profile = Profile.objects.create(
    name="Rajapandian P",
    title="UI/UX DESIGNER",
    description="specializing in creating meaningful and impactful experiences for digital products.",
    email="rajapandianp27@gmail.com",
    is_available=True,
    about_text="Lorem ipsum dolor sit amet, consectetur adipiscing elit. Your about text here...",
    behance_url="https://behance.net/yourusername",
    linkedin_url="https://linkedin.com/in/yourusername",
    dribbble_url="https://dribbble.com/yourusername"
)

exit()
```

### Step 7: Run Development Server

```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

Admin Panel: **http://127.0.0.1:8000/admin/**

## Admin Panel Guide

### Accessing Admin Panel

1. Go to `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials
3. You'll see the Portfolio Management dashboard

### Managing Content

#### Profile Settings
- **Single profile** for the entire site
- Update your name, title, description
- Upload profile image
- Set availability status
- Add social media links

#### Adding Skills
1. Go to **Skills** in admin
2. Click **Add Skill**
3. Enter skill name
4. Upload skill icon/logo (PNG/SVG recommended)
5. Set display order (lower numbers appear first)
6. Save

#### Adding Projects
1. Go to **Projects** in admin
2. Click **Add Project**
3. Fill in:
   - Title
   - Slug (auto-generated from title)
   - Thumbnail image
   - Objective/description
   - Upload up to 6 screenshots
   - Select tools used
   - Set display order
   - Publish status
4. Add Project Showcases (optional):
   - Platform name (e.g., "Behance", "Dribbble")
   - URL to project
   - Platform icon

#### Viewing Contact Messages
- Go to **Contact Messages**
- View all submissions
- Mark as read/unread
- Delete spam messages

## Project Structure

```
rajapandian_portfolio/
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── db.sqlite3                     # Database (created after migrations)
├── media/                         # User uploaded files
│   ├── profile/                   # Profile images
│   ├── projects/                  # Project images
│   ├── skills/                    # Skill icons
│   └── showcase_icons/            # Platform icons
├── portfolio_project/             # Project settings
│   ├── settings.py               # Django configuration
│   ├── urls.py                   # Main URL routing
│   ├── wsgi.py                   # WSGI config
│   └── asgi.py                   # ASGI config
└── portfolio_app/                 # Main application
    ├── models.py                 # Database models
    ├── views.py                  # View logic
    ├── admin.py                  # Admin configuration
    ├── urls.py                   # App URLs
    ├── static/                   # Static files
    │   ├── css/
    │   │   └── style.css        # Main stylesheet
    │   └── js/
    │       └── main.js          # JavaScript
    └── templates/                # HTML templates
        └── portfolio_app/
            ├── index.html       # Homepage
            └── project_detail.html  # Project page
```

## Deployment Guide

### Option 1: PythonAnywhere (FREE)

1. **Sign up** at https://www.pythonanywhere.com (Free tier available)

2. **Upload your project:**
   - Use the Files tab to upload your project
   - Or clone from GitHub

3. **Install dependencies:**
   ```bash
   pip install --user -r requirements.txt
   ```

4. **Configure Web App:**
   - Go to Web tab
   - Add new web app
   - Choose Django
   - Set source code directory
   - Set WSGI configuration file

5. **Update settings.py:**
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']
   ```

6. **Collect static files:**
   ```bash
   python manage.py collectstatic
   ```

7. **Reload** your web app

**Your site will be live at:** `https://yourusername.pythonanywhere.com`

### Option 2: Vercel (FREE)

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Create vercel.json:**
   ```json
   {
     "builds": [
       {
         "src": "portfolio_project/wsgi.py",
         "use": "@vercel/python"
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

3. **Deploy:**
   ```bash
   vercel
   ```

### Option 3: Render (FREE)

1. **Push to GitHub**

2. **Sign up** at https://render.com

3. **Create Web Service:**
   - Connect GitHub repository
   - Build Command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - Start Command: `gunicorn portfolio_project.wsgi:application`

4. **Add environment variables:**
   - `PYTHON_VERSION`: 3.11.0
   - `SECRET_KEY`: (generate new secret key)
   - `DEBUG`: False

5. **Deploy**

**Your site will be live at:** `https://your-app.onrender.com`

### Option 4: Railway (FREE)

1. **Sign up** at https://railway.app

2. **Create new project** from GitHub

3. **Railway auto-detects Django**

4. **Add environment variables:**
   - `SECRET_KEY`
   - `DEBUG=False`

5. **Deploy automatically**

## Production Checklist

Before deploying to production:

- [ ] Change `SECRET_KEY` in settings.py
- [ ] Set `DEBUG = False`
- [ ] Update `ALLOWED_HOSTS`
- [ ] Configure proper database (PostgreSQL recommended)
- [ ] Set up proper media file storage (AWS S3, Cloudinary)
- [ ] Enable HTTPS
- [ ] Set up backup system
- [ ] Configure email backend for contact form
- [ ] Run `python manage.py collectstatic`
- [ ] Test all functionality

## Customization

### Changing Colors

Edit `/portfolio_app/static/css/style.css`:

```css
:root {
    --bg-primary: #1a1a1a;        /* Main background */
    --bg-secondary: #2d2d2d;      /* Secondary background */
    --accent-blue: #4a9eff;       /* Primary accent color */
    --accent-green: #10b981;      /* Success/available color */
}
```

### Adding New Sections

1. Edit templates in `/portfolio_app/templates/portfolio_app/`
2. Add new models in `models.py` if needed
3. Register in `admin.py`
4. Update views in `views.py`
5. Add CSS styling

## Troubleshooting

### Images not showing
- Check that `MEDIA_URL` and `MEDIA_ROOT` are configured
- Ensure images are uploaded through admin panel
- Check file permissions

### Admin panel not accessible
- Make sure you created superuser: `python manage.py createsuperuser`
- Check URL is `/admin/` (with trailing slash)

### Static files not loading
- Run: `python manage.py collectstatic`
- Check `STATIC_URL` in settings.py

### Database errors
- Delete `db.sqlite3`
- Run migrations again: `python manage.py migrate`

## Support & Updates

For issues or questions:
- Check Django documentation: https://docs.djangoproject.com/
- Review project structure above
- Check error logs

## License

This project is created for Rajapandian P's personal portfolio.

---

**Created by:** Rajapandian P  
**Design Date:** 2025  
**Framework:** Django 5.0
