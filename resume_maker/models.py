from django.db import models
import json


class LinkedInProfile(models.Model):
    profile_url = models.URLField(max_length=500, unique=True)
    profile_data = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def set_profile_data(self, data):
        self.profile_data = json.dumps(data)
    
    def get_profile_data(self):
        if self.profile_data:
            return json.loads(self.profile_data)
        return {}
    
    def __str__(self):
        return self.profile_url


class Resume(models.Model):
    TEMPLATE_CHOICES = [
        ('modern', 'Modern'),
        ('classic', 'Classic'),
        ('minimal', 'Minimal'),
        ('professional', 'Professional'),
    ]
    
    linkedin_profile = models.ForeignKey(LinkedInProfile, on_delete=models.CASCADE, related_name='resumes')
    template = models.CharField(max_length=50, choices=TEMPLATE_CHOICES, default='modern')
    resume_content = models.TextField()
    pdf_file = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Resume for {self.linkedin_profile.profile_url} - {self.template}"
