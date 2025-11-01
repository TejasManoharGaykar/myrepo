from django.contrib import admin
from .models import LinkedInProfile, Resume


@admin.register(LinkedInProfile)
class LinkedInProfileAdmin(admin.ModelAdmin):
    list_display = ('profile_url', 'created_at', 'updated_at')
    search_fields = ('profile_url',)


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('linkedin_profile', 'template', 'created_at')
    list_filter = ('template', 'created_at')
    search_fields = ('linkedin_profile__profile_url',)
