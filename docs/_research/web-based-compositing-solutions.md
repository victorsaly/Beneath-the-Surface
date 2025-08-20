# Web-Based Photo Compositing Solutions Research

## 🎯 Objective
Find production-ready solutions for combining original user photos with skeleton imagery, preserving authentic facial appearance while achieving the "Beneath the Surface" campaign goals.

---

## 🌐 Web-Based Image Processing APIs

### 1. Remove.bg API + Custom Compositing
**Technology**: Background removal API + Canvas compositing
**Process**:
```javascript
// 1. Remove background from uploaded photo
const cleanFace = await removeBgAPI(userPhoto);

// 2. Detect face boundaries 
const faceBounds = await faceDetectionAPI(cleanFace);

// 3. Composite with high-quality skeleton
const result = await compositeImages(cleanFace, skeletonAsset, faceBounds);
```

**Advantages**:
- ✅ Preserves original facial features 100%
- ✅ Professional background removal
- ✅ Fast API processing
- ✅ No server storage required

**Implementation**: JavaScript frontend + API integration

### 2. Cloudinary Advanced Transformations
**Service**: Cloudinary's real-time image transformation
**Features**:
- Advanced overlays and compositing
- Face detection and smart cropping
- Dynamic image generation via URL parameters

**Example Process**:
```javascript
// Cloudinary transformation URL approach
const transformedImage = cloudinary.url('user-photo.jpg', {
  transformation: [
    {width: 1024, height: 1024, crop: 'fill'},
    {overlay: 'skeleton-asset', opacity: 50, x_offset: 512},
    {effect: 'face_detection', crop: 'fill'}
  ]
});
```

### 3. Fabric.js Client-Side Compositing
**Technology**: HTML5 Canvas manipulation library
**Process**: Entirely client-side image processing

```javascript
// Client-side compositing with Fabric.js
const canvas = new fabric.Canvas('canvas');

// Add user photo (left half)
fabric.Image.fromURL(userPhoto, (img) => {
  img.set({left: 0, top: 0, width: 512, height: 1024});
  canvas.add(img);
});

// Add skeleton overlay (right half)
fabric.Image.fromURL(skeletonAsset, (img) => {
  img.set({left: 512, top: 0, width: 512, height: 1024});
  canvas.add(img);
});
```

---

## 🎨 Existing Similar Projects & References

### 1. Medical Education Visualizations

#### "Bodies Revealed" Exhibition Techniques
- **Concept**: Showing anatomical structures alongside living appearance
- **Technique**: Side-by-side medical photography and anatomy
- **Reference**: Bodies exhibition educational materials
- **Application**: Adapt split-face methodology

#### Anatomy Learning Apps
- **Projects**: Complete Anatomy, Human Anatomy Atlas
- **Technique**: Interactive overlays of skin and skeletal systems
- **Reference**: Educational app store examples
- **Application**: User interaction patterns and visual techniques

### 2. Art & Social Commentary Projects

#### "Inside Out" Global Art Project by JR
- **Website**: jr-art.net/projects/inside-out
- **Concept**: Large-scale photo projects demonstrating human commonality
- **Technique**: Community photo participation
- **Relevance**: Participation-based anti-prejudice messaging

#### "Race and Faces" Photography Series
- **Artists**: Various photographers exploring racial equality
- **Technique**: Portrait + scientific overlay methodology
- **Reference**: Search "race equality photography projects"
- **Application**: Visual messaging strategies

#### "We Are All Human" Digital Campaigns
- **Platform**: Various social media campaigns
- **Technique**: Before/after, split-screen, overlay methods
- **Reference**: #WeAreAllHuman hashtag campaigns
- **Application**: Social media optimization

### 3. Technical Implementation Examples

#### Face Morphing Academic Research
- **Papers**: "Seamless Image Composition" (SIGGRAPH papers)
- **Technique**: Poisson blending, gradient domain compositing
- **Reference**: Academic computer vision papers
- **Application**: Professional blending algorithms

#### Medical Imaging Overlay Software
- **Software**: DICOM viewers, medical imaging tools
- **Technique**: Precise anatomical overlay methods
- **Reference**: Open-source medical imaging projects
- **Application**: Accurate anatomical alignment

---

## 🛠️ Recommended Production Implementation

### Phase 1: Rapid Prototype (Client-Side)
**Technology Stack**:
- **Face Detection**: Face-api.js (browser-based)
- **Image Processing**: Fabric.js or Konva.js
- **Background Removal**: Remove.bg API
- **Compositing**: Canvas API with custom blending

