from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Profile, Project, Skill, ContactMessage

def index(request):
    """Homepage view"""
    try:
        profile = Profile.objects.first()
    except Profile.DoesNotExist:
        profile = None
    
    projects = Project.objects.filter(is_published=True)
    skills = Skill.objects.all()
    
    context = {
        'profile': profile,
        'projects': projects,
        'skills': skills,
    }
    return render(request, 'portfolio_app/index.html', context)


def project_detail(request, slug):
    """Project detail view"""
    project = get_object_or_404(Project, slug=slug, is_published=True)
    profile = Profile.objects.first()
    
    context = {
        'project': project,
        'profile': profile,
    }
    return render(request, 'portfolio_app/project_detail.html', context)


def contact_submit(request):
    """Handle contact form submission"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        
        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                message=message
            )
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'status': 'success', 'message': 'Message sent successfully!'})
            else:
                messages.success(request, 'Message sent successfully! I will get back to you soon.')
                return redirect('index')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'status': 'error', 'message': 'Please fill all fields.'})
            else:
                messages.error(request, 'Please fill all fields.')
                return redirect('index')
    
    return redirect('index')
