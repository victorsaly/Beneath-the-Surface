# Technical Architecture - Nuxt.js + .NET Core 8 + Azure

Purpose: Comprehensive technical implementation guide for the "Beneath the Surface" anti-racism campaign web application using modern, scalable architecture.

## 🏗️ Frontend Architecture - Nuxt.js

### Component-Based Modular Structure
**Organized around reusable, focused components:**

#### Core Components
```
components/
├── campaign/
│   ├── CampaignHeader.vue       # Hero section with messaging
│   ├── CampaignMessage.vue      # Core anti-racism content
│   ├── CallToAction.vue         # "Take Part" button
│   └── PartnershipInfo.vue      # Stand Up To Racism integration
├── upload/
│   ├── PhotoCapture.vue         # Webcam capture interface
│   ├── PhotoUpload.vue          # File upload component
│   ├── ConsentForm.vue          # Privacy consent management
│   └── ProcessingStatus.vue     # AI processing progress
├── gallery/
│   ├── CommunityGallery.vue     # 10-image vertical rotation
│   ├── FeaturedImage.vue        # Single focal display
│   ├── ImageThumbnail.vue       # Secondary image display
│   └── GalleryControls.vue      # Play/pause/navigation
├── social/
│   ├── GifPreview.vue           # GIF generation preview
│   ├── PlatformSelector.vue     # Social platform choice
│   ├── CustomizationPanel.vue   # Text overlay controls
│   └── ShareButtons.vue         # Direct sharing integration
└── common/
    ├── LoadingSpinner.vue       # Consistent loading states
    ├── ErrorMessage.vue         # Error handling display
    ├── PrivacyControls.vue      # User privacy management
    └── NavigationMenu.vue       # Site navigation
```

### Multi-Page Routing Structure
**Clear user journey with dedicated pages:**

#### Page Architecture
```
pages/
├── index.vue                    # Landing page with campaign intro
├── participate/
│   ├── index.vue               # Upload/capture entry point
│   ├── consent.vue             # Detailed consent process
│   ├── processing.vue          # AI processing status
│   └── success.vue             # Successful participation
├── gallery/
│   ├── index.vue               # Community gallery display
│   ├── featured.vue            # Individual image focus
│   └── explore.vue             # Browse/search functionality
├── share/
│   ├── index.vue               # GIF generation interface
│   ├── customize.vue           # Customization options
│   └── platforms.vue           # Social platform selection
├── about/
│   ├── index.vue               # Campaign information
│   ├── privacy.vue             # Privacy policy
│   ├── terms.vue               # Terms of service
│   └── partnership.vue         # Stand Up To Racism details
└── support/
    ├── index.vue               # Help and FAQ
    ├── contact.vue             # Contact information
    └── accessibility.vue        # Accessibility features
```

### Progressive Web App (PWA) Features
- **Offline Capability**: Cache essential pages and assets
- **App-Like Experience**: Full-screen, responsive mobile interface
- **Push Notifications**: Campaign updates and community engagement
- **Install Prompts**: Encourage PWA installation on mobile devices

## 🔧 Backend Architecture - .NET Core 8 Web API

### Comprehensive API Endpoint Design

#### Image Management Endpoints
```csharp
// Image Upload and Processing
POST   /api/images/upload           # Initial image upload
POST   /api/images/process          # AI skeleton overlay generation
GET    /api/images/{id}             # Retrieve processed image
DELETE /api/images/{id}             # User-requested deletion

// Content Moderation
POST   /api/moderation/scan         # Automated content screening
GET    /api/moderation/status/{id}  # Moderation status check
POST   /api/moderation/report       # User content reporting
```

#### Gallery Management Endpoints
```csharp
// Community Gallery
GET    /api/gallery/featured        # Featured gallery images (10)
GET    /api/gallery/all             # Paginated all images
GET    /api/gallery/random          # Random selection for rotation
POST   /api/gallery/like            # User engagement tracking
GET    /api/gallery/stats           # Gallery participation statistics
```

#### GIF Generation Endpoints
```csharp
// Social Sharing
POST   /api/gif/generate            # Create shareable GIF
GET    /api/gif/{id}                # Retrieve generated GIF
POST   /api/gif/customize           # Apply text overlays/effects
GET    /api/platforms/formats       # Platform-specific format info
POST   /api/share/track             # Track sharing analytics
```

#### User Management Endpoints
```csharp
// Privacy and Consent
POST   /api/users/consent           # Record user consent
GET    /api/users/data              # User data export (GDPR)
DELETE /api/users/account           # Account deletion
PUT    /api/users/privacy           # Privacy settings update
GET    /api/users/participation     # User participation history
```

#### Analytics and Monitoring
```csharp
// Campaign Analytics
GET    /api/analytics/engagement    # User engagement metrics
GET    /api/analytics/reach         # Campaign reach statistics
GET    /api/analytics/demographics  # Anonymized participation data
POST   /api/analytics/event         # Custom event tracking
```

### Microservices Architecture Considerations
- **Image Processing Service**: Dedicated AI integration service
- **Content Moderation Service**: Automated and human review workflows
- **Analytics Service**: Real-time engagement and campaign tracking
- **Notification Service**: User communications and campaign updates

## ☁️ Azure Cloud Architecture

### Azure Services Integration

#### Core Infrastructure
- **Azure App Service**: Host .NET Core 8 Web API with auto-scaling
- **Azure Static Web Apps**: Deploy Nuxt.js frontend with CDN
- **Azure Blob Storage**: Secure image storage with geo-replication
- **Azure CDN**: Global content delivery for optimal performance
- **Azure Key Vault**: Secure API keys and connection strings management