**Implementation**:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Beneath the Surface - Face Compositing</title>
    <script src="https://cdn.jsdelivr.net/npm/face-api.js@0.22.2/dist/face-api.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/fabric.js/4.6.0/fabric.min.js"></script>
</head>
<body>
    <input type="file" id="photoUpload" accept="image/*">
    <canvas id="compositeCanvas" width="1024" height="1024"></canvas>
    <button id="generateButton">Create Campaign Image</button>
    
    <script>
        // Face detection and compositing logic
        async function processPhoto(file) {
            // 1. Load and detect face
            const img = await faceapi.bufferToImage(file);
            const detections = await faceapi.detectAllFaces(img);
            
            // 2. Remove background via API
            const cleanImage = await removeBackground(file);
            
            // 3. Composite with skeleton
            const result = await createSplitFace(cleanImage, skeletonAsset);
            
            return result;
        }
    </script>
</body>
</html>
```

### Phase 2: Professional Quality (Hybrid)
**Backend**: Node.js + Sharp.js for server-side processing
**Frontend**: React/Vue for user interface
**APIs**: Remove.bg, Cloudinary, custom blending algorithms

### Phase 3: Advanced Features
- Real-time preview during upload
- Multiple skeleton style options
- Social sharing optimization
- Analytics and engagement tracking

---

## 📊 Comparison: AI Generation vs Photo Compositing

| Aspect | AI Generation (DALL-E) | Photo Compositing |
|--------|------------------------|-------------------|
| **Facial Authenticity** | ❌ AI interpretation | ✅ 100% original face |
| **Recognition Factor** | ⚠️ "Looks similar" | ✅ "That's exactly me!" |
| **Processing Speed** | ⚠️ 10-30 seconds | ✅ 2-5 seconds |
| **Quality Control** | ⚠️ Unpredictable results | ✅ Consistent quality |
| **Privacy** | ⚠️ Sends photo to OpenAI | ✅ Client-side processing |
| **Cost** | ⚠️ $0.040 per image | ✅ One-time development |
| **Campaign Impact** | ⚠️ Lower personal connection | ✅ Maximum personal impact |

---

## 🎯 Implementation Roadmap

### Week 1: Research & Asset Preparation
- [ ] Source high-quality anatomical skull illustrations
- [ ] Research professional medical illustration licensing
- [ ] Identify face detection library (Face-api.js vs MediaPipe)
- [ ] Setup development environment

### Week 2: Core Technology Proof-of-Concept
- [ ] Implement face detection and boundary detection
- [ ] Integrate Remove.bg API for background removal
- [ ] Create basic split-face compositing
- [ ] Test with multiple photo types

### Week 3: Quality Enhancement
- [ ] Implement Poisson blending for seamless composition
- [ ] Add lighting adjustment algorithms
- [ ] Optimize for different face angles and lighting
- [ ] Performance optimization

### Week 4: Web Interface Development
- [ ] Build React/Vue component for photo upload
- [ ] Implement real-time preview
- [ ] Add social sharing functionality
- [ ] User testing and feedback collection

### Week 5: Production Deployment
- [ ] Setup production hosting (Vercel/Netlify)
- [ ] Implement analytics and tracking
- [ ] Launch beta testing
- [ ] Partnership integration with Stand Up To Racism

---

## 💡 Key Success Factors

### Technical Excellence
- **Authentic Preservation**: Use 100% original face photo
- **Professional Quality**: Industry-standard compositing techniques
- **Fast Processing**: Under 5 seconds for complete generation
- **Cross-Platform**: Works on mobile and desktop browsers

### Campaign Effectiveness
- **Personal Recognition**: "That's definitely me!" factor
- **Message Clarity**: Clear "same foundation" demonstration
- **Social Shareability**: Optimized for social media platforms
- **Viral Potential**: Compelling enough to drive sharing

### User Experience
- **Simplicity**: One-click upload and generate
- **Privacy**: No server storage, client-side processing preferred
- **Accessibility**: Works for all demographics and photo types
- **Engagement**: Interactive and emotionally impactful

---

## 📚 Reference Materials & Inspiration

### Academic Papers
- "Poisson Image Editing" (Pérez et al., 2003)
- "Seamless Image Composition Using OpenCV" 
- "Face Detection and Recognition in Computer Vision"

### Technical Documentation
- Face-api.js documentation and examples
- Remove.bg API integration guides
- Canvas API advanced techniques
- Fabric.js compositing tutorials

### Social Impact References
- Stand Up To Racism campaign materials
- Anti-racism visual campaign case studies
- Social media campaign effectiveness research
- Community engagement strategies

---

*This approach shifts from AI interpretation to authentic photo preservation, maximizing personal connection and campaign effectiveness while maintaining technical feasibility and professional quality standards.*
