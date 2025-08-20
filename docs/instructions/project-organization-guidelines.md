# 🗂️ Project Organization Guidelines

**FaceCampaign Professional Structure Standards**

## 📋 Quick Reference

### 🎯 Before Creating Any File
1. **Determine correct directory** based on file type
2. **Use proper naming convention**
3. **Never leave files in root directory**
4. **Update this guide if adding new categories**

### 📁 Directory Usage

#### `scripts/`
- **Purpose**: All Python processing scripts
- **Examples**: `sd3_quality_processor.py`, `interactive_slider_generator.py`
- **Rule**: ALL `.py` files go here (except `organize_project.py`)

#### `outputs/images/`
- **Purpose**: Final, production-ready campaign images
- **Examples**: SD3 quality final assets, best enhanced images
- **Rule**: Only highest quality, campaign-ready images

#### `outputs/interactive/`
- **Purpose**: HTML sliders and interactive demos
- **Examples**: `final_interactive_slider.html`, campaign web demos
- **Rule**: ALL `.html` files and web demos

#### `outputs/quality_tests/`
- **Purpose**: Quality comparison outputs and test results
- **Examples**: Enhancement tests, model comparisons, experimental outputs
- **Rule**: Temporary or experimental results

#### `outputs/archives/`
- **Purpose**: Historical outputs and development experiments
- **Examples**: Early campaign attempts, deprecated outputs
- **Rule**: Keep for reference but not active development

#### `assets/`
- **Purpose**: Source materials and references
- **Subdirs**: `faces/` (source images), `references/` (inspiration)
- **Rule**: Original, unprocessed input materials only

#### `docs/`
- **Purpose**: All documentation and guides
- **Subdirs**: `instructions/`, `development/`, `legal/`
- **Rule**: ALL `.md` files except README.md

#### `environment/`
- **Purpose**: Virtual environments and dependencies
- **Examples**: `photo-compositing-env/`, `venv/`
- **Rule**: Keep environments isolated and organized

## 🔧 Naming Conventions

### Python Scripts
```
purpose_type_processor.py
quality_enhancement_processor.py
interactive_slider_generator.py
campaign_asset_organizer.py
```

### Output Images
```
quality_type_purpose_timestamp.png
sd3_quality_skull_1755678376.png
natural_hd_face_1755678093.png
interactive_face_1755676897.png
```

### Interactive Files
```
purpose_interactive_demo.html
final_interactive_slider.html
campaign_demo_slider.html
quality_comparison_viewer.html
```

### Documentation
```
TOPIC_NAME.md (for major topics)
feature-implementation.md (for specific features)
quality-standards.md (for guidelines)
```

## 🚀 Workflow Integration

### When Creating New Assets
1. **Script Creation**: 
   ```bash
   # Create in scripts/
   touch scripts/new_feature_processor.py
   ```

2. **Output Generation**:
   ```python
   # In script, save to appropriate outputs/ subdirectory
   output_path = Path("outputs/images/sd3_quality_final/")
   test_path = Path("outputs/quality_tests/new_feature_tests/")
   ```

3. **Interactive Demo**:
   ```bash
   # Save HTML to interactive/
   output_file = "outputs/interactive/new_feature_demo.html"
   ```

### When Organizing Existing Work
```bash
# Use the organizer script
python organize_project.py organize
```

## 📊 Quality Gates

### Before Committing
- [ ] All files in correct directories
- [ ] Proper naming conventions used
- [ ] No files left in root directory
- [ ] Documentation updated if needed
- [ ] Organization map reflects changes

### Monthly Cleanup
- [ ] Run full organization script
- [ ] Archive outdated experiments
- [ ] Update quality references
- [ ] Review and clean test outputs

## 🎯 Campaign-Specific Standards

### SD3 Quality Reference
- **Model**: `stability-ai/stable-diffusion-3`
- **Reference ID**: `1g9s349chsrj60crrsdskc104r`
- **Location**: `outputs/images/sd3_quality_final/`

### Interactive Standards
- **Primary**: Interactive slider experience
- **Location**: `outputs/interactive/final_interactive_slider.html`
- **Assets**: Use images from `outputs/images/`

### Development Process
1. **Experiment**: Save to `outputs/quality_tests/`
2. **Refine**: Iterate and improve
3. **Finalize**: Move best results to `outputs/images/`
4. **Deploy**: Create interactive demo in `outputs/interactive/`

---

**Remember**: A well-organized project is a successful project! 🌟

*Generated: August 20, 2025*
*Last Updated: Project organization completion*
