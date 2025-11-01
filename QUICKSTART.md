# Quick Start Guide - AI Resume Maker

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```bash
# Option A: Automated setup (recommended)
./setup_resume_maker.sh

# Option B: Manual setup
pip install -r requirements.txt
python3 manage.py makemigrations
python3 manage.py migrate
mkdir -p media/resumes
```

### Step 2: Run the Server

```bash
python3 manage.py runserver
```

### Step 3: Access the Application

Open your browser and go to:
- **Resume Maker**: http://127.0.0.1:8000/resume/
- **Admin Panel**: http://127.0.0.1:8000/admin/

---

## 📝 How to Use

### Generate a Resume

1. **Enter LinkedIn URL**
   - Go to http://127.0.0.1:8000/resume/
   - Paste your LinkedIn profile URL (e.g., `https://www.linkedin.com/in/yourname`)

2. **Choose Template**
   - Select from 4 professional templates:
     - Modern (recommended for tech)
     - Classic (traditional corporate)
     - Minimal (clean and simple)
     - Professional (executive style)

3. **Generate**
   - Click "Generate Resume with AI"
   - Wait a few seconds for processing

4. **Download**
   - Preview your resume
   - Click "Download PDF" to save

---

## 🎨 Features

✅ **AI-Powered Content Generation**
- Automatically extracts data from LinkedIn
- Optimizes content for ATS systems
- Generates professional summaries

✅ **Multiple Templates**
- 4 professionally designed layouts
- Customizable styles
- Print-ready formats

✅ **PDF Export**
- High-quality PDF generation
- Professional formatting
- Ready to send to employers

✅ **Modern UI**
- Beautiful, responsive design
- Built with Tailwind CSS
- Mobile-friendly

---

## 🔧 Configuration (Optional)

### Enable AI Enhancement

For better resume generation with OpenAI:

```bash
export OPENAI_API_KEY='your-api-key-here'
```

**Note**: The app works perfectly without an API key using intelligent mock data.

### Create Admin Account

To access the admin panel:

```bash
python3 manage.py createsuperuser
```

Follow the prompts to create your admin account.

---

## 📱 Usage Examples

### Example 1: Basic Resume Generation

```
1. URL: https://www.linkedin.com/in/johndoe
2. Template: Modern
3. Click: Generate Resume with AI
4. Result: Professional resume in seconds!
```

### Example 2: Multiple Templates

Generate the same resume with different templates:
- Try "Modern" for tech jobs
- Try "Classic" for corporate roles
- Try "Minimal" for creative positions
- Try "Professional" for executive roles

---

## 🐛 Troubleshooting

### Issue: Django not found
```bash
pip install Django
```

### Issue: PDF generation fails
Install system dependencies:

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-dev libcairo2 libpango-1.0-0
```

**macOS:**
```bash
brew install cairo pango
```

### Issue: Port already in use
```bash
python3 manage.py runserver 8001
```

---

## 📚 Project Structure

```
resume_maker/
├── models.py              # Database models
├── views.py               # Controllers
├── linkedin_scraper.py    # Data extraction
├── ai_resume_generator.py # AI content generation
├── pdf_generator.py       # PDF creation
└── templates/             # HTML templates
```

---

## 🎯 Tips for Best Results

1. **Use Complete LinkedIn Profiles**
   - More data = better resumes
   - Include experience, education, skills

2. **Choose the Right Template**
   - Tech/Creative: Modern or Minimal
   - Corporate: Classic or Professional
   - Executive: Professional

3. **Review Before Downloading**
   - Check all sections
   - Verify information accuracy
   - Ensure proper formatting

4. **Customize After Download**
   - Edit PDF if needed
   - Add personal touches
   - Tailor for specific jobs

---

## 🚀 Next Steps

- Generate your first resume
- Try different templates
- Explore the admin panel
- Check out the full documentation in RESUME_MAKER_README.md

---

## 💡 Need Help?

- Read the full documentation: `RESUME_MAKER_README.md`
- Check the Django admin panel for data management
- Review the code for customization options

---

**Happy Resume Building! 🎉**
