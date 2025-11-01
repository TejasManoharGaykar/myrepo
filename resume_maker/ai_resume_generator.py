import os
import json


class AIResumeGenerator:
    """
    Generates professional resume content using AI.
    Supports multiple resume templates and styles.
    """
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get('OPENAI_API_KEY')
        self.use_mock = not self.api_key
    
    def generate_resume(self, profile_data, template='modern'):
        """
        Generate resume content from LinkedIn profile data.
        
        Args:
            profile_data (dict): Extracted LinkedIn profile data
            template (str): Resume template style
            
        Returns:
            dict: Generated resume content with sections
        """
        if self.use_mock:
            return self._generate_mock_resume(profile_data, template)
        else:
            return self._generate_ai_resume(profile_data, template)
    
    def _generate_ai_resume(self, profile_data, template):
        """
        Generate resume using OpenAI API.
        """
        try:
            import openai
            openai.api_key = self.api_key
            
            prompt = self._create_prompt(profile_data, template)
            
            response = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a professional resume writer with expertise in creating ATS-friendly, compelling resumes."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            resume_content = response.choices[0].message.content
            return self._parse_ai_response(resume_content, profile_data)
            
        except Exception as e:
            print(f"AI generation failed: {str(e)}, falling back to mock")
            return self._generate_mock_resume(profile_data, template)
    
    def _create_prompt(self, profile_data, template):
        """Create prompt for AI resume generation"""
        return f"""
        Create a professional {template} style resume based on the following LinkedIn profile data:
        
        Name: {profile_data.get('name')}
        Headline: {profile_data.get('headline')}
        Summary: {profile_data.get('summary')}
        
        Experience:
        {json.dumps(profile_data.get('experience', []), indent=2)}
        
        Education:
        {json.dumps(profile_data.get('education', []), indent=2)}
        
        Skills: {', '.join(profile_data.get('skills', []))}
        
        Certifications:
        {json.dumps(profile_data.get('certifications', []), indent=2)}
        
        Please generate:
        1. A compelling professional summary (3-4 sentences)
        2. Optimized experience descriptions with quantifiable achievements
        3. Well-organized skills section
        4. Professional formatting suitable for ATS systems
        
        Return the content in a structured format with clear sections.
        """
    
    def _parse_ai_response(self, ai_content, profile_data):
        """Parse AI response into structured resume data"""
        return {
            'name': profile_data.get('name'),
            'headline': profile_data.get('headline'),
            'contact': {
                'location': profile_data.get('location'),
                'linkedin': profile_data.get('profile_url')
            },
            'summary': self._extract_summary(ai_content, profile_data),
            'experience': profile_data.get('experience', []),
            'education': profile_data.get('education', []),
            'skills': profile_data.get('skills', []),
            'certifications': profile_data.get('certifications', []),
            'languages': profile_data.get('languages', [])
        }
    
    def _extract_summary(self, ai_content, profile_data):
        """Extract or generate professional summary"""
        if 'PROFESSIONAL SUMMARY' in ai_content.upper():
            lines = ai_content.split('\n')
            summary_started = False
            summary_lines = []
            
            for line in lines:
                if 'PROFESSIONAL SUMMARY' in line.upper():
                    summary_started = True
                    continue
                if summary_started:
                    if line.strip() and not line.strip().startswith('#'):
                        summary_lines.append(line.strip())
                    if len(summary_lines) > 0 and (line.strip().startswith('#') or 'EXPERIENCE' in line.upper()):
                        break
            
            if summary_lines:
                return ' '.join(summary_lines)
        
        return profile_data.get('summary', '')
    
    def _generate_mock_resume(self, profile_data, template):
        """
        Generate resume without AI (fallback method).
        Uses profile data directly with some enhancements.
        """
        return {
            'name': profile_data.get('name', 'Professional Name'),
            'headline': profile_data.get('headline', 'Professional Title'),
            'contact': {
                'location': profile_data.get('location', ''),
                'linkedin': profile_data.get('profile_url', ''),
                'email': 'contact@email.com',
                'phone': '+1 (555) 123-4567'
            },
            'summary': self._enhance_summary(profile_data.get('summary', '')),
            'experience': self._enhance_experience(profile_data.get('experience', [])),
            'education': profile_data.get('education', []),
            'skills': self._organize_skills(profile_data.get('skills', [])),
            'certifications': profile_data.get('certifications', []),
            'languages': profile_data.get('languages', []),
            'template': template
        }
    
    def _enhance_summary(self, summary):
        """Enhance professional summary"""
        if not summary:
            return "Dynamic and results-oriented professional with proven track record of delivering high-quality solutions. Strong technical expertise combined with excellent communication and leadership skills."
        return summary
    
    def _enhance_experience(self, experience_list):
        """Enhance experience descriptions"""
        enhanced = []
        for exp in experience_list:
            enhanced_exp = exp.copy()
            if 'description' in enhanced_exp:
                desc = enhanced_exp['description']
                if not desc.startswith('•'):
                    enhanced_exp['description'] = f"• {desc}"
            enhanced.append(enhanced_exp)
        return enhanced
    
    def _organize_skills(self, skills_list):
        """Organize skills into categories"""
        if not skills_list:
            return {
                'technical': [],
                'soft': [],
                'tools': []
            }
        
        technical_keywords = ['python', 'javascript', 'java', 'c++', 'sql', 'react', 'node', 'django', 'flask']
        tool_keywords = ['git', 'docker', 'kubernetes', 'aws', 'azure', 'jenkins', 'jira']
        
        categorized = {
            'technical': [],
            'tools': [],
            'soft': []
        }
        
        for skill in skills_list:
            skill_lower = skill.lower()
            if any(keyword in skill_lower for keyword in technical_keywords):
                categorized['technical'].append(skill)
            elif any(keyword in skill_lower for keyword in tool_keywords):
                categorized['tools'].append(skill)
            else:
                categorized['soft'].append(skill)
        
        if not categorized['technical']:
            categorized['all'] = skills_list
            return categorized
        
        return categorized
