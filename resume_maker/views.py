from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, FileResponse, HttpResponse
from django.views import View
from django.views.generic import TemplateView
from .models import LinkedInProfile, Resume
from .linkedin_scraper import LinkedInScraper
from .ai_resume_generator import AIResumeGenerator
from .pdf_generator import PDFGenerator
import json
import os


class IndexView(TemplateView):
    """Main landing page for resume maker"""
    template_name = 'resume_maker/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recent_resumes'] = Resume.objects.all().order_by('-created_at')[:5]
        return context


class GenerateResumeView(View):
    """Handle resume generation from LinkedIn URL"""
    
    def post(self, request):
        linkedin_url = request.POST.get('linkedin_url', '').strip()
        template = request.POST.get('template', 'modern')
        
        if not linkedin_url:
            return JsonResponse({'error': 'LinkedIn URL is required'}, status=400)
        
        try:
            # Step 1: Extract LinkedIn profile data
            scraper = LinkedInScraper()
            profile_data = scraper.extract_profile_data(linkedin_url)
            
            # Step 2: Save or get LinkedIn profile
            linkedin_profile, created = LinkedInProfile.objects.get_or_create(
                profile_url=linkedin_url
            )
            linkedin_profile.set_profile_data(profile_data)
            linkedin_profile.save()
            
            # Step 3: Generate resume using AI
            ai_generator = AIResumeGenerator()
            resume_content = ai_generator.generate_resume(profile_data, template)
            
            # Step 4: Generate PDF
            pdf_generator = PDFGenerator()
            pdf_path = pdf_generator.generate_pdf(resume_content, template)
            
            # Step 5: Save resume
            resume = Resume.objects.create(
                linkedin_profile=linkedin_profile,
                template=template,
                resume_content=json.dumps(resume_content),
                pdf_file=pdf_path
            )
            
            return JsonResponse({
                'success': True,
                'resume_id': resume.id,
                'message': 'Resume generated successfully!'
            })
            
        except Exception as e:
            return JsonResponse({
                'error': f'Error generating resume: {str(e)}'
            }, status=500)


class ResumeDetailView(View):
    """Display generated resume"""
    
    def get(self, request, resume_id):
        resume = get_object_or_404(Resume, id=resume_id)
        resume_content = json.loads(resume.resume_content)
        
        context = {
            'resume': resume,
            'resume_content': resume_content,
            'linkedin_profile': resume.linkedin_profile
        }
        
        return render(request, 'resume_maker/resume_detail.html', context)


class DownloadResumeView(View):
    """Download resume as PDF"""
    
    def get(self, request, resume_id):
        resume = get_object_or_404(Resume, id=resume_id)
        
        if not resume.pdf_file or not os.path.exists(resume.pdf_file):
            return HttpResponse('PDF file not found', status=404)
        
        try:
            response = FileResponse(
                open(resume.pdf_file, 'rb'),
                content_type='application/pdf'
            )
            filename = os.path.basename(resume.pdf_file)
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
        except Exception as e:
            return HttpResponse(f'Error downloading file: {str(e)}', status=500)


class PreviewResumeView(View):
    """Preview resume before downloading"""
    
    def post(self, request):
        linkedin_url = request.POST.get('linkedin_url', '').strip()
        template = request.POST.get('template', 'modern')
        
        if not linkedin_url:
            return JsonResponse({'error': 'LinkedIn URL is required'}, status=400)
        
        try:
            scraper = LinkedInScraper()
            profile_data = scraper.extract_profile_data(linkedin_url)
            
            ai_generator = AIResumeGenerator()
            resume_content = ai_generator.generate_resume(profile_data, template)
            
            return JsonResponse({
                'success': True,
                'resume_content': resume_content
            })
            
        except Exception as e:
            return JsonResponse({
                'error': f'Error generating preview: {str(e)}'
            }, status=500)


class TemplateSelectionView(TemplateView):
    """Show available resume templates"""
    template_name = 'resume_maker/templates.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['templates'] = [
            {
                'name': 'modern',
                'title': 'Modern',
                'description': 'Clean and contemporary design with bold headers',
                'preview': '/static/resume_maker/images/modern-preview.png'
            },
            {
                'name': 'classic',
                'title': 'Classic',
                'description': 'Traditional professional layout',
                'preview': '/static/resume_maker/images/classic-preview.png'
            },
            {
                'name': 'minimal',
                'title': 'Minimal',
                'description': 'Simple and elegant with focus on content',
                'preview': '/static/resume_maker/images/minimal-preview.png'
            },
            {
                'name': 'professional',
                'title': 'Professional',
                'description': 'Corporate-style format for traditional industries',
                'preview': '/static/resume_maker/images/professional-preview.png'
            }
        ]
        return context
