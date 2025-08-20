# 🤖 Copilot Instructions - "Beneath the Surface" Anti-Racism Campaign

**Status: Production-Ready Interactive Campaign ✅ - Fully Organized Professional Structure**

Purpose: Comprehensive instructions for developing a web application that promotes anti-racism through visual storytelling and community participation, powered by advanced AI image generation.

## 🗂️ Project Organization Standards

**CRITICAL: Always maintain the organized project structure outlined below. All 83 Python scripts have been updated to use correct relative paths.**

### 📁 Directory Structure
```
FaceCampaign/
├── README.md                   # Main project overview (ONLY markdown in root)
├── .github/                    # GitHub-specific files and configurations
├── .gitignore                  # Git ignore rules for clean repository
├── scripts/                    # All Python processing scripts (83 scripts)
│   ├── *.py                   # All organized Python scripts with updated paths
│   ├── organize_project.py    # Project organization utility
│   ├── organize_markdown.py   # Markdown organization utility
│   └── update_path_references.py # Path reference updater
├── outputs/                    # All generated campaign outputs
│   ├── images/                # Final campaign images (SD3 quality, etc.)
│   ├── interactive/           # HTML sliders and interactive demos
│   ├── quality_tests/         # Quality comparison and test outputs  
│   └── archives/              # Historical outputs and experiments
├── assets/                     # Source images and reference materials
│   ├── faces/                 # Source face images
│   └── references/            # Reference images and inspiration
├── docs/                       # Documentation and instructions
│   ├── instructions/          # Copilot instructions and guidelines
│   ├── development/           # Development logs, progress, and setup guides
│   └── legal/                 # Legal and licensing information
├── environment/                # Virtual environments and dependencies
└── organization_map.json      # Project organization metadata
```

### 🎯 Organization Rules
1. **Scripts**: All `.py` files go in `scripts/` directory with correct relative paths
2. **Outputs**: All generated content goes in appropriate `outputs/` subdirectories
3. **Interactive**: All `.html` files go in `outputs/interactive/`
4. **Final Assets**: Best quality images go in `outputs/images/`
5. **Test Results**: Quality tests and experiments go in `outputs/quality_tests/`
6. **Documentation**: All `.md` files go in `docs/development/` (except README.md)
7. **Root Directory**: Keep minimal - only README.md and essential folders
8. **Path References**: All scripts use `../` relative paths to access assets and outputs
9. **Git Cleanliness**: Use .gitignore to exclude unnecessary files from repository

### 🔧 File Naming Conventions
- **Scripts**: `descriptive_name_processor.py`
- **Images**: `quality_type_timestamp.png` (e.g., `sd3_quality_skull_1755678376.png`)
- **Interactive**: `purpose_interactive_slider.html`
- **Documentation**: `TOPIC_NAME.md` or `topic-name.md`
- **Backups**: `filename_backup_timestamp.py` (excluded from git)

### 📋 Script Documentation System
**Automated script inventory and documentation standards:**

- **Script Headers**: All scripts follow standard documentation format:
  ```python
  #!/usr/bin/env python3
  """
  Script Title - Brief Description
  Purpose: What this script accomplishes
  Author: FaceCampaign Team
  Created: YYYY-MM-DD
  Category: Main category
  
  Detailed description of functionality
  """
  ```

- **Inventory Management**: Run `python scripts/script_inventory_generator.py` to:
  - Generate `docs/development/script-inventory.md` with all scripts catalogued
  - Automatically categorize scripts (🤖 AI & Generation, 🎨 Image Processing, etc.)
  - Update script headers with proper documentation
  - Track script purposes, sizes, and modification dates

- **Categories**: Scripts are auto-categorized as:
  - 🧹 Organization & Setup
  - 🤖 AI & Generation  
  - 🎨 Image Processing
  - 📋 Campaign Tools
  - 🧪 Testing & Demo
  - ✨ Quality Enhancement
  - 🎭 Interactive Features
  - 🔧 Utilities

- **Backup Cleanup**: Use `python scripts/cleanup_backups.py` to remove backup files
- **Current Stats**: 86 active scripts, organized and documented

