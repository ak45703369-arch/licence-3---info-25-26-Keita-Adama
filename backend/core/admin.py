from django.contrib import admin
from .models import Service, TeamMember, Testimonial

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "featured")
    list_filter = ("featured",)
    search_fields = ("name", "description")

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role")
    search_fields = ("name", "role")

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "designation")
    search_fields = ("name", "designation", "text")

