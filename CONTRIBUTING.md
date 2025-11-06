# Contributing to CIA Threat Detection Framework

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Enhancements](#suggesting-enhancements)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors, regardless of background or experience level.

### Expected Behavior

- Be respectful and considerate
- Use inclusive language
- Accept constructive criticism gracefully
- Focus on what is best for the project
- Show empathy towards other contributors

### Unacceptable Behavior

- Harassment or discriminatory comments
- Trolling or inflammatory remarks
- Personal attacks
- Publishing others' private information
- Any conduct that could be considered inappropriate in a professional setting

---

## How to Contribute

### Ways to Contribute

1. **Report Bugs**: Submit detailed bug reports
2. **Suggest Features**: Propose new features or enhancements
3. **Fix Issues**: Submit pull requests to fix bugs
4. **Improve Documentation**: Enhance existing docs or write new ones
5. **Review Pull Requests**: Help review and test others' contributions
6. **Share Use Cases**: Document how you're using the framework

### First-Time Contributors

Look for issues tagged with:
- `good-first-issue`: Simple issues perfect for newcomers
- `help-wanted`: Issues where we need community help
- `documentation`: Documentation improvements

---

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- Text editor or IDE (VS Code, PyCharm, etc.)

### Local Setup

```bash
# 1. Fork the repository on GitHub

# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/cia-threat-detection-framework.git
cd cia-threat-detection-framework

# 3. Add upstream remote
git remote add upstream https://github.com/ORIGINAL_OWNER/cia-threat-detection-framework.git

# 4. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 5. Install in development mode (if adding dependencies later)
# pip install -e .

# 6. Create a branch for your work
git checkout -b feature/your-feature-name
```

---

## Coding Standards

### Python Style Guide

We follow [PEP 8](https://pep8.org/) with some project-specific conventions:

#### Naming Conventions

```python
# Classes: PascalCase
class ThreatDetector:
    pass

# Functions/Methods: snake_case
def analyze_threat(event):
    pass

# Constants: UPPER_SNAKE_CASE
MAX_EVENTS = 100

# Private methods: _leading_underscore
def _internal_method(self):
    pass
```

#### Imports

```python
# Standard library first
import time
import logging
from datetime import datetime

# Third-party libraries (if any)
# import numpy as np

# Local modules
from cia_threat_detection import ThreatEvent
```

#### Documentation

```python
def analyze_situation(situation: str, options: List[str]) -> Dict[str, any]:
    """
    Apply absolutism to reduce decision complexity.

    Args:
        situation: Description of the situation
        options: List of possible actions

    Returns:
        Simplified binary decision framework

    Example:
        >>> engine = AbsolutismEngine()
        >>> result = engine.analyze_situation("Breach", ["Isolate"])
        >>> result['mental_clarity']
        'ACHIEVED'
    """
    # Implementation here
    pass
```

### Code Quality

- **Readability**: Code should be self-documenting
- **Simplicity**: Prefer simple solutions over complex ones
- **Comments**: Explain *why*, not *what*
- **Type Hints**: Use type hints where they add clarity
- **No External Dependencies**: Keep the project dependency-free unless absolutely necessary

---

## Testing Guidelines

### Running Tests

```bash
# Run the demo (basic smoke test)
python cia_threat_detection.py

# If we add unit tests later:
# python -m pytest tests/ -v
```

### Writing Tests

When adding tests:

```python
def test_box_breathing_reduces_stress():
    """Test that box breathing reduces stress levels"""
    breathing = BoxBreathing(count=4)
    result = breathing.execute_cycle(cycles=2)

    assert result['cycles_completed'] == 2
    assert result['reduction'] > 0
    assert result['final_stress'] < result['initial_stress']
```

### Test Coverage

- All new features should have tests
- Bug fixes should include regression tests
- Aim for >80% code coverage (when we implement testing)

---

## Pull Request Process

### Before Submitting

1. **Update your branch**
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Test your changes**
   ```bash
   python cia_threat_detection.py
   ```

3. **Check code style**
   ```bash
   # Manually review your code against PEP 8
   # Or use: python -m flake8 cia_threat_detection.py
   ```

4. **Update documentation**
   - Update README.md if adding features
   - Update relevant .md files
   - Add docstrings to new functions

### Submitting Pull Request

1. **Push your branch**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request on GitHub**
   - Use a clear, descriptive title
   - Reference any related issues
   - Describe what changed and why
   - Include screenshots/examples if relevant

3. **PR Template**
   ```markdown
   ## Description
   Brief description of changes

   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Code refactoring

   ## Testing
   How did you test these changes?

   ## Related Issues
   Fixes #123

   ## Checklist
   - [ ] Code follows project style guidelines
   - [ ] Documentation updated
   - [ ] Tests added/updated (if applicable)
   - [ ] Demo runs successfully
   ```

### Review Process

- Maintainers will review your PR
- Address any requested changes
- Once approved, maintainers will merge

### After Merge

- Delete your branch
- Update your fork
- Celebrate your contribution!

---

## Reporting Bugs

### Before Reporting

1. Check existing issues to avoid duplicates
2. Verify it's actually a bug (not expected behavior)
3. Test with the latest version
4. Gather relevant information

### Bug Report Template

```markdown
## Bug Description
Clear, concise description of the bug

## Steps to Reproduce
1. Step one
2. Step two
3. Step three

## Expected Behavior
What you expected to happen

## Actual Behavior
What actually happened

## Environment
- Python version: 3.x.x
- OS: Windows/macOS/Linux
- Version: (git commit hash if not release)

## Additional Context
Screenshots, logs, or other relevant information

## Possible Solution (Optional)
If you have ideas on how to fix it
```

---

## Suggesting Enhancements

### Enhancement Template

```markdown
## Enhancement Description
Clear description of the proposed feature

## Problem it Solves
What problem does this address?

## Proposed Solution
How would this work?

## Alternatives Considered
What other approaches did you consider?

## Additional Context
Mockups, examples, references

## Implementation Complexity
Your assessment: Low/Medium/High

## CIA Methodology Alignment
How does this align with CIA principles?
```

---

## Development Workflow

### Branch Naming

- Features: `feature/descriptive-name`
- Bug fixes: `fix/issue-number-description`
- Documentation: `docs/what-you-are-documenting`
- Hotfixes: `hotfix/critical-issue`

### Commit Messages

Follow conventional commits:

```
type(scope): short description

Longer description if needed

Fixes #123
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style (formatting, no logic change)
- `refactor`: Code refactoring
- `test`: Adding/updating tests
- `chore`: Maintenance tasks

**Examples**:
```
feat(surveillance): add multi-vector threshold configuration

fix(box-breathing): correct stress calculation formula

docs(readme): add case study section
```

### Keeping Your Fork Updated

```bash
# Fetch upstream changes
git fetch upstream

# Update your main branch
git checkout main
git merge upstream/main

# Push to your fork
git push origin main
```

---

## Project-Specific Guidelines

### CIA Methodology Alignment

When contributing, ensure changes align with CIA principles:

1. **FAWN-first approach**: Prioritize deception over aggression
2. **Stress management**: Support analyst well-being
3. **Decision clarity**: Reduce complexity, not add it
4. **Training focus**: Help build skills through practice
5. **Evidence-based**: Changes should be based on real-world effectiveness

### Documentation Standards

- Use clear, concise language
- Include practical examples
- Explain the "why" behind decisions
- Reference CIA methodology where applicable
- Use consistent terminology

### Code Review Checklist

Reviewers will check:

- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] Changes align with CIA methodology
- [ ] Demo still runs successfully
- [ ] No external dependencies added (unless justified)
- [ ] Code is readable and maintainable
- [ ] Security considerations addressed

---

## Recognition

Contributors will be recognized in:

- CHANGELOG.md (for each release)
- GitHub contributors page
- Special mentions for significant contributions

---

## Questions?

- Open a [Discussion](https://github.com/YOUR_USERNAME/cia-threat-detection-framework/discussions)
- Check existing [Issues](https://github.com/YOUR_USERNAME/cia-threat-detection-framework/issues)
- Review [Documentation](README.md)

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to the CIA Threat Detection Framework!**

Together, we're making security operations more effective by addressing the human element.
