# Test the complete campaign pipeline with the uploaded photo

Now you can test the full "Beneath the Surface" campaign generation:

## 🧪 Test Your Photo
```bash
cd /Users/victorsaly/Documents/StormDev/FaceCampaign/docs/ai-image-prompts/scripts
source venv/bin/activate

# Save your uploaded photo as test-photo.jpg in the input-photos folder
# Then run the complete analysis and generation:
python analyze-and-generate.py --input ../input-photos/test-photo.jpg
```

## 📁 Expected Output Structure
```
docs/ai-image-prompts/faces/{unique-guid}/
├── source/
│   └── original.jpg              # Your uploaded photo
├── generated/
│   ├── phase1_enhanced.png       # AI-enhanced portrait
│   ├── phase2_skeleton.png       # Anatomical skull
│   └── phase3_combined.png       # Face-skeleton overlay
├── metadata/
│   ├── phase1_enhanced_metadata.json
│   ├── phase2_skeleton_metadata.json
│   └── phase3_combined_metadata.json
├── session_summary.json          # Complete analysis data
└── REVIEW.md                     # Human-readable summary
```

## 🎯 What the Script Does

### 1. **Demographic Analysis** (GPT-4V)
- Analyzes your uploaded photo
- Determines age group, ethnicity, facial structure
- Respects privacy with clinical, respectful analysis

### 2. **Smart Prompt Generation**
- Creates personalized prompts based on your features
- Ensures generated images match your demographic characteristics
- Maintains campaign messaging consistency

### 3. **Three-Phase Generation**
- **Phase 1**: Enhanced portrait matching your features
- **Phase 2**: Anatomical skull diagram
- **Phase 3**: Combined face-skeleton showing human equality

### 4. **Organized Output**
- Unique GUID folder for each generation session
- All source materials preserved
- Complete metadata for review and research

## 🎨 Campaign Impact
This creates personalized "Beneath the Surface" images that demonstrate:
- **"Different faces, same foundation"**
- Human equality through anatomical similarity
- Powerful visual anti-racism messaging
- Shareable campaign content

Ready to process your photo and create your personalized campaign images!