#### AI and Processing Services
- **Azure Cognitive Services**: Computer Vision for content moderation
- **Azure Custom Vision**: Campaign-specific skeleton overlay AI training
- **Azure Functions**: Serverless image processing and GIF generation
- **Azure Logic Apps**: Automated workflow orchestration
- **Azure Event Grid**: Event-driven processing triggers

#### Data Management
- **Azure SQL Database**: User data, consent records, analytics
- **Azure Cosmos DB**: High-performance gallery and engagement data
- **Azure Cache for Redis**: Session management and performance optimization
- **Azure Search**: Advanced gallery search and filtering capabilities

#### Security and Compliance
- **Azure Active Directory B2C**: User authentication and privacy controls
- **Azure Application Gateway**: Web application firewall and load balancing
- **Azure Monitor**: Comprehensive logging and alerting
- **Azure Security Center**: Threat detection and compliance monitoring

### Deployment Architecture

#### Production Environment
```
Internet → Azure Front Door → Azure CDN
    ↓
Azure Static Web Apps (Nuxt.js)
    ↓
Azure Application Gateway → Azure App Service (API)
    ↓
Azure Functions (Image Processing) ← Azure Blob Storage
    ↓
Azure SQL Database + Azure Cosmos DB
```

#### Development and Staging
- **Azure DevOps**: CI/CD pipeline with automated testing
- **Feature Branches**: Isolated development environment per feature
- **Staging Slots**: Blue-green deployment with zero downtime
- **Infrastructure as Code**: ARM templates for consistent environments

## 🔗 API Integration Patterns

### Frontend-Backend Communication
```typescript
// Nuxt.js API Layer
// composables/useAPI.ts
export const useImageUpload = () => {
  const upload = async (file: File, consent: ConsentData) => {
    const formData = new FormData()
    formData.append('image', file)
    formData.append('consent', JSON.stringify(consent))
    
    return await $fetch('/api/images/upload', {
      method: 'POST',
      body: formData
    })
  }
  
  return { upload }
}

// Real-time Processing Updates
export const useProcessingStatus = (imageId: string) => {
  const { data: status } = useFetch(`/api/images/process/${imageId}`, {
    server: false,
    refresh: 'polling'
  })
  
  return { status }
}
```

### Error Handling and Resilience
- **Retry Logic**: Automatic retry for transient failures
- **Circuit Breaker**: Prevent cascade failures in AI services
- **Graceful Degradation**: Fallback options for service unavailability
- **User Communication**: Clear, helpful error messages and recovery options

## 📊 Performance Optimization

### Frontend Performance
- **Code Splitting**: Lazy loading for optimal initial page load
- **Image Optimization**: WebP format with progressive loading
- **Caching Strategy**: Intelligent caching for static and dynamic content
- **Bundle Analysis**: Regular optimization of JavaScript bundles

### Backend Performance
- **Database Optimization**: Indexed queries and connection pooling
- **Caching Layers**: Multi-level caching for frequently accessed data
- **Async Processing**: Non-blocking operations for image processing
- **Load Balancing**: Horizontal scaling for high traffic periods

### Azure Optimization
- **Auto-scaling**: Automatic resource scaling based on demand
- **Geographic Distribution**: Multi-region deployment for global reach
- **Cost Optimization**: Reserved instances and intelligent resource management
- **Performance Monitoring**: Real-time metrics and automated alerts

## 🔒 Security Implementation

### Data Protection
- **Encryption at Rest**: All stored data encrypted with Azure Key Vault
- **Encryption in Transit**: HTTPS/TLS for all communications
- **API Security**: OAuth 2.0 + JWT tokens with rate limiting
- **Input Validation**: Comprehensive server-side validation and sanitization

### Privacy Compliance
- **GDPR Implementation**: Complete data subject rights automation
- **Consent Management**: Granular consent tracking and enforcement
- **Data Minimization**: Collect only necessary data with automatic cleanup
- **Audit Logging**: Complete audit trail for compliance reporting

### Application Security
- **Content Security Policy**: Strict CSP headers preventing XSS
- **CORS Configuration**: Properly configured cross-origin resource sharing
- **SQL Injection Prevention**: Parameterized queries and ORM protection
- **File Upload Security**: Comprehensive validation and virus scanning

## 🧪 Testing Strategy

### Frontend Testing
- **Unit Tests**: Vitest for component logic and utilities
- **Integration Tests**: Playwright for user journey testing
- **Accessibility Tests**: Automated a11y compliance verification
- **Performance Tests**: Lighthouse CI for performance regression detection

### Backend Testing
- **Unit Tests**: xUnit for business logic and service testing
- **Integration Tests**: API endpoint testing with test database
- **Load Testing**: Azure Load Testing for performance validation
- **Security Testing**: Automated security scanning and penetration testing

### End-to-End Testing
- **User Journey Tests**: Complete campaign participation flow
- **Cross-Browser Testing**: Automated testing across browser matrix
- **Mobile Testing**: Responsive design and PWA functionality
- **Campaign Flow Testing**: Full upload-to-share workflow validation

---

## Implementation Roadmap

### Phase 1: Foundation (Weeks 1-2)
- Azure infrastructure setup and CI/CD pipeline
- Core Nuxt.js application structure with routing
- Basic .NET Core 8 API with essential endpoints
- Database schema and security foundation

### Phase 2: Core Features (Weeks 3-6)
- Image upload and AI processing integration
- Community gallery with animation system
- Privacy consent and user management
- Content moderation implementation

### Phase 3: Social Features (Weeks 7-8)
- GIF generation and customization
- Multi-platform sharing integration
- Analytics and engagement tracking
- Performance optimization

### Phase 4: Launch Preparation (Weeks 9-10)
- Security audit and penetration testing
- Load testing and performance validation
- Accessibility compliance verification
- Legal review and compliance certification
