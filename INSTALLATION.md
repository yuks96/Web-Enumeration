# WebEnum Installation Guide

## Quick Start

### Step 1: Verify Requirements
- Python 3.8 or higher
- pip (Python package manager)
- macOS, Linux, or Windows

### Step 2: Install Dependencies

```bash
# Navigate to project directory
cd /path/to/WebEnum

# Install dependencies
pip install -r requirement.txt
```

Or using the development setup:

```bash
pip install -e .
```

### Step 3: Run Verification

```bash
python verify_setup.py
```

### Step 4: Launch Application

```bash
python main.py
```

## Detailed Installation

### macOS

```bash
# Install Python 3.8+ (if not already installed)
brew install python3

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirement.txt

# Run application
python main.py
```

### Linux (Ubuntu/Debian)

```bash
# Install Python 3.8+ and dependencies
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirement.txt

# Run application
python main.py
```

### Windows

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirement.txt

# Run application
python main.py
```

## Dependencies Installation

### Required Packages
- **requests** (2.28.0+) - HTTP client
- **dnspython** (2.3.0+) - DNS resolution
- **lxml** (4.9.0+) - HTML/XML parsing
- **python-dotenv** (0.21.0+) - Environment configuration

### Development Packages (Optional)
```bash
pip install pytest pytest-cov pytest-mock black flake8 mypy
```

## Troubleshooting

### ImportError: No module named 'tkinter'

**macOS:**
```bash
# tkinter usually included with Python
python3 -m pip install --upgrade pip
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
```

**Windows:**
Tkinter is included with Python. Reinstall Python and select "tcl/tk and IDLE" option.

### "ModuleNotFoundError: No module named 'app'"

The Python path must include the project root:

```bash
# Make sure you're in the WebEnum directory
cd /path/to/WebEnum

# Run with explicit Python path
PYTHONPATH=. python main.py

# Or on Windows:
set PYTHONPATH=.
python main.py
```

### requests/lxml not found

```bash
# Reinstall requirements
pip uninstall -y requests lxml dnspython python-dotenv
pip install -r requirement.txt

# Or verify they're in the correct environment
pip list | grep -E "requests|lxml|dnspython"
```

### Virtual Environment Issues

If you have issues with the virtual environment:

```bash
# Remove and recreate
rm -rf venv
python3 -m venv venv
source venv/bin/activate

# Reinstall packages
pip install -r requirement.txt
```

## Verification Steps

After installation, verify everything works:

```bash
# 1. Check Python syntax
python -m py_compile main.py
python -m py_compile app/models.py

# 2. Run verification script
python verify_setup.py

# 3. Try importing modules
python -c "from app.models import ScanTarget; print('✓ Imports OK')"

# 4. Run a simple test
pytest tests/test_validators.py -v
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_validators.py -v

# Run specific test
pytest tests/test_validators.py::TestURLValidator::test_valid_url -v
```

## Configuration

Edit `app/config.py` to customize settings:

```python
# HTTP timeout in seconds
DEFAULT_TIMEOUT = 10.0

# Maximum crawl depth
MAX_CRAWL_DEPTH = 2

# Thread pool size
MAX_THREADS = 5

# Window size
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
```

Or create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

## File Permissions (Linux/macOS)

Make the main script executable:

```bash
chmod +x main.py
./main.py  # Run directly
```

## Using in Docker (Optional)

Create a `Dockerfile` in project root:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirement.txt .
RUN pip install -r requirement.txt

COPY . .

CMD ["python", "main.py"]
```

Build and run:

```bash
docker build -t webenum .
docker run -it --rm -e DISPLAY=host.docker.internal:0 webenum
```

## IDE Setup

### VS Code

Create `.vscode/settings.json`:

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "editor.formatOnSave": true,
    "python.formatting.provider": "black"
}
```

### PyCharm

1. Open project
2. Go to Preferences > Project > Python Interpreter
3. Click gear icon > Add
4. Select "Existing Environment"
5. Navigate to `venv/bin/python`

## Next Steps

1. Read [README.md](README.md) for usage instructions
2. Check example code in tests/
3. Configure wordlists in data/wordlists/
4. Customize settings in app/config.py

## Support

If you encounter issues:

1. Run `python verify_setup.py`
2. Check output for specific errors
3. Review troubleshooting section above
4. Check file permissions (on Linux/macOS)
5. Try in a fresh virtual environment
6. Review detailed logs in the application's Progress tab

## Uninstall

To completely remove WebEnum:

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv

# Remove project directory (if desired)
rm -rf /path/to/WebEnum
```

---

**Last Updated**: February 2026  
**Version**: 1.0.0
