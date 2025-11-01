# AI-Powered LinkedIn Resume Maker

An intelligent Django application that transforms LinkedIn profiles into professional, ATS-friendly resumes using AI technology.

## Features

- 🚀 **Lightning Fast**: Generate professional resumes in seconds
- 🤖 **AI-Powered**: Advanced AI optimizes content for maximum impact
- 🎨 **Multiple Templates**: Choose from 4 professionally designed templates
  - Modern: Clean and contemporary design
  - Classic: Traditional professional layout
  - Minimal: Simple and elegant
  - Professional: Corporate-style format
- 📄 **PDF Export**: Download resumes as high-quality PDF files
- 🔄 **LinkedIn Integration**: Extract data directly from LinkedIn profiles
- 📱 **Responsive Design**: Beautiful UI built with Tailwind CSS

## Installation

### Prerequisites

- Python 3.7+
- pip
- Virtual environment (recommended)

### Setup Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Migrations**
   ```bash
   python3 manage.py makemigrations
   python3 manage.py migrate
   ```

3. **Create Superuser (Optional)**
   ```bash
   python3 manage.py createsuperuser
   ```

4. **Create Media Directory**
   ```bash
   mkdir -p media/resumes
   ```

5. **Run Development Server**
   ```bash
   python3 manage.py runserver
   ```

6. **Access the Application**
   - Main App: http://127.0.0.1:8000/
   - Resume Maker: http://127.0.0.1:8000/resume/
   - Admin Panel: http://127.0.0.1:8000/admin/

## Configuration

### OpenAI API (Optional)

For enhanced AI-powered resume generation, set your OpenAI API key:

```bash
export OPENAI_API_KEY='your-api-key-here'
```

**Note**: The application works without an API key using intelligent mock data generation.

### Environment Variables

- `OPENAI_API_KEY`: OpenAI API key for AI resume generation (optional)
- `DEBUG`: Set to `False` in production
- `SECRET_KEY`: Django secret key (change in production)

## Usage

### Basic Workflow

1. **Enter LinkedIn URL**: Paste your LinkedIn profile URL
2. **Choose Template**: Select from 4 professional templates
3. **Generate**: Click "Generate Resume with AI"
4. **Preview**: Review your generated resume
5. **Download**: Download as PDF

### LinkedIn URL Format

The application accepts LinkedIn profile URLs in these formats:
- `https://www.linkedin.com/in/username`
- `https://linkedin.com/in/username`
- `www.linkedin.com/in/username`

### Template Options

- **Modern**: Best for tech and creative industries
- **Classic**: Ideal for traditional corporate roles
- **Minimal**: Perfect for minimalist professionals
- **Professional**: Suited for executive positions

## Project Structure

```
resume_maker/
├── models.py              # Database models (LinkedInProfile, Resume)
├── views.py               # View controllers
├── urls.py                # URL routing
├── linkedin_scraper.py    # LinkedIn data extraction
├── ai_resume_generator.py # AI-powered content generation
├── pdf_generator.py       # PDF creation utilities
├── templates/
│   └── resume_maker/
│       ├── base.html      # Base template
│       ├── index.html     # Main landing page
│       ├── resume_detail.html  # Resume preview
│       └── templates.html # Template selection
└── static/
    └── resume_maker/
        └── css/
```

## Features in Detail

### LinkedIn Data Extraction

The scraper extracts:
- Name and headline
- Professional summary
- Work experience
- Education
- Skills
- Certifications
- Languages

### AI Resume Generation

The AI generator:
- Analyzes LinkedIn profile data
- Optimizes content for ATS systems
- Generates compelling professional summaries
- Enhances experience descriptions
- Organizes skills by category
- Formats content professionally

### PDF Generation

Multiple PDF generation methods:
1. **WeasyPrint** (preferred): Full HTML/CSS support
2. **ReportLab** (fallback): Programmatic PDF creation
3. **HTML** (fallback): HTML file if PDF libraries unavailable

## API Endpoints

- `GET /resume/` - Main landing page
- `POST /resume/generate/` - Generate resume from LinkedIn URL
- `GET /resume/resume/<id>/` - View resume details
- `GET /resume/resume/<id>/download/` - Download resume PDF
- `POST /resume/preview/` - Preview resume without saving
- `GET /resume/templates/` - View available templates

## Database Models

### LinkedInProfile
- `profile_url`: LinkedIn profile URL
- `profile_data`: JSON field storing extracted data
- `created_at`: Timestamp
- `updated_at`: Timestamp

### Resume
- `linkedin_profile`: Foreign key to LinkedInProfile
- `template`: Selected template style
- `resume_content`: JSON field storing generated content
- `pdf_file`: Path to generated PDF
- `created_at`: Timestamp

## Troubleshooting

### Common Issues

1. **Django not found**
   ```bash
   pip install Django
   ```

2. **PDF generation fails**
   - Install system dependencies for WeasyPrint:
     ```bash
     # Ubuntu/Debian
     sudo apt-get install python3-dev python3-pip python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info
     
     # macOS
     brew install cairo pango gdk-pixbuf libffi
     ```

3. **LinkedIn scraping issues**
   - The current implementation uses mock data for demonstration
   - For production, implement proper LinkedIn API integration or web scraping with authentication

## Future Enhancements

- [ ] Real LinkedIn API integration
- [ ] More resume templates
- [ ] Custom color schemes
- [ ] Resume editing interface
- [ ] Multiple language support
- [ ] Cover letter generation
- [ ] Resume analytics and scoring
- [ ] Export to Word format
- [ ] Email delivery
- [ ] User accounts and history

## Security Notes

- Never commit API keys to version control
- Use environment variables for sensitive data
- Change `SECRET_KEY` in production
- Set `DEBUG = False` in production
- Configure proper `ALLOWED_HOSTS` in production
- Use HTTPS in production

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or contributions, please open an issue on the project repository.

## Credits

- Built with Django
- UI powered by Tailwind CSS
- AI capabilities via OpenAI (optional)
- PDF generation with ReportLab/WeasyPrint
