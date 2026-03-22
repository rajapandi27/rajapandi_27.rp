# Complete Usage & Customization Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Admin Panel Guide](#admin-panel-guide)
3. [Customization Options](#customization-options)
4. [Adding Content](#adding-content)
5. [Deployment](#deployment)
6. [Troubleshooting](#troubleshooting)

---

## Getting Started

### Local Development Setup

1. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Admin Account**
   ```bash
   python manage.py createsuperuser
   ```
   - Username: admin
   - Email: your@email.com
   - Password: (secure password)

4. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

5. **Access Site**
   - Homepage: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

---

## Admin Panel Guide

### Dashboard Overview

When you log in to the admin panel, you'll see:

- **Profile** - Your personal information (name, title, about, etc.)
- **Skills** - Technologies and tools you know
- **Projects** - Your portfolio work
- **Contact Messages** - Form submissions from visitors

### Managing Profile (Your Information)

1. Click on **Profile**
2. You'll see your profile (only one exists)
3. Click to edit:

**Basic Information:**
- Name: Your full name
- Title: Your role (e.g., "UI/UX DESIGNER")
- Description: Short tagline
- Email: Contact email
- Is Available: Toggle hiring availability
- Profile Image: Upload your photo/avatar

**About Section:**
- About Text: Write about yourself (supports multiple paragraphs)

**Social Links:**
- Behance URL: https://behance.net/username
- LinkedIn URL: https://linkedin.com/in/username
- Dribbble URL: https://dribbble.com/username

4. Click **Save**

### Adding Skills

Skills appear as icons on your homepage.

**Step-by-step:**

1. Go to **Skills** → **Add Skill**
2. Fill in:
   - **Name**: Tool/skill name (e.g., "Figma", "Adobe XD")
   - **Icon**: Upload logo/icon (PNG, SVG recommended)
     - Size: 100x100px or larger
     - Transparent background works best
   - **Order**: Number for sorting (0 = first, 1 = second, etc.)
3. Click **Save and add another** to add more
4. Click **Save** when done

**Tips:**
- Download skill icons from:
  - https://simpleicons.org/
  - https://www.vectorlogo.zone/
  - Official brand websites
- Keep icon sizes consistent (square format)
- Use transparent backgrounds

### Adding Projects

Projects are your portfolio pieces. Each project gets its own detail page.

**Step-by-step:**

1. Go to **Projects** → **Add Project**

2. **Basic Information:**
   - **Title**: Project name (e.g., "E-Voting Application")
   - **Slug**: URL-friendly version (auto-filled)
     - Example: "e-voting-application"
     - Used in URL: yoursite.com/project/e-voting-application/
   - **Thumbnail**: Main project image for cards
     - Recommended: 800x600px
     - JPG or PNG
   - **Is Published**: Check to make visible
   - **Order**: Display order on homepage (lower = first)

3. **Project Details:**
   - **Objective**: Detailed description of the project
     - What problem did it solve?
     - What was your role?
     - What were the outcomes?
   - Use multiple paragraphs for readability

4. **Screenshots** (optional, up to 6):
   - Upload project screenshots/mockups
   - Recommended size: 1200x800px
   - Show different aspects of the project
   - Will display in a grid on project detail page

5. **Tools & Skills:**
   - Select from previously added skills
   - Hold Ctrl/Cmd to select multiple
   - Shows which technologies were used

6. **Project Showcases** (optional):
   - Click "Add another Project Showcase"
   - **Platform Name**: Where it's published (e.g., "Behance")
   - **URL**: Direct link to project
   - **Icon**: Platform logo (optional)
   - Add multiple showcases if published on different platforms

7. Click **Save**

**Project Best Practices:**
- Write clear, concise objectives (2-4 paragraphs)
- Use high-quality screenshots
- Select relevant skills only
- Keep thumbnails consistent in style
- Publish only polished work

### Managing Contact Messages

View messages submitted through your contact form.

**Features:**
- See all submissions with name, email, and message
- Mark as read/unread
- Search by name or email
- Filter by read status
- Sort by date

**To respond to messages:**
- Copy the email address
- Use your email client to reply
- Mark as read in admin

---

## Customization Options

### Changing Colors

Edit `portfolio_app/static/css/style.css`:

```css
:root {
    --bg-primary: #1a1a1a;      /* Main background color */
    --bg-secondary: #2d2d2d;    /* Card/section backgrounds */
    --text-primary: #ffffff;     /* Main text color */
    --text-secondary: #cccccc;   /* Subtle text */
    --accent-blue: #4a9eff;      /* Links, buttons, highlights */
    --accent-green: #10b981;     /* Success, available badge */
    --accent-yellow: #fbbf24;    /* Warning/info */
    --border-color: #444444;     /* Borders */
}
```

**Color Scheme Examples:**

**Purple Theme:**
```css
--accent-blue: #8b5cf6;
--accent-green: #10b981;
```

**Orange Theme:**
```css
--accent-blue: #f97316;
--accent-green: #22c55e;
```

**Red Theme:**
```css
--accent-blue: #ef4444;
--accent-green: #10b981;
```

### Changing Fonts

Add to `style.css` (at the top):

```css
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

body {
    font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
}
```

Popular font combinations:
- Poppins (modern, clean)
- Inter (professional)
- Montserrat (bold, friendly)
- Roboto (classic, readable)

### Modifying Layout

**Change grid columns (works section):**

Find in `style.css`:
```css
.works-grid {
    grid-template-columns: repeat(3, 1fr); /* Change 3 to 2 or 4 */
}
```

**Adjust spacing:**
```css
.section-title {
    margin-bottom: 30px; /* Increase/decrease spacing */
}
```

### Adding Custom Sections

1. Edit `templates/portfolio_app/index.html`
2. Add new section:
```html
<section class="custom-section">
    <div class="container">
        <h2 class="section-title">New Section</h2>
        <!-- Your content here -->
    </div>
</section>
```
3. Style in `style.css`:
```css
.custom-section {
    padding: 60px 0;
}
```

### Customizing Navigation

Edit `templates/portfolio_app/index.html`, find:
```html
<ul class="nav-links">
    <li><a href="#home" class="nav-link">HOME</a></li>
    <!-- Add/remove/edit links -->
</ul>
```

---

## Adding Content (Step-by-Step Examples)

### Example 1: Adding First Project

1. **Prepare Materials:**
   - Project thumbnail (800x600px)
   - 3-6 screenshots
   - Write project description

2. **In Admin Panel:**
   - Projects → Add Project
   - Title: "Mobile Banking App Redesign"
   - Slug: auto-fills to "mobile-banking-app-redesign"
   - Upload thumbnail
   - Objective: "Redesigned the user interface for a major bank's mobile application to improve usability and modernize the design. Conducted user research, created wireframes, and delivered high-fidelity prototypes. Result: 40% increase in user satisfaction scores."
   - Upload screenshots
   - Select tools: Figma, Adobe XD, Illustrator
   - Order: 0 (shows first)
   - Is Published: ✓
   - Save

3. **Result:**
   - Appears on homepage
   - Clickable to detail page
   - Shows tools used
   - Displays all screenshots

### Example 2: Adding Skills Set

Common skill sets to add:

**UI/UX Designer:**
- Figma
- Adobe XD
- Adobe Illustrator
- Adobe Photoshop
- Sketch
- InVision
- Principle

**Web Designer:**
- HTML5
- CSS3
- JavaScript
- React
- Figma
- Photoshop

**For each skill:**
1. Download icon (100x100px)
2. Skills → Add Skill
3. Name + Upload + Order number
4. Save

### Example 3: Setting Up Social Links

1. Profile → Edit
2. Add your URLs:
   - Behance: https://www.behance.net/rajapandian27
   - LinkedIn: https://www.linkedin.com/in/rajapandian-p/
   - Dribbble: https://dribbble.com/rajapandian
3. Save
4. Links appear on homepage with icons

---

## Deployment

### Quick Deploy to PythonAnywhere (FREE)

1. **Create account:** pythonanywhere.com
2. **Upload files:** Use Files tab or Git
3. **Install dependencies:**
   ```bash
   pip install --user django pillow
   ```
4. **Setup database:**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. **Configure web app:**
   - Web tab → Add new web app
   - Manual configuration → Python 3.10
   - Set WSGI file (see DEPLOYMENT.md)
6. **Reload** and visit your site!

**Full deployment guide:** See `DEPLOYMENT.md`

---

## Troubleshooting

### Images Not Showing

**Problem:** Uploaded images don't display

**Solutions:**
1. Check file was uploaded successfully
2. Verify media URL in settings
3. Ensure development server is running
4. Clear browser cache
5. For production, configure static/media file serving

### Admin CSS Missing

**Problem:** Admin panel has no styling

**Solution:**
```bash
python manage.py collectstatic
```

### Can't Login to Admin

**Problem:** Forgot admin password

**Solution:**
```bash
python manage.py changepassword admin
```

### Database Errors

**Problem:** "No such table" errors

**Solution:**
```bash
python manage.py makemigrations
python manage.py migrate
```

### Port Already in Use

**Problem:** "Address already in use"

**Solution:**
```bash
# Use different port
python manage.py runserver 8080

# Or find and kill the process
# Windows
netstat -ano | findstr :8000

# Mac/Linux
lsof -ti:8000 | xargs kill
```

### Static Files Not Loading

**Problem:** CSS/JS not working

**Solutions:**
1. Clear browser cache (Ctrl+Shift+R)
2. Check file paths in templates
3. Run: `python manage.py collectstatic`
4. Verify STATIC_URL in settings.py

---

## Tips & Best Practices

### Content Tips

1. **Project Descriptions:**
   - Focus on problems solved
   - Mention your specific role
   - Include measurable results
   - Keep it concise (200-400 words)

2. **Images:**
   - Use consistent dimensions
   - Optimize for web (< 1MB each)
   - High quality but compressed
   - Show variety (mockups, finals, process)

3. **Skills:**
   - Only include what you're confident in
   - Group by category (design, dev, tools)
   - Keep icons uniform style

### Maintenance

1. **Regular Updates:**
   - Add new projects quarterly
   - Update about section yearly
   - Keep skills current
   - Review contact messages weekly

2. **Backups:**
   - Download database monthly
   - Backup media files
   - Keep code in Git

3. **Performance:**
   - Compress images before upload
   - Limit projects to 10-15 best work
   - Remove old/outdated content

---

## Getting Help

- **Django Documentation:** https://docs.djangoproject.com/
- **Check README.md** for more details
- **Review DEPLOYMENT.md** for hosting
- **Error logs:** Check terminal for details

---

**Created for:** Rajapandian P  
**Last Updated:** 2025  
**Version:** 1.0
