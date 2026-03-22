from django.db import models
from django.core.validators import URLValidator

class Profile(models.Model):
    """Main profile information"""
    name = models.CharField(max_length=100, default="Rajapandian P")
    title = models.CharField(max_length=200, default="UI/UX DESIGNER")
    description = models.TextField(default="specializing in creating meaningful and impactful experiences for digital products.")
    email = models.EmailField(default="rajapandianp27@gmail.com")
    is_available = models.BooleanField(default=True)
    
    # About section
    about_text = models.TextField(default="Lorem ipsum dolor sit amet...")
    
    # Social Links
    behance_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    dribbble_url = models.URLField(blank=True, null=True)
    
    # Profile image
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    
    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        # Ensure only one profile exists
        if not self.pk and Profile.objects.exists():
            raise ValueError('Only one Profile instance is allowed')
        return super(Profile, self).save(*args, **kwargs)


class Skill(models.Model):
    """Skills/Tools the designer knows"""
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='skills/', help_text="Upload skill icon/logo")
    order = models.IntegerField(default=0, help_text="Order of display (lower numbers first)")
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Skill"
        verbose_name_plural = "Skills"
    
    def __str__(self):
        return self.name


class Project(models.Model):
    """Portfolio projects"""
    title = models.CharField(max_length=200, default="Project Title")
    slug = models.SlugField(unique=True, help_text="URL-friendly version of title (auto-generated)")
    thumbnail = models.ImageField(upload_to='projects/thumbnails/', help_text="Project card thumbnail")
    
    # Project Details Page
    objective = models.TextField(help_text="What was the goal of this project?")
    
    # Screenshots
    screenshot_1 = models.ImageField(upload_to='projects/screenshots/', blank=True, null=True)
    screenshot_2 = models.ImageField(upload_to='projects/screenshots/', blank=True, null=True)
    screenshot_3 = models.ImageField(upload_to='projects/screenshots/', blank=True, null=True)
    screenshot_4 = models.ImageField(upload_to='projects/screenshots/', blank=True, null=True)
    screenshot_5 = models.ImageField(upload_to='projects/screenshots/', blank=True, null=True)
    screenshot_6 = models.ImageField(upload_to='projects/screenshots/', blank=True, null=True)
    
    # Tools Used
    tools_used = models.ManyToManyField(Skill, blank=True, related_name='projects')
    
    # Metadata
    order = models.IntegerField(default=0, help_text="Order of display on homepage")
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Project"
        verbose_name_plural = "Projects"
    
    def __str__(self):
        return self.title
    
    def get_screenshots(self):
        """Return list of non-empty screenshots"""
        screenshots = []
        for i in range(1, 7):
            screenshot = getattr(self, f'screenshot_{i}')
            if screenshot:
                screenshots.append(screenshot)
        return screenshots


class ProjectShowcase(models.Model):
    """External platforms where project is showcased"""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='showcases')
    platform_name = models.CharField(max_length=100, help_text="e.g., Behance, Dribbble")
    url = models.URLField()
    icon = models.ImageField(upload_to='showcase_icons/', blank=True, null=True)
    
    class Meta:
        verbose_name = "Project Showcase"
        verbose_name_plural = "Project Showcases"
    
    def __str__(self):
        return f"{self.project.title} on {self.platform_name}"


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
    
    def __str__(self):
        return f"Message from {self.name} - {self.created_at.strftime('%Y-%m-%d')}"
