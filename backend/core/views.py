from django.shortcuts import render
from .models import Service, TeamMember, Testimonial

def home(request):
    services = Service.objects.filter(featured=True)[:6]
    team_members = TeamMember.objects.all()[:5]
    testimonials = Testimonial.objects.all()[:3]
    return render(request, "index.html", {
        "services": services,
        "team_members": team_members,
        "testimonials": testimonials,
    })

def team(request):
    team_members = TeamMember.objects.all()
    testimonials = Testimonial.objects.all()[:6]
    return render(request, "team.html", {
        "team_members": team_members,
        "testimonials": testimonials,
    })

