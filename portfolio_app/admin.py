from django.contrib import admin
from django.utils.html import format_html
from .models import Profile, Skill, Project, ProjectShowcase, ContactMessage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'is_available', 'availability_badge']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'title', 'description', 'email', 'is_available', 'profile_image')
        }),
        ('About Section', {
            'fields': ('about_text',)
        }),
        ('Social Links', {
            'fields': ('behance_url', 'linkedin_url', 'dribbble_url')
        }),
    )
    
    def availability_badge(self, obj):
        if obj.is_available:
            return format_html('<span style="color: {}; font-weight: bold;">● Available for Hire</span>', '#10b981')
        return format_html('<span style="color: {}; font-weight: bold;">● Not Available</span>', '#ef4444')
    availability_badge.short_description = 'Status'
    
    def has_add_permission(self, request):
        # Only allow one profile
        if Profile.objects.exists():
            return False
        return True
    
    def has_delete_permission(self, request, obj=None):
        # Prevent deletion of profile
        return False


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon_preview', 'order']
    list_editable = ['order']
    list_display_links = ['name']
    search_fields = ['name']
    
    def icon_preview(self, obj):
        if obj.icon:
            return format_html('<img src="{}" width="40" height="40" style="object-fit: contain;" />', obj.icon.url)
        return '-'
    icon_preview.short_description = 'Icon'


class ProjectShowcaseInline(admin.TabularInline):
    model = ProjectShowcase
    extra = 1
    fields = ['platform_name', 'url', 'icon']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'thumbnail_preview', 'tools_count', 'is_published', 'order', 'created_at']
    list_editable = ['is_published', 'order']
    list_filter = ['is_published', 'created_at', 'tools_used']
    search_fields = ['title', 'objective']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tools_used']
    inlines = [ProjectShowcaseInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'thumbnail', 'is_published', 'order'),
            'description': 'Enter the basic project information. The slug will be auto-generated from the title.'
        }),
        ('Project Details', {
            'fields': ('objective',),
            'description': 'Describe what this project is about, what problems it solved, and your role.'
        }),
        ('Tools & Skills Used', {
            'fields': ('tools_used',),
            'description': 'Select all the tools and technologies you used for this project. You can add new skills from the Skills section.',
            'classes': ('wide',)
        }),
        ('Screenshots', {
            'fields': ('screenshot_1', 'screenshot_2', 'screenshot_3', 
                      'screenshot_4', 'screenshot_5', 'screenshot_6'),
            'classes': ('collapse',),
            'description': 'Upload up to 6 screenshots of your project.'
        }),
    )
    
    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html('<img src="{}" width="80" height="60" style="object-fit: cover; border-radius: 4px;" />', 
                             obj.thumbnail.url)
        return '-'
    thumbnail_preview.short_description = 'Thumbnail'
    
    def tools_count(self, obj):
        count = obj.tools_used.count()
        if count > 0:
            tools = ', '.join([tool.name for tool in obj.tools_used.all()[:3]])
            if count > 3:
                tools += f' +{count-3} more'
            return format_html('<span title="{}">{} tools</span>', tools, count)
        return format_html('<span style="color: {};">No tools</span>', '#f59e0b')
    tools_count.short_description = 'Tools Used'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'message_preview', 'created_at', 'is_read', 'read_status']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'message']
    readonly_fields = ['name', 'email', 'message', 'created_at']
    list_editable = ['is_read']
    date_hierarchy = 'created_at'
    
    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Message'
    
    def read_status(self, obj):
        if obj.is_read:
            return format_html('<span style="color: {};">✓ Read</span>', '#10b981')
        return format_html('<span style="color: {};">● Unread</span>', '#f59e0b')
    read_status.short_description = 'Status'
    
    def has_add_permission(self, request):
        # Contact messages are created through the form only
        return False


# Customize admin site
admin.site.site_header = "Rajapandian Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Welcome to Portfolio Management"
