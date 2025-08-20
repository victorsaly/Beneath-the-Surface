# 🎭 Face-Skeleton AI Image Generation System

This system generates images for the "Beneath the Surface" anti-racism campaign, creating face-skeleton overlay images that demonstrate human equality through anatomical similarity.

## 🚀 Quick Start

### 1. Environment Setup
```bash
# Navigate to scripts directory
cd docs/ai-image-prompts/scripts

# Activate virtual environment
source venv/bin/activate

# Verify setup
python verify-setup.py
```

### 2. Configure API Access
```bash
# Copy environment template
cp .env.example .env

# Edit .env file and add your OpenAI API key
# OPENAI_API_KEY=your_actual_api_key_here
```

### 3. Test Image Generation
```bash
# Run basic prompt tests
python test-prompts.py

# Generate specific demographic variations
python generate-face-skeleton.py --demographic "young_adult_female" --ethnicity "diverse"

# Full test suite
python -m pytest
```

## 📁 Directory Structure

```
docs/ai-image-prompts/
├── scripts/
│   ├── venv/                    # Python virtual environment
│   ├── generate-face-skeleton.py # Main generation script
│   ├── test-prompts.py          # Testing script
│   ├── verify-setup.py          # Setup verification
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example            # Environment template
│   └── .gitignore              # Git ignore rules
├── output/                     # Generated images
├── test-results/              # Test outputs
├── prompt-templates/          # DALL-E prompt templates
└── README.md                  # This file
```

## 🔧 Configuration Options

### Environment Variables (.env)
- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `DEFAULT_IMAGE_SIZE` - Image dimensions (default: 1024x1024)
- `DEFAULT_IMAGE_QUALITY` - Quality setting (standard/hd)
- `OUTPUT_DIRECTORY` - Where to save images

### Generation Parameters
- **Demographics**: age ranges, gender presentation
- **Ethnicity**: diverse representation categories
- **Style**: artistic interpretation levels
- **Quality**: resolution and detail settings

## 🎯 Image Generation Process

### 3-Phase Workflow
1. **Enhanced Portrait**: High-quality face generation
2. **Skeleton Structure**: Anatomical overlay creation  
3. **Combined Image**: Half-face, half-skeleton composition

### Quality Validation
- Automatic content moderation
- Demographic representation checking
- Technical quality assessment
- Campaign message alignment

## 🧪 Testing

### Verification Checks
```bash
python verify-setup.py
```
Validates:
- Python environment
- Package installation
- File structure
- API connectivity

### Prompt Testing
```bash
python test-prompts.py
```
Tests:
- Basic generation functionality
- Demographic variations
- Error handling
- Output quality

### Unit Tests
```bash
python -m pytest
```
Comprehensive testing suite for all components.

## 📊 Output Analysis

### Generated Files
- **Images**: High-resolution PNG files
- **Metadata**: Generation parameters and timestamps
- **Logs**: Detailed process information
- **Analytics**: Quality and representation metrics

### Quality Metrics
- Technical quality scores
- Demographic representation balance
- Campaign message effectiveness
- User engagement potential

## 🔒 Privacy & Safety

### Content Moderation
- Automatic inappropriate content detection
- Demographic bias checking
- Quality validation
- Safe content guarantee

### Data Handling
- No personal data storage
- Generated images only
- Secure API communication
- GDPR compliance ready

## 🎨 Campaign Integration

### "Beneath the Surface" Messaging
- Visual demonstration of human equality
- Anatomical similarity emphasis
- Anti-racism education focus
- Community participation encouragement

### Social Media Ready
- Optimized dimensions for platforms
- Shareable format generation
- Hashtag integration
- Viral potential optimization

## 🚧 Development Status

### ✅ Completed
- Basic generation infrastructure
- 3-phase workflow implementation
- Quality validation system
- Testing framework
- Documentation

### 🔄 In Progress
- API key configuration
- First test generation
- Quality optimization
- Performance tuning

### 📋 Planned
- Web app integration
- Real-time generation
- Gallery management
- Analytics dashboard

## 🤝 Contributing

This is part of the "Beneath the Surface" anti-racism campaign in partnership with Stand Up To Racism. All contributions should align with anti-racism values and educational objectives.

### Development Guidelines
- Safety-first approach
- Inclusive representation
- Quality over quantity
- Educational focus

## 📞 Support

For technical issues or questions about the campaign:
1. Check the verification script output
2. Review the logs in `../output/`
3. Consult the campaign documentation
4. Follow the systematic approach in copilot instructions

---

🎯 **Campaign Goal**: Create compelling visual content that demonstrates human equality through anatomical similarity, supporting anti-racism education and community engagement.

✨ **Next Step**: Configure your `.env` file and run `python test-prompts.py` to generate your first campaign images!
