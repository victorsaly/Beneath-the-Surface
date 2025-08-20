# 🎭 Quick Start Guide - "Beneath the Surface" Campaign

## Choose Your Compositor Level

### 🥉 **Basic Compositor** - `simplified-photo-compositor.py`
**Best for**: Reliable, fast processing with standard quality
```bash
python simplified-photo-compositor.py photo.jpg skeleton.png
```

**Features:**
- ✅ 100% authentic face preservation
- ✅ Standard OpenCV face detection
- ✅ Basic blending with configurable parameters
- ✅ Campaign metadata generation
- ⚡ Fast processing

---

### 🥈 **Enhanced Compositor** - `enhanced-photo-compositor.py`
**Best for**: Professional quality with advanced features
```bash
python enhanced-photo-compositor.py photo.jpg skeleton.png
```

**Enhanced Features:**
- ✅ Multi-method face detection (frontal + profile)
- ✅ Professional background removal with edge refinement
- ✅ Premium skeleton processing with contrast enhancement
- ✅ Face-aware compositing with intelligent positioning
- ✅ Advanced gradient blending
- ✅ Premium watermarking with smart positioning
- 🎨 Professional quality output

---

### 🥇 **Professional Compositor** - `professional-photo-compositor.py`
**Best for**: Maximum quality with 468-point facial landmarks
```bash
# Requires additional setup:
pip install face_recognition
python professional-photo-compositor.py photo.jpg skeleton.png
```

**Professional Features:**
- ✅ 468 facial landmark detection
- ✅ Precise face boundary extraction
- ✅ Advanced anatomical alignment
- ✅ Professional asset management
- 🔬 Research-grade precision

---

## 🚀 Quick Examples

### Standard Campaign Image
```bash
python enhanced-photo-compositor.py my_photo.jpg skeleton.png
```

### Artistic Style (40% face, 60% skeleton)
```bash
python enhanced-photo-compositor.py my_photo.jpg skeleton.png --split 0.4 --opacity 0.7
```

### Bold Statement (60% face, 40% skeleton)
```bash
python enhanced-photo-compositor.py my_photo.jpg skeleton.png --split 0.6 --opacity 0.9 --blend 30
```

### Test All Variations
```bash
python demo_variations.py        # Creates multiple style demos
python comparison_demo.py        # Compares all compositor levels
```

---

## 📁 File Structure After Setup

```
FaceCampaign/
├── 🥉 simplified-photo-compositor.py     # Basic reliable processing
├── 🥈 enhanced-photo-compositor.py       # Professional features  
├── 🥇 professional-photo-compositor.py   # Maximum quality
├── 🧪 test_compositor.py                 # System validation
├── 🎨 demo_variations.py                 # Style showcase
├── 📊 comparison_demo.py                 # Level comparison
├── 📁 test_images/
│   ├── 📁 input/          # Your photos go here
│   ├── 📁 skeleton/       # Skeleton overlays
│   └── 📁 output/         # Generated campaign images
└── 📁 photo-compositing-env/  # Python environment
```

---

## 🎯 Campaign Message

**"Different faces, same foundation"**

Every generated image includes:
- ✅ Campaign branding and messaging
- ✅ Partner organization link (Stand Up To Racism)
- ✅ Complete metadata for tracking and analytics
- ✅ Social media ready format

---

## 🌟 Success Guarantee

✅ **100% Authentic Face Preservation** - Your original face is never altered by AI  
✅ **Professional Quality Output** - Campaign-ready images  
✅ **Multiple Style Options** - Find the perfect look for your message  
✅ **Complete Documentation** - Everything you need to get started  
✅ **Ready for Web** - Prepared for online platform integration  

---

**Ready to Take Part?** Choose your compositor level and create your "Beneath the Surface" image today! 🎭✨
