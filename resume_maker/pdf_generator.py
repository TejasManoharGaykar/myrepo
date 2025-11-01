import os
from datetime import datetime


class PDFGenerator:
    """
    Generates PDF resumes from HTML content.
    Uses ReportLab or WeasyPrint for PDF generation.
    """
    
    def __init__(self, output_dir='media/resumes'):
        self.output_dir = output_dir
        self._ensure_output_dir()
    
    def _ensure_output_dir(self):
        """Create output directory if it doesn't exist"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_pdf(self, resume_data, template='modern'):
        """
        Generate PDF from resume data.
        
        Args:
            resume_data (dict): Resume content
            template (str): Template style
            
        Returns:
            str: Path to generated PDF file
        """
        try:
            # Try using WeasyPrint first (better HTML/CSS support)
            return self._generate_with_weasyprint(resume_data, template)
        except ImportError:
            try:
                # Fallback to ReportLab
                return self._generate_with_reportlab(resume_data, template)
            except ImportError:
                # Fallback to HTML file if no PDF library available
                return self._generate_html_fallback(resume_data, template)
    
    def _generate_with_weasyprint(self, resume_data, template):
        """Generate PDF using WeasyPrint"""
        from weasyprint import HTML, CSS
        
        html_content = self._create_html_content(resume_data, template)
        filename = self._generate_filename(resume_data.get('name', 'resume'))
        filepath = os.path.join(self.output_dir, filename)
        
        HTML(string=html_content).write_pdf(filepath)
        return filepath
    
    def _generate_with_reportlab(self, resume_data, template):
        """Generate PDF using ReportLab"""
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib import colors
        
        filename = self._generate_filename(resume_data.get('name', 'resume'))
        filepath = os.path.join(self.output_dir, filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=letter,
                                rightMargin=0.75*inch, leftMargin=0.75*inch,
                                topMargin=0.75*inch, bottomMargin=0.75*inch)
        
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=6,
            alignment=1  # Center
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#2563eb'),
            spaceAfter=12,
            spaceBefore=12
        )
        
        # Name
        story.append(Paragraph(resume_data.get('name', ''), title_style))
        story.append(Paragraph(resume_data.get('headline', ''), styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Contact Info
        contact = resume_data.get('contact', {})
        contact_text = f"{contact.get('location', '')} | {contact.get('email', '')} | {contact.get('linkedin', '')}"
        story.append(Paragraph(contact_text, styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Summary
        if resume_data.get('summary'):
            story.append(Paragraph('PROFESSIONAL SUMMARY', heading_style))
            story.append(Paragraph(resume_data['summary'], styles['Normal']))
            story.append(Spacer(1, 0.2*inch))
        
        # Experience
        if resume_data.get('experience'):
            story.append(Paragraph('EXPERIENCE', heading_style))
            for exp in resume_data['experience']:
                story.append(Paragraph(f"<b>{exp.get('title', '')}</b> - {exp.get('company', '')}", styles['Normal']))
                story.append(Paragraph(f"{exp.get('duration', '')} | {exp.get('location', '')}", styles['Normal']))
                story.append(Paragraph(exp.get('description', ''), styles['Normal']))
                story.append(Spacer(1, 0.15*inch))
        
        # Education
        if resume_data.get('education'):
            story.append(Paragraph('EDUCATION', heading_style))
            for edu in resume_data['education']:
                story.append(Paragraph(f"<b>{edu.get('degree', '')}</b>", styles['Normal']))
                story.append(Paragraph(f"{edu.get('school', '')} | {edu.get('year', '')}", styles['Normal']))
                if edu.get('description'):
                    story.append(Paragraph(edu['description'], styles['Normal']))
                story.append(Spacer(1, 0.15*inch))
        
        # Skills
        if resume_data.get('skills'):
            story.append(Paragraph('SKILLS', heading_style))
            skills = resume_data['skills']
            if isinstance(skills, dict):
                for category, skill_list in skills.items():
                    if skill_list:
                        story.append(Paragraph(f"<b>{category.title()}:</b> {', '.join(skill_list)}", styles['Normal']))
            else:
                story.append(Paragraph(', '.join(skills), styles['Normal']))
            story.append(Spacer(1, 0.15*inch))
        
        # Certifications
        if resume_data.get('certifications'):
            story.append(Paragraph('CERTIFICATIONS', heading_style))
            for cert in resume_data['certifications']:
                story.append(Paragraph(f"<b>{cert.get('name', '')}</b> - {cert.get('issuer', '')} ({cert.get('year', '')})", styles['Normal']))
        
        doc.build(story)
        return filepath
    
    def _generate_html_fallback(self, resume_data, template):
        """Generate HTML file as fallback"""
        html_content = self._create_html_content(resume_data, template)
        filename = self._generate_filename(resume_data.get('name', 'resume'), ext='html')
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return filepath
    
    def _create_html_content(self, resume_data, template):
        """Create HTML content for resume"""
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>{resume_data.get('name', 'Resume')}</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 40px;
                }}
                h1 {{
                    color: #1a1a1a;
                    font-size: 32px;
                    margin-bottom: 5px;
                    text-align: center;
                }}
                h2 {{
                    color: #2563eb;
                    font-size: 18px;
                    border-bottom: 2px solid #2563eb;
                    padding-bottom: 5px;
                    margin-top: 25px;
                }}
                .headline {{
                    text-align: center;
                    font-size: 16px;
                    color: #666;
                    margin-bottom: 10px;
                }}
                .contact {{
                    text-align: center;
                    font-size: 14px;
                    color: #666;
                    margin-bottom: 30px;
                }}
                .section {{
                    margin-bottom: 20px;
                }}
                .experience-item, .education-item {{
                    margin-bottom: 20px;
                }}
                .job-title {{
                    font-weight: bold;
                    font-size: 16px;
                }}
                .company {{
                    color: #666;
                    font-size: 14px;
                }}
                .duration {{
                    color: #888;
                    font-size: 13px;
                }}
                .skills {{
                    display: flex;
                    flex-wrap: wrap;
                    gap: 10px;
                }}
                .skill-tag {{
                    background: #e5e7eb;
                    padding: 5px 12px;
                    border-radius: 4px;
                    font-size: 13px;
                }}
            </style>
        </head>
        <body>
            <h1>{resume_data.get('name', '')}</h1>
            <div class="headline">{resume_data.get('headline', '')}</div>
            <div class="contact">
                {resume_data.get('contact', {}).get('location', '')} | 
                {resume_data.get('contact', {}).get('email', '')} | 
                {resume_data.get('contact', {}).get('linkedin', '')}
            </div>
            
            {self._render_summary(resume_data.get('summary', ''))}
            {self._render_experience(resume_data.get('experience', []))}
            {self._render_education(resume_data.get('education', []))}
            {self._render_skills(resume_data.get('skills', []))}
            {self._render_certifications(resume_data.get('certifications', []))}
        </body>
        </html>
        """
    
    def _render_summary(self, summary):
        if not summary:
            return ''
        return f"""
        <div class="section">
            <h2>PROFESSIONAL SUMMARY</h2>
            <p>{summary}</p>
        </div>
        """
    
    def _render_experience(self, experience_list):
        if not experience_list:
            return ''
        
        items = ''
        for exp in experience_list:
            items += f"""
            <div class="experience-item">
                <div class="job-title">{exp.get('title', '')}</div>
                <div class="company">{exp.get('company', '')}</div>
                <div class="duration">{exp.get('duration', '')} | {exp.get('location', '')}</div>
                <p>{exp.get('description', '')}</p>
            </div>
            """
        
        return f"""
        <div class="section">
            <h2>EXPERIENCE</h2>
            {items}
        </div>
        """
    
    def _render_education(self, education_list):
        if not education_list:
            return ''
        
        items = ''
        for edu in education_list:
            items += f"""
            <div class="education-item">
                <div class="job-title">{edu.get('degree', '')}</div>
                <div class="company">{edu.get('school', '')}</div>
                <div class="duration">{edu.get('year', '')}</div>
                {f"<p>{edu.get('description', '')}</p>" if edu.get('description') else ''}
            </div>
            """
        
        return f"""
        <div class="section">
            <h2>EDUCATION</h2>
            {items}
        </div>
        """
    
    def _render_skills(self, skills):
        if not skills:
            return ''
        
        if isinstance(skills, dict):
            items = ''
            for category, skill_list in skills.items():
                if skill_list:
                    items += f"<p><strong>{category.title()}:</strong> {', '.join(skill_list)}</p>"
            skills_html = items
        else:
            skills_html = '<div class="skills">' + ''.join([f'<span class="skill-tag">{skill}</span>' for skill in skills]) + '</div>'
        
        return f"""
        <div class="section">
            <h2>SKILLS</h2>
            {skills_html}
        </div>
        """
    
    def _render_certifications(self, certifications):
        if not certifications:
            return ''
        
        items = ''
        for cert in certifications:
            items += f"<p><strong>{cert.get('name', '')}</strong> - {cert.get('issuer', '')} ({cert.get('year', '')})</p>"
        
        return f"""
        <div class="section">
            <h2>CERTIFICATIONS</h2>
            {items}
        </div>
        """
    
    def _generate_filename(self, name, ext='pdf'):
        """Generate unique filename"""
        safe_name = ''.join(c if c.isalnum() else '_' for c in name)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return f"{safe_name}_{timestamp}.{ext}"
