from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    icon_class = models.CharField(max_length=100, blank=True)
    featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class TeamMember(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=150)
    photo_path = models.CharField(max_length=255, blank=True)
    photo = models.ImageField(upload_to="team/", blank=True, null=True)

    def __str__(self):
        return self.name

class Testimonial(models.Model):
    name = models.CharField(max_length=150)
    designation = models.CharField(max_length=150, blank=True)
    text = models.TextField()
    photo_path = models.CharField(max_length=255, blank=True)
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)

    def __str__(self):
        return self.name
