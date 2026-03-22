# 🚀 Quick Start Guide

Get your portfolio website running in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install django pillow
```

## Step 2: Setup Database

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 3: Create Admin User

```bash
python manage.py createsuperuser
```

Enter your details when prompted.

## Step 4: Create Initial Profile

```bash
python manage.py shell
```

Copy and paste this:

```python
from portfolio_app.models import Profile

Profile.objects.create(
    name="Rajapandian P",
    title="UI/UX DESIGNER",
    description="specializing in creating meaningful and impactful experiences for digital products.",
    email="rajapandianp27@gmail.com",
    is_available=True,
    about_text="Hi, I'm Rajapandian, a passionate UI/UX designer with expertise in creating beautiful and functional digital experiences. I specialize in transforming complex problems into elegant solutions.",
    behance_url="https://behance.net/yourusername",
    linkedin_url="https://linkedin.com/in/yourusername",
    dribbble_url="https://dribbble.com/yourusername"
)

exit()
```

## Step 5: Run Server

```bash
python manage.py runserver
```

## Step 6: Access Your Site

- **Website:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

Login with your superuser credentials!

## Next Steps

### Add Your First Project

1. Go to admin panel
2. Click "Projects" → "Add Project"
3. Fill in details and upload images
4. Click "Save"
5. View on homepage!

### Add Skills

1. Go to "Skills" in admin
2. Add skill name and upload icon
3. Arrange order
4. Save

### Customize Content

- Update profile information
- Add social media links
- Upload profile picture
- Customize about text

## Common Commands

```bash
# Start server
python manage.py runserver

# Create superuser
python manage.py createsuperuser

# Make migrations
python manage.py makemigrations
python manage.py migrate

# Collect static files (for production)
python manage.py collectstatic
```

## File Structure

```
rajapandian_portfolio/
├── manage.py              ← Run this file
├── README.md              ← Full documentation
├── DEPLOYMENT.md          ← Hosting guide
├── requirements.txt       ← Dependencies
└── portfolio_app/         ← Main app
    ├── static/           ← CSS & JS
    ├── templates/        ← HTML
    └── models.py         ← Database models
```

## Need Help?

Check the full README.md for:
- Detailed installation guide
- Admin panel tutorial
- Deployment instructions
- Troubleshooting tips

Happy building! 🎨
