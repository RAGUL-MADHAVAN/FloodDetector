# Contributing to Flood Detection System

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## How to Contribute

### 1. Fork and Clone

1. Fork this repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/flood_detector.git
   cd flood_detector
   ```

### 2. Create a Branch

Create a branch for your feature or bug fix:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

### 3. Make Your Changes

- Write clean, readable code
- Follow the existing code style
- Add comments where necessary
- Update documentation if needed

### 4. Test Your Changes

- Test your code thoroughly
- Ensure the model still trains correctly
- Verify predictions work as expected

### 5. Commit and Push

```bash
git add .
git commit -m "Add: brief description of changes"
git push origin feature/your-feature-name
```

### 6. Create a Pull Request

- Go to the original repository
- Click "New Pull Request"
- Describe your changes clearly
- Reference any related issues

## Coding Standards

### Python Style

- Follow **PEP 8** style guide
- Use meaningful variable names
- Maximum line length: 100 characters
- Use docstrings for functions and classes

**Example:**
```python
def preprocess_image(img_path):
    """
    Load and preprocess a single image.
    
    Args:
        img_path: Path to the image file
        
    Returns:
        Preprocessed numpy array
    """
    # Implementation
    pass
```

### Code Organization

- Keep functions focused and small
- Group related functionality
- Avoid code duplication
- Use constants for magic numbers

### Comments

- Explain **why**, not **what**
- Update comments when code changes
- Use clear, concise language

## Types of Contributions

### Bug Fixes

Found a bug? Please:
1. Check if it's already reported
2. Create an issue with reproduction steps
3. Submit a fix with tests

### New Features

Want to add a feature?
1. Open an issue to discuss it first
2. Get feedback before implementation
3. Ensure it aligns with project goals

### Documentation

Documentation improvements are always welcome:
- Fix typos or unclear explanations
- Add examples or use cases
- Improve setup instructions
- Add code comments

### Dataset and Models

- Share diverse flood/no-flood datasets
- Provide model improvements
- Share training results and metrics

## Testing Guidelines

Before submitting, ensure:

1. **Code runs without errors**
   ```bash
   python src/train.py  # Should complete
   python prediction.py test_image.jpg  # Should work
   ```

2. **Dataset validation works**
   ```bash
   python src/check_dataset.py
   ```

3. **Model evaluation produces metrics**
   ```bash
   python src/evaluate.py
   ```

## Pull Request Guidelines

### Good PR Descriptions

Include:
- **What**: Brief summary of changes
- **Why**: Reason for the change
- **How**: Implementation approach
- **Testing**: How you tested it

**Example:**
```
## Add batch inference support

### Changes
- Created `infer.py` for processing multiple images
- Added CSV export functionality
- Included progress tracking

### Why
Users need to process multiple images efficiently

### Testing
- Tested with 100 images
- Verified CSV output format
- Confirmed error handling
```

### PR Checklist

- [ ] Code follows project style
- [ ] Changes are tested
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] No unnecessary files included

## Issue Reporting

### Bug Reports

Include:
- **Description**: What happened?
- **Expected**: What should happen?
- **Steps**: How to reproduce?
- **Environment**: OS, Python version, etc.
- **Error messages**: Full traceback

### Feature Requests

Include:
- **Description**: What feature?
- **Use case**: Why is it needed?
- **Examples**: How would it work?
- **Alternatives**: Other solutions considered?

## Code of Conduct

### Be Respectful

- Use welcoming and inclusive language
- Respect differing viewpoints
- Accept constructive criticism gracefully
- Focus on what's best for the project

### Be Professional

- Keep discussions on-topic
- Provide constructive feedback
- Be patient with newcomers
- Help others learn and grow

## Getting Help

- **Questions**: Open an issue with the `question` label
- **Discussion**: Use GitHub Discussions
- **Urgent**: Tag maintainers in your issue

## Project Structure

```
flood_detector/
├── data/           # Datasets (not tracked)
├── models/         # Trained models (not tracked)
├── src/            # Source code
├── notebooks/      # Jupyter notebooks
├── logs/           # Training logs
├── README.md       # Project overview
├── SETUP.md        # Setup guide
└── CONTRIBUTING.md # This file
```

## Development Setup

```bash
# Clone and setup
git clone https://github.com/yourusername/flood_detector.git
cd flood_detector
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# Make changes
git checkout -b feature/my-feature

# Test changes
python src/train.py
python src/evaluate.py

# Commit and push
git add .
git commit -m "Add feature"
git push origin feature/my-feature
```

## Recognition

Contributors will be:
- Listed in the repository contributors
- Mentioned in release notes
- Acknowledged in documentation

## Questions?

Feel free to:
- Open an issue
- Comment on existing issues
- Reach out to maintainers

Thank you for contributing! 🙏
