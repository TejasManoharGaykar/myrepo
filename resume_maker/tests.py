from django.test import TestCase, Client
from django.urls import reverse
from .models import LinkedInProfile, Resume
from .linkedin_scraper import LinkedInScraper
from .ai_resume_generator import AIResumeGenerator
from .pdf_generator import PDFGenerator
import json


class LinkedInScraperTestCase(TestCase):
    """Test LinkedIn scraper functionality"""
    
    def setUp(self):
        self.scraper = LinkedInScraper()
    
    def test_valid_linkedin_url(self):
        """Test URL validation"""
        valid_urls = [
            'https://www.linkedin.com/in/johndoe',
            'https://linkedin.com/in/johndoe',
            'www.linkedin.com/in/johndoe',
        ]
        for url in valid_urls:
            self.assertTrue(self.scraper._is_valid_linkedin_url(url))
    
    def test_invalid_linkedin_url(self):
        """Test invalid URL rejection"""
        invalid_urls = [
            'https://facebook.com/johndoe',
            'not-a-url',
            'https://linkedin.com/company/test',
        ]
        for url in invalid_urls:
            self.assertFalse(self.scraper._is_valid_linkedin_url(url))
    
    def test_profile_extraction(self):
        """Test profile data extraction"""
        url = 'https://www.linkedin.com/in/test'
        data = self.scraper.extract_profile_data(url)
        
        self.assertIn('name', data)
        self.assertIn('headline', data)
        self.assertIn('experience', data)
        self.assertIn('education', data)
        self.assertIn('skills', data)


class AIResumeGeneratorTestCase(TestCase):
    """Test AI resume generator"""
    
    def setUp(self):
        self.generator = AIResumeGenerator()
        self.sample_data = {
            'name': 'John Doe',
            'headline': 'Software Engineer',
            'summary': 'Experienced developer',
            'experience': [],
            'education': [],
            'skills': ['Python', 'Django'],
        }
    
    def test_resume_generation(self):
        """Test resume content generation"""
        resume = self.generator.generate_resume(self.sample_data, 'modern')
        
        self.assertIn('name', resume)
        self.assertIn('headline', resume)
        self.assertIn('summary', resume)
        self.assertEqual(resume['name'], 'John Doe')
    
    def test_skills_organization(self):
        """Test skills categorization"""
        skills = ['Python', 'JavaScript', 'Docker', 'Leadership']
        organized = self.generator._organize_skills(skills)
        
        self.assertIsInstance(organized, dict)
        self.assertIn('technical', organized)


class PDFGeneratorTestCase(TestCase):
    """Test PDF generator"""
    
    def setUp(self):
        self.pdf_gen = PDFGenerator(output_dir='media/test_resumes')
        self.sample_resume = {
            'name': 'John Doe',
            'headline': 'Software Engineer',
            'contact': {'location': 'San Francisco', 'email': 'john@example.com'},
            'summary': 'Experienced software engineer',
            'experience': [],
            'education': [],
            'skills': ['Python', 'Django'],
        }
    
    def test_filename_generation(self):
        """Test unique filename generation"""
        filename = self.pdf_gen._generate_filename('John Doe')
        self.assertTrue(filename.endswith('.pdf'))
        self.assertIn('John_Doe', filename)
    
    def test_html_content_creation(self):
        """Test HTML content generation"""
        html = self.pdf_gen._create_html_content(self.sample_resume, 'modern')
        self.assertIn('John Doe', html)
        self.assertIn('Software Engineer', html)


class ModelTestCase(TestCase):
    """Test database models"""
    
    def test_linkedin_profile_creation(self):
        """Test LinkedInProfile model"""
        profile = LinkedInProfile.objects.create(
            profile_url='https://www.linkedin.com/in/test'
        )
        profile.set_profile_data({'name': 'Test User'})
        profile.save()
        
        self.assertEqual(profile.profile_url, 'https://www.linkedin.com/in/test')
        self.assertEqual(profile.get_profile_data()['name'], 'Test User')
    
    def test_resume_creation(self):
        """Test Resume model"""
        profile = LinkedInProfile.objects.create(
            profile_url='https://www.linkedin.com/in/test'
        )
        resume = Resume.objects.create(
            linkedin_profile=profile,
            template='modern',
            resume_content=json.dumps({'name': 'Test'})
        )
        
        self.assertEqual(resume.template, 'modern')
        self.assertEqual(resume.linkedin_profile, profile)


class ViewTestCase(TestCase):
    """Test views"""
    
    def setUp(self):
        self.client = Client()
    
    def test_index_view(self):
        """Test index page loads"""
        response = self.client.get(reverse('resume_maker:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'AI Resume Maker')
    
    def test_templates_view(self):
        """Test templates page loads"""
        response = self.client.get(reverse('resume_maker:templates'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Modern')
        self.assertContains(response, 'Classic')
    
    def test_generate_resume_post(self):
        """Test resume generation"""
        response = self.client.post(reverse('resume_maker:generate'), {
            'linkedin_url': 'https://www.linkedin.com/in/test',
            'template': 'modern'
        })
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertTrue(data.get('success'))
    
    def test_generate_resume_without_url(self):
        """Test validation error"""
        response = self.client.post(reverse('resume_maker:generate'), {
            'template': 'modern'
        })
        
        self.assertEqual(response.status_code, 400)


class IntegrationTestCase(TestCase):
    """Test complete workflow"""
    
    def test_complete_resume_generation_flow(self):
        """Test end-to-end resume generation"""
        # Step 1: Extract profile data
        scraper = LinkedInScraper()
        profile_data = scraper.extract_profile_data('https://www.linkedin.com/in/test')
        self.assertIsNotNone(profile_data)
        
        # Step 2: Save profile
        profile = LinkedInProfile.objects.create(
            profile_url='https://www.linkedin.com/in/test'
        )
        profile.set_profile_data(profile_data)
        profile.save()
        
        # Step 3: Generate resume
        generator = AIResumeGenerator()
        resume_content = generator.generate_resume(profile_data, 'modern')
        self.assertIsNotNone(resume_content)
        
        # Step 4: Save resume
        resume = Resume.objects.create(
            linkedin_profile=profile,
            template='modern',
            resume_content=json.dumps(resume_content)
        )
        
        # Verify
        self.assertEqual(Resume.objects.count(), 1)
        self.assertEqual(LinkedInProfile.objects.count(), 1)
