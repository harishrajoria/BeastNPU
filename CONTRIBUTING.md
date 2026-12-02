# Contributing to BeastNPU

Thank you for your interest in contributing to BeastNPU! 🎉

## How to Contribute

### 🐛 Report a Bug

Found a bug? Please open an issue on GitHub with:
- Clear description of the problem
- Steps to reproduce
- Expected behavior
- Actual behavior
- Your system info (Python version, OS, processor)

### 💡 Suggest a Feature

Have an idea? Open an issue or discussion with:
- Clear description of the feature
- Use case/motivation
- Possible implementation approach

### 🔧 Submit a Fix

Ready to contribute code? Here's how:

1. **Fork** the repository
2. **Create a branch** for your fix: `git checkout -b fix/your-fix-name`
3. **Make changes** and test thoroughly
4. **Commit** with clear message: `git commit -m "Fix: description"`
5. **Push** to your fork: `git push origin fix/your-fix-name`
6. **Open a Pull Request** with description of changes

### 📝 Improve Documentation

Documentation improvements are always welcome!
- Fix typos
- Clarify explanations
- Add examples
- Update outdated info

---

## Development Setup

```bash
# Clone the repo
git clone https://github.com/harishrajoria/BeastNPU
cd BeastNPU

# No special dependencies - just Python 3.10+
# Ready to start!
```

## Code Style

- Follow PEP 8 conventions
- Clear, descriptive variable names
- Comment complex logic
- Keep functions focused and small

## Testing

Please test your changes:
```bash
# Test API
python npu_api_server.py

# Test model manager
python model_manager.py list
```

## Pull Request Checklist

- [ ] Code follows PEP 8 style
- [ ] No breaking changes without discussion
- [ ] Documentation updated if needed
- [ ] Tested on Intel Core Ultra NPU
- [ ] Commit messages are clear

---

## Questions?

- Open a GitHub Discussion
- Check existing issues first
- Look at SETUP_GUIDE.md for common issues

---

**Thank you for contributing to BeastNPU!** 🔥
