# Face-Skeleton AI Image Generation Setup

## Overview
AI image generation system for "Beneath the Surface" anti-racism campaign using DALL-E to create face-skeleton transformation images.

## Prerequisites

### Required API Keys
- OpenAI API key with DALL-E access
- Azure OpenAI endpoint (optional alternative)

### Environment Setup
```bash
# Install Python dependencies
pip install openai python-dotenv pillow requests

# Set up environment variables
cp scripts/.env.example scripts/.env
# Edit .env with your API keys
```

### Directory Structure
```
docs/ai-image-prompts/
├── setup-guide.md              # This file
├── default-prompt-template.md  # Base prompt templates
├── style-guide.md             # Visual style guidelines
├── usage-guide.md             # How to use the scripts
├── face-skeleton-prompts/     # Campaign-specific prompts
├── scripts/                   # Generation scripts
│   ├── generate-face-skeleton.py
│   ├── test-prompts.py
│   ├── .env.example
│   └── requirements.txt
└── output/                    # Generated images
    ├── phase1-enhanced/
    ├── phase2-skeleton/
    └── phase3-combined/
```

## Quick Start

### 1. Environment Configuration
```bash
cd docs/ai-image-prompts/scripts
cp .env.example .env
```

Edit `.env` file:
```env
OPENAI_API_KEY=your_openai_api_key_here
AZURE_OPENAI_ENDPOINT=your_azure_endpoint_here  # Optional
AZURE_OPENAI_KEY=your_azure_key_here           # Optional
```

### 2. Test Basic Generation
```bash
# Test Phase 1: Enhanced portrait
python test-prompts.py --phase 1 --test

# Test Phase 2: Skeleton generation  
python test-prompts.py --phase 2 --test

# Test Phase 3: Combined face-skeleton
python test-prompts.py --phase 3 --test
```

### 3. Generate Campaign Images
```bash
# Generate full 3-phase workflow
python generate-face-skeleton.py --input faces/Image.jpeg --output-dir output/

# Generate specific phase only
python generate-face-skeleton.py --phase 2 --prompt "custom prompt here"
```

## Configuration Options

### Image Quality Settings
```python
# In scripts/config.py
IMAGE_SETTINGS = {
    "size": "1024x1024",     # DALL-E image size
    "quality": "hd",         # Standard or HD quality
    "style": "natural",      # Natural or vivid style
    "n": 1,                  # Number of images to generate
    "response_format": "url" # URL or b64_json
}
```

### Prompt Customization
```python
# In scripts/prompt_templates.py
PHASE_TEMPLATES = {
    "phase1": "Professional portrait of {description} on black background...",
    "phase2": "Medical skull diagram {specifications}...", 
    "phase3": "Split-face composition {combination_specs}..."
}
```

## API Rate Limits & Costs

### OpenAI DALL-E Pricing (as of 2025)
- DALL-E 3 HD (1024×1024): $0.080 per image
- DALL-E 3 Standard (1024×1024): $0.040 per image
- Rate limit: 5 requests per minute (free tier)

### Cost Estimation for Campaign
```
Phase 1 + 2 + 3 = 3 images per user
Cost per user (HD): $0.24
Cost per user (Standard): $0.12

For 1000 users: $120-240
For 10000 users: $1200-2400
```

## Troubleshooting

### Common Issues
1. **API Key Invalid**: Check .env file and OpenAI account
2. **Rate Limit Exceeded**: Add delays between requests
3. **Content Policy Violation**: Review and modify prompts
4. **Poor Image Quality**: Adjust prompt specificity

### Error Handling
```python
# Retry logic for failed generations
for attempt in range(3):
    try:
        response = client.images.generate(...)
        break
    except Exception as e:
        if attempt == 2:
            raise e
        time.sleep(2 ** attempt)  # Exponential backoff
```

## Testing Strategies

### Prompt A/B Testing
```bash
# Test different prompt variations
python test-prompts.py --compare phase1_v1.md phase1_v2.md

# Batch test multiple demographics
python test-prompts.py --demographics young,elderly,diverse
```

### Quality Validation
```bash
# Validate generated images meet standards
python validate-output.py --input output/ --check-quality

# Check anatomical accuracy
python validate-output.py --check-anatomy --medical-standards
```

## Integration with Campaign

### Automated Pipeline
```bash
# Full automated processing
./scripts/process-campaign-images.sh

# Monitor generation queue
python scripts/monitor-generation.py --watch
```

### Output Management
```bash
# Organize by processing phase
mkdir -p output/{phase1-enhanced,phase2-skeleton,phase3-combined}

# Clean up failed generations
python scripts/cleanup-failed.py --remove-incomplete
```

---

## Next Steps

1. **Test Setup**: Run test-prompts.py to verify configuration
2. **Refine Prompts**: Adjust templates based on initial results  
3. **Scale Testing**: Generate samples across diverse demographics
4. **Quality Review**: Validate anatomical accuracy and respectful representation
5. **Integration**: Connect to .NET Core 8 backend API
