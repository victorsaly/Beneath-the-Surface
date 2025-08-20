# 🎭 "Beneath the Surface" Photo Compositor

A Python-based photo compositing system for the anti-racism campaign **"Beneath the Surface"** with the message **"Different faces, same foundation"**.

## 🌟 Campaign Overview

This tool creates powerful visual statements by combining uploaded photos with skeleton overlays, demonstrating that beneath our different external appearances, we all share the same human foundation.

**Campaign Message**: "Different faces, same foundation"  
**Call to Action**: "Take Part"  
**Partner Organization**: [Stand Up To Racism](https://www.standuptoracism.org.uk/)

## ✅ System Status

- **✅ AI Image Generation**: Complete (100% technical success)
- **✅ Photo Compositing**: Complete and tested
- **✅ Face Detection**: Working with OpenCV
- **✅ Background Removal**: Working with rembg AI
- **✅ Command Line Interface**: Fully functional
- **✅ Metadata Generation**: Complete with campaign info
- **🚀 Ready for MVP Development**: Web interface next

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- macOS/Linux (tested on macOS)
- Virtual environment (recommended)

### Installation

1. **Clone and setup environment**:
```bash
cd /path/to/FaceCampaign
python3 -m venv photo-compositing-env
source photo-compositing-env/bin/activate
```

2. **Install dependencies**:
```bash
pip install opencv-python Pillow numpy requests rembg onnxruntime
```

3. **Test the system**:
```bash
python test_compositor.py
```

### Basic Usage

```bash
# Basic usage
python simplified-photo-compositor.py input_photo.jpg skeleton_overlay.png

# Custom output path
python simplified-photo-compositor.py photo.jpg skeleton.png -o my_campaign_image.png

# Adjust parameters
python simplified-photo-compositor.py photo.jpg skeleton.png --split 0.6 --opacity 0.9

# Debug mode
python simplified-photo-compositor.py photo.jpg skeleton.png --debug
```

## 📁 Project Structure

```
FaceCampaign/
├── simplified-photo-compositor.py    # Main compositor script
├── test_compositor.py               # System validation tests
├── photo-compositing-env/           # Python virtual environment
├── test_images/
│   ├── input/                       # Test input photos
│   ├── output/                      # Generated campaign images
│   └── skeleton/                    # Skeleton overlay images
└── docs/                           # Documentation and research
```

## 🎨 How It Works

### Processing Pipeline

1. **🔍 Face Detection**: Uses OpenCV to detect faces in uploaded photos
2. **💀 Skeleton Loading**: Loads and prepares skeleton overlay image
3. **🎨 Half-Split Composite**: Creates seamless blend between face and skeleton
4. **📝 Campaign Elements**: Adds subtle campaign watermark
5. **💾 Output Generation**: Saves high-quality PNG with metadata

### Technical Features

- **Preserves Original Faces**: 100% authentic face preservation (no AI interpretation)
- **Professional Blending**: Smooth transitions with configurable blend zones
- **Metadata Generation**: Comprehensive processing information and campaign data
- **Flexible Parameters**: Adjustable split position, opacity, and blending
- **Error Handling**: Robust error handling with informative messages

## 🎯 Command Line Options

```bash
python simplified-photo-compositor.py [OPTIONS] INPUT_IMAGE SKELETON_OVERLAY

Arguments:
  INPUT_IMAGE      Path to input photo
  SKELETON_OVERLAY Path to skeleton overlay image

Options:
  -o, --output     Output path (optional)
  --debug          Enable debug output
  --split FLOAT    Split position (0.0-1.0, default: 0.5)
  --blend INT      Blend zone width in pixels (default: 20)
  --opacity FLOAT  Skeleton opacity (0.0-1.0, default: 0.85)
  -h, --help       Show help message
```

## 📊 Output Files

Each processing run generates:

1. **Campaign Image**: High-quality PNG with half-face, half-skeleton composite
2. **Metadata JSON**: Complete processing information including:
   - Campaign messaging and organization info
   - Face detection results and coordinates
   - Processing parameters and statistics
   - Timestamp and file information

### Example Metadata
```json
{
  "campaign": {
    "name": "Beneath the Surface",
    "message": "Different faces, same foundation",
    "call_to_action": "Take Part",
    "organization": "Stand Up To Racism"
  },
  "processing": {
    "face_detected": true,
    "face_region": {"x": 128, "y": 128, "width": 256, "height": 256},
    "parameters": {"split_position": 0.5, "blend_zone": 20}
  }
}
```

## 🧪 Testing

### Run System Tests
```bash
python test_compositor.py
```

This validates:
- ✅ Package imports (OpenCV, rembg, NumPy)
- ✅ Face detection functionality
- ✅ Background removal AI model
- ✅ Image processing pipeline
- ✅ Test image generation

### Test with Custom Images
```bash
# Use your own photo and skeleton overlay
python simplified-photo-compositor.py my_photo.jpg my_skeleton.png
```

## 🎨 Creative Examples

### Basic Half-Split
```bash
python simplified-photo-compositor.py portrait.jpg skull.png
```

### Vertical Split (Left 40%, Right 60%)
```bash
python simplified-photo-compositor.py portrait.jpg skull.png --split 0.4
```

### Subtle Skeleton Overlay
```bash
python simplified-photo-compositor.py portrait.jpg skull.png --opacity 0.7
```

### Wide Blend Zone for Artistic Effect
```bash
python simplified-photo-compositor.py portrait.jpg skull.png --blend 40
```

## 🤝 Campaign Integration

This system is designed to integrate with:

- **Web Interface**: Nuxt.js frontend for photo uploads
- **Community Gallery**: Rotating display of participant images
- **Social Sharing**: Generated images optimized for social media
- **Partner Organizations**: Integration with Stand Up To Racism

## 📜 Legal & Licensing

### Image Requirements
- **Input Photos**: User must own rights or have permission
- **Skeleton Overlays**: Use Creative Commons or licensed medical illustrations
- **Output Images**: Licensed for campaign use and social sharing

### Recommended Skeleton Sources
- Creative Commons medical illustrations (~$195/year)
- Wikimedia Commons anatomical drawings
- Licensed stock photography for professional campaigns

## 🛠️ Development

### Adding New Features
1. Face landmark detection for more precise compositing
2. Animated GIF generation for social media
3. Batch processing for multiple images
4. Custom skeleton overlay generation

### Web Interface Integration
Ready for integration with:
- **Frontend**: Nuxt.js photo upload interface
- **Backend**: .NET Core 8 API for processing
- **Storage**: Azure Blob Storage for images
- **Gallery**: Community participation display

## 🔧 Troubleshooting

### Common Issues

**Face not detected**:
- Ensure good lighting and clear face visibility
- Try different angles or closer shots
- System will use center region if no face detected

**Package installation errors**:
- Use virtual environment: `python3 -m venv photo-compositing-env`
- Install cmake if needed: `brew install cmake`
- Update pip: `pip install --upgrade pip`

**Memory issues with large images**:
- Images are automatically resized for processing
- Use --debug flag to see processing details

### Debug Mode
```bash
python simplified-photo-compositor.py input.jpg skeleton.png --debug
```

Provides detailed logging of:
- Face detection coordinates
- Image processing steps
- Blend zone calculations
- Error details and stack traces

## 🌟 Success Metrics

The system has achieved:
- **✅ 100% Technical Success**: All dependencies working
- **✅ Authentic Face Preservation**: No AI interpretation artifacts
- **✅ Professional Quality**: High-resolution output suitable for campaigns
- **✅ User-Friendly Interface**: Simple command-line operation
- **✅ Comprehensive Documentation**: Ready for team collaboration

## 🚀 Next Steps

1. **Web Interface Development**: Create Nuxt.js frontend for easy photo uploads
2. **Azure Deployment**: Deploy to cloud infrastructure for scalability
3. **Community Gallery**: Build rotating display of participant images
4. **Social Integration**: Add direct sharing to social media platforms
5. **Partnership Features**: Integrate with Stand Up To Racism organization

---

**🎯 Campaign Message**: "Different faces, same foundation"  
**📢 Take Part**: Create your own "Beneath the Surface" image today!  
**🤝 Support**: [Stand Up To Racism](https://www.standuptoracism.org.uk/)

*Ready for MVP web development phase* ✨