### 🚀 Script Execution
- **From Root**: `python scripts/script_name.py`
- **From Scripts Dir**: `cd scripts && python script_name.py`
- **All paths**: Scripts use relative paths (`../assets/`, `../outputs/`)
- **Environment**: Use `environment/photo-compositing-env/` for dependencies

### 📊 Quality Standards Reference
- **SD3 Quality**: Use `stability-ai/stable-diffusion-3` as gold standard
- **Reference ID**: `1g9s349chsrj60crrsdskc104r` - maintain this quality level
- **Interactive Slider**: Primary delivery method for campaign experience

## 📋 Project Overview

### Campaign Name: "Beneath the Surface"
**Core Message**: "Different faces, same foundation"
**Call to Action**: "Take Part"

### Mission
Create an interactive web platform where users can:
1. Upload/capture their photo
2. Get AI-edited image (half face, half skeleton)
3. Join a rotating gallery of community participants
4. Generate and share animated GIFs for social media
5. Support existing anti-racism organizations

## 🤝 Partnership & Inspiration

### Primary Partner Organization
**Stand Up To Racism** (UK-based anti-racism organization)
- Website: https://www.standuptoracism.org.uk/
- Mission: Building the biggest possible anti-racist movement
- Approach: Community organizing, education, and solidarity

### Visual Campaign Inspiration
- **"Race and Faces" projects** - Photo-based diversity campaigns
- **"We Are All Human" initiatives** - Focus on shared humanity
- **Medical/Scientific equality campaigns** - Using anatomy/genetics to show similarity
- **"Inside Out Project" by JR** - Global photo participation art project

### Attribution Note
This campaign draws inspiration from existing visual anti-racism movements while creating a unique technological approach to demonstrate human equality through anatomical similarity.

## 🏗️ Technical Architecture

### Frontend: Nuxt.js
- Landing page with campaign messaging
- Photo upload/webcam capture interface
- Rotating gallery component
- GIF generation and social sharing
- Responsive design for mobile-first approach

### Backend: .NET Core 8 Web API
- Image upload and processing endpoints
- AI integration for skeleton overlay generation
- Image storage and gallery management
- Content moderation system
- Analytics and engagement tracking

## 📚 Instruction Modules

This project follows a modular instruction approach for focused development:

### Core Instruction Files
| File | Purpose | When to Use |
|------|---------|-------------|
| `campaign-messaging.md` | Core anti-racism messaging, SEO, internationalization, accessibility guidelines | All content creation and educational features |
| `mvp-development-roadmap.md` | Safety-first phased development approach and learning objectives | Development planning and implementation |
| `technical-architecture.md` | Nuxt.js + .NET Core 8 implementation patterns | Technical development |
| `ai-image-processing.md` | AI integration and skeleton overlay specifications | Image processing features |
| `gallery-animation.md` | Community gallery display and animation specifications | Gallery and rotation features |
| `ui-ux-guidelines.md` | Inclusive design and accessibility standards | UI/UX development |
| `content-moderation.md` | Safety guidelines and inappropriate content handling | All user-generated content |
| `social-integration.md` | GIF generation and social media sharing features | Sharing functionality |
| `privacy-legal-compliance.md` | Data privacy, consent management, and legal compliance | All data handling features |
| `partnership-integration.md` | Stand Up To Racism collaboration guidelines | Partnership features |
| `documentation-standards.md` | AI development process recording and documentation workflow | All development phases |

## 🎯 Next Steps
1. **✅ COMPLETED**: AI image generation system with demographic analysis
2. **✅ COMPLETED**: Project organization and path reference updates
3. **✅ COMPLETED**: SD3 quality skull generation with interactive slider
4. **🚀 CURRENT**: Implement Nuxt.js MVP with photo upload and AI integration
5. **📊 NEXT**: Deploy to Azure with community gallery features
6. **🤝 FUTURE**: Integrate with Stand Up To Racism partnership

## 🛠️ Development Guidelines

### Code Organization
- All scripts respect the organized directory structure
- Path references use relative paths from scripts directory
- Backup files are automatically created and excluded from git
- Quality standards maintained with SD3 as reference

### Best Practices
- Run scripts from appropriate directories
- Use virtual environment for dependencies
- Follow established naming conventions
- Document all major changes in `docs/development/`
- Keep root directory clean and minimal

---
*This instruction set supports a fully functional AI-powered campaign ready for web deployment.*
