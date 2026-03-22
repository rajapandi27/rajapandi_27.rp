# Project Structure

```
rajapandian_portfolio/                 # Root directory
│
├── 📄 manage.py                        # Django management script (RUN THIS!)
├── 📄 requirements.txt                 # Python dependencies
├── 📄 README.md                        # Full documentation
├── 📄 QUICKSTART.md                    # 5-minute setup guide
├── 📄 DEPLOYMENT.md                    # Hosting instructions
├── 📄 USAGE_GUIDE.md                   # Detailed usage guide
├── 📄 .gitignore                       # Git ignore file
│
├── 📁 portfolio_project/              # Django project settings
│   ├── 📄 __init__.py
│   ├── 📄 settings.py                 # ⚙️ Main configuration
│   ├── 📄 urls.py                     # 🔗 URL routing
│   ├── 📄 wsgi.py                     # 🌐 Web server interface
│   └── 📄 asgi.py                     # 🌐 Async server interface
│
├── 📁 portfolio_app/                  # Main application
│   ├── 📄 __init__.py
│   ├── 📄 models.py                   # 🗄️ Database models (Profile, Project, Skill)
│   ├── 📄 views.py                    # 👁️ View logic (what users see)
│   ├── 📄 admin.py                    # 👨‍💼 Admin panel configuration
│   ├── 📄 urls.py                     # 🔗 App URL routing
│   ├── 📄 apps.py                     # ⚙️ App configuration
│   │
│   ├── 📁 static/                     # Static files (CSS, JS, Images)
│   │   ├── 📁 css/
│   │   │   └── 📄 style.css          # 🎨 Main stylesheet
│   │   ├── 📁 js/
│   │   │   └── 📄 main.js            # ⚡ JavaScript functionality
│   │   └── 📁 images/
│   │       └── (your static images)
│   │
│   ├── 📁 templates/                  # HTML templates
│   │   └── 📁 portfolio_app/
│   │       ├── 📄 index.html         # 🏠 Homepage template
│   │       └── 📄 project_detail.html # 📱 Project page template
│   │
│   └── 📁 migrations/                 # Database migrations
│       └── 📄 __init__.py
│
├── 📁 media/                          # User uploaded files (created on first upload)
│   ├── 📁 profile/                    # Profile images
│   ├── 📁 projects/                   # Project files
│   │   ├── 📁 thumbnails/            # Project thumbnails
│   │   └── 📁 screenshots/           # Project screenshots
│   ├── 📁 skills/                     # Skill icons
│   └── 📁 showcase_icons/            # Platform icons
│
├── 📁 staticfiles/                    # Collected static files (created by collectstatic)
│
└── 📄 db.sqlite3                      # Database (created after migrations)
```

---

## Key Files Explained

### Files You'll Run
- **manage.py** - Your main command center
  - Run server: `python manage.py runserver`
  - Create admin: `python manage.py createsuperuser`
  - Database setup: `python manage.py migrate`

### Files You'll Edit
- **settings.py** - Configure Django (database, allowed hosts, etc.)
- **style.css** - Change colors, fonts, layout
- **index.html** - Modify homepage structure
- **models.py** - Change database structure (advanced)

### Files Django Creates
- **db.sqlite3** - Your database file
- **migrations/** - Database version control
- **media/** - User uploaded files
- **staticfiles/** - Production static files

---

## Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         YOUR WORKFLOW                            │
└─────────────────────────────────────────────────────────────────┘

1. SETUP
   ├── Install: pip install -r requirements.txt
   ├── Database: python manage.py migrate
   └── Admin: python manage.py createsuperuser

2. RUN
   └── Server: python manage.py runserver
       ↓
   ┌──────────────────────────┐
   │  http://127.0.0.1:8000/  │ ← Your Website
   └──────────────────────────┘
       ↓
   ┌──────────────────────────────┐
   │ http://127.0.0.1:8000/admin/ │ ← Admin Panel
   └──────────────────────────────┘

3. MANAGE CONTENT (via Admin Panel)
   ├── Update Profile → Appears on homepage
   ├── Add Skills → Shows in skills section
   ├── Add Projects → Creates new project cards
   └── View Messages → See contact form submissions

4. CUSTOMIZE (optional)
   ├── Edit style.css → Change colors/layout
   ├── Edit templates → Modify structure
   └── Add features → Extend functionality

5. DEPLOY (when ready)
   ├── Choose platform (PythonAnywhere, Render, Railway)
   ├── Follow DEPLOYMENT.md guide
   └── Go live! 🚀
```

---

## Database Schema

```
┌─────────────────┐
│    PROFILE      │ (One profile for the site)
├─────────────────┤
│ name            │
│ title           │
│ description     │
│ email           │
│ is_available    │
│ about_text      │
│ social_urls     │
│ profile_image   │
└─────────────────┘

┌─────────────────┐
│     SKILL       │ (Multiple skills)
├─────────────────┤
│ name            │
│ icon            │
│ order           │
└─────────────────┘
        ↓ Many-to-Many
┌─────────────────┐
│    PROJECT      │ (Multiple projects)
├─────────────────┤
│ title           │
│ slug            │
│ thumbnail       │
│ objective       │
│ screenshots (6) │
│ tools_used      │ → Links to Skills
│ order           │
│ is_published    │
└─────────────────┘
        ↓ One-to-Many
┌─────────────────┐
│ PROJECT         │
│ SHOWCASE        │ (Where project is published)
├─────────────────┤
│ platform_name   │
│ url             │
│ icon            │
└─────────────────┘

┌─────────────────┐
│ CONTACT         │
│ MESSAGE         │ (Form submissions)
├─────────────────┤
│ name            │
│ email           │
│ message         │
│ created_at      │
│ is_read         │
└─────────────────┘
```

---

## How It All Connects

```
USER VISITS SITE
     ↓
┌─────────────────────┐
│   index.html        │ Homepage template
│   (Template)        │
└─────────────────────┘
     ↓ Requests data from
┌─────────────────────┐
│   views.py          │ Fetches data from database
│   (Logic)           │
└─────────────────────┘
     ↓ Gets data from
┌─────────────────────┐
│   models.py         │ Database structure
│   (Database)        │
└─────────────────────┘
     ↓ Returns to
┌─────────────────────┐
│   index.html        │ Shows data with styling
│   + style.css       │
│   + main.js         │
└─────────────────────┘
     ↓
USER SEES WEBSITE
```

---

## File Sizes Reference

Typical file sizes after setup:

```
📄 manage.py           ~500 bytes
📄 requirements.txt    ~30 bytes
📄 db.sqlite3          ~100 KB (grows with content)
📄 models.py           ~5 KB
📄 views.py            ~2 KB
📄 style.css           ~15 KB
📄 index.html          ~8 KB
📁 media/              Varies (your uploads)
```

---

## Quick Reference Commands

```bash
# Start development
python manage.py runserver

# Database operations
python manage.py makemigrations
python manage.py migrate

# Admin operations
python manage.py createsuperuser
python manage.py changepassword username

# Static files (production)
python manage.py collectstatic

# Interactive shell
python manage.py shell

# Show all URLs
python manage.py show_urls
```

---

This structure is optimized for:
✅ Easy management through admin panel
✅ Simple customization
✅ Clear organization
✅ Production-ready deployment
