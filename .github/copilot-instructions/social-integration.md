# Social Integration & Sharing Specifications

Purpose: Technical requirements for GIF generation, social media sharing, and viral campaign distribution for the "Beneath the Surface" anti-racism campaign.

## 🎯 GIF Content & Generation

### Primary GIF Content: Face-to-Face Rotation
- **User's Image**: Start with user's skeleton overlay (half face, half skeleton)
- **Rotation Effect**: Smoothly rotate to show another participant with different skin tone
- **Message Reinforcement**: Demonstrate "Different faces, same foundation" concept
- **Duration**: 3-4 second loop showing transformation between two faces
- **Quality**: High-resolution, optimized for social media platforms

### Text Overlay Integration
- **Campaign Message**: "Different faces, same foundation"
- **Call to Action**: "Take Part" with website link
- **Hashtag Integration**: #BeneathTheSurface #TakePart #StandUpToRacism
- **Customizable Elements**: User can add personal message overlay
- **Typography**: Campaign-consistent fonts with high contrast

### Animation Sequence
1. **Opening Frame**: User's skeleton overlay image (2 seconds)
2. **Transition Effect**: Smooth morph/fade to second participant (0.5 seconds)
3. **Second Frame**: Different skin tone participant's skeleton overlay (2 seconds)
4. **Text Overlay**: Campaign message appears/fades (throughout)
5. **Loop**: Seamless return to user's image

## 📱 Platform Optimization

### Multi-Platform Support
- **Instagram**: Square (1:1) and Story (9:16) formats
- **Twitter/X**: Horizontal (16:9) and square (1:1) formats  
- **TikTok**: Vertical (9:16) format optimized for mobile
- **Facebook**: Multiple formats (square, horizontal, story)
- **LinkedIn**: Professional horizontal (16:9) format
- **WhatsApp**: Optimized for messaging (square preferred)

### Format Specifications
- **File Size**: Under 8MB for all platforms (optimized per platform limits)
- **Duration**: 3-4 seconds with seamless looping
- **Resolution**: Platform-specific optimization (1080p base)
- **Compression**: Balanced quality vs. file size for fast sharing

### Platform-Specific Features
- **Instagram**: Story templates with swipe-up functionality
- **TikTok**: Vertical format with trending hashtag integration
- **LinkedIn**: Professional messaging with diversity/inclusion focus
- **Twitter**: Thread-friendly with anti-racism conversation starters
- **Facebook**: Shareable with community group targeting

## 🎨 Customization Options

### Text Overlay Customization
- **Personal Message**: User can add custom text (character limit: 50)
- **Font Selection**: 3-4 campaign-approved fonts
- **Color Options**: High-contrast colors matching campaign palette
- **Positioning**: Multiple text placement options
- **Language Support**: Multi-language campaign messages

### Hashtag Management
- **Required Tags**: #BeneathTheSurface #TakePart automatically included
- **Optional Tags**: #StandUpToRacism #AntiRacism #Unity #Diversity
- **Partner Tags**: Stand Up To Racism specific hashtags
- **Custom Tags**: User can add relevant personal/local hashtags

### GIF Duration & Speed
- **Duration Options**: 3 seconds (fast), 4 seconds (standard), 5 seconds (slow)
- **Transition Speed**: Adjustable morph speed between faces
- **Text Timing**: Synchronized text appearance with image transitions
- **Loop Optimization**: Perfect loop timing for each duration option

### Audio Integration (Future Feature)
- **Background Music**: Campaign theme music (where supported)
- **Voice Overlay**: Optional campaign message audio
- **Platform Compliance**: Audio only where platform supports (TikTok, Instagram)
- **Accessibility**: Closed captions for audio content

## 🔄 In-App vs. Share Experience

### In-App Gallery Experience
- **Full Gallery**: Users see complete 10-image rotation in app
- **Interactive Features**: Click to focus, pause, manual navigation
- **Community Engagement**: Like, comment, report features
- **Educational Content**: Information about campaign and anti-racism

### Shared GIF Experience
- **Focused Message**: Only user + one other participant in GIF
- **Viral Optimization**: Simplified content for maximum impact
- **Call to Action**: Clear pathway back to campaign website
- **Tracking**: Analytics on GIF performance and engagement

## 🔧 Technical Implementation

### GIF Generation Pipeline (.NET Core 8)
- **Image Processing**: Server-side GIF creation from user images
- **Template System**: Pre-designed layouts for different platforms
- **Optimization**: Compression and quality optimization per platform
- **Batch Processing**: Efficient generation of multiple formats

### Frontend Integration (Nuxt.js)
- **Preview System**: Real-time GIF preview before generation
- **Customization UI**: User-friendly customization interface
- **Platform Selection**: Easy platform-specific format selection
- **Share Integration**: Native sharing APIs for each platform

### Performance Considerations
- **Generation Speed**: Target 15-30 seconds for GIF creation
- **Caching**: Template and common element caching
- **CDN Distribution**: Fast GIF delivery worldwide
- **Quality Optimization**: Balanced file size vs. visual quality

## 🌍 Campaign Message Integration

### Anti-Racism Messaging
- **Consistency**: All GIFs reinforce core campaign message
- **Educational Value**: Subtle education about human similarity
- **Positive Framing**: Focus on unity rather than division
- **Action Orientation**: Encourage participation and sharing

### Partnership Alignment
- **Stand Up To Racism**: Include partnership messaging where appropriate
- **Attribution**: Credit to inspiring campaigns and organizations
- **Community Building**: Foster sense of shared movement
- **Global Reach**: Support international anti-racism efforts

### Viral Strategy
- **Shareability**: Optimized for natural sharing behavior
- **Engagement Hooks**: Compelling visual transformation
- **Conversation Starters**: Content that encourages discussion
- **Movement Building**: Each share recruits new participants

---

## Development Notes

### Implementation Priority
1. Core GIF generation system with face rotation
2. Multi-platform format optimization
3. Text overlay and customization features
4. Social sharing integration
5. Analytics and engagement tracking

### Testing Requirements
- Platform-specific format testing
- Viral sharing simulation
- User experience testing for customization
- Performance testing under load
- Content quality assurance across platforms
