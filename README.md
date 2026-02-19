# WebEnum - Web Enumeration Tool

A comprehensive web enumeration and reconnaissance tool with a graphical user interface (GUI) built using Python and Tkinter. WebEnum automates the discovery of web server information, internal links, directories, subdomains, and technologies.

## Features

### Core Enumeration Capabilities
- **DNS Lookup**: Resolve hostnames to IP addresses and perform reverse DNS lookups
- **HTTP Fingerprinting**: Detect web server, technologies, and security headers
- **Web Crawling**: Discover internal and external links on target websites
- **robots.txt & Sitemap Parsing**: Extract paths from robots.txt and URLs from sitemap.xml
- **Directory Enumeration**: Discover common directories and files using wordlists
- **Subdomain Enumeration**: Identify common subdomains of target domain

### User Interface
- **Home Tab**: Configure target URL and scan options
- **Progress Tab**: Real-time scan progress and detailed logging
- **Results Tab**: Organized results with tabbed categories (headers, links, directories, subdomains)

### Export Capabilities
- **JSON Export**: Machine-readable format for programmatic use
- **HTML Report**: Professional, styled HTML reports with all findings

## Project Structure

```
WebEnum/
├── main.py                          # Application entry point
├── pyproject.toml                   # Project dependencies
├── .gitignore                       # Git ignore patterns
├── README.md                        # This file
│
├── app/
│   ├── __init__.py                  # App package
│   ├── config.py                    # Configuration and constants
│   ├── models.py                    # Data models (ScanTarget, ScanResult, Finding)
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── validators.py            # URL validation and normalization
│   │   ├── formatters.py            # Result formatting utilities
│   │   └── threading_utils.py       # Thread-safe queue helpers
│   │
│   ├── core/                        # Core scanning modules
│   │   ├── __init__.py
│   │   ├── http_client.py           # HTTP requests with retry logic
│   │   ├── dns_lookup.py            # DNS/IP resolution
│   │   ├── fingerprint.py           # Server detection and tech identification
│   │   ├── crawler.py               # Web crawler for link discovery
│   │   ├── dir_enum.py              # Directory enumeration
│   │   ├── robots_sitemap.py        # robots.txt and sitemap parsing
│   │   ├── subdomain_enum.py        # Subdomain enumeration
│   │   └── scanner.py               # Main orchestrator
│   │
│   ├── reporting/
│   │   ├── __init__.py
│   │   ├── json_report.py           # JSON export
│   │   ├── html_report.py           # HTML report generation
│   │   └── templates/
│   │       └── report_template.html # HTML template
│   │
│   └── ui/
│       ├── __init__.py
│       ├── app_window.py            # Main window
│       ├── views/
│       │   ├── __init__.py
│       │   ├── home_view.py         # URL input and options
│       │   ├── progress_view.py     # Progress and logs
│       │   └── results_view.py      # Results display
│       └── widgets/
│           ├── __init__.py
│           ├── log_console.py       # Scrollable log widget
│           └── results_table.py     # Table widget
│
├── data/
│   └── wordlists/
│       ├── dirs_small.txt           # Directory wordlist
│       └── subdomains_small.txt     # Subdomain wordlist
│
├── reports/                         # Generated scan reports
│   └── .gitkeep
│
└── tests/
    ├── __init__.py
    ├── conftest.py                  # Test fixtures
    ├── test_validators.py           # URL validator tests
    ├── test_http_client.py          # HTTP client tests
    ├── test_dns_lookup.py           # DNS resolution tests
    ├── test_fingerprint.py          # Fingerprinting tests
    ├── test_crawler.py              # Crawler tests
    ├── test_dir_enum.py             # Directory enum tests
    ├── test_robots_sitemap.py       # Robots/sitemap tests
    ├── test_scanner.py              # Scanner tests
    ├── test_json_report.py          # JSON report tests
    └── test_html_report.py          # HTML report tests
```

## Installation

### Requirements
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. **Clone or extract the project**
   ```bash
   cd WebEnum
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r pyproject.toml
   # Or using pip with the project configuration:
   pip install -e ".[dev]"  # includes development dependencies
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

## Usage

### Basic Usage

1. **Launch the application**
   ```bash
   python main.py
   ```

2. **Enter target URL**
   - In the "Home" tab, enter the target website URL (e.g., `https://example.com`)
   - The URL will be automatically validated and normalized

3. **Configure scan options**
   - Check/uncheck desired enumeration modules:
     - **DNS Lookup**: Resolve IP address
     - **Fingerprinting**: Detect technologies
     - **Parse robots.txt & sitemap**: Extract indexed paths
     - **Crawl Internal Links**: Discover website structure
     - **Directory Enumeration**: Find common directories
     - **Subdomain Enumeration**: Discover subdomains (slow)

4. **Start scan**
   - Click "Start Scan" button
   - Monitor progress in the "Progress" tab
   - View results in the "Results" tab as they're discovered

5. **Export results**
   - Export to JSON or HTML format
   - Results are automatically saved to the `reports/` directory

### Advanced Features

#### Custom Wordlists
Replace the default wordlists in `data/wordlists/`:
- `dirs_small.txt` - Directory list (one per line)
- `subdomains_small.txt` - Subdomain list (one per line)

#### Configuration
Edit `app/config.py` to customize:
- HTTP timeout settings
- Maximum crawl depth
- Threading options
- UI dimensions

## API Usage (Programmatic)

You can also use WebEnum as a library:

```python
from app.models import ScanTarget
from app.core.scanner import Scanner

# Create a scan target
target = ScanTarget(
    url="https://example.com",
    dns_enabled=True,
    crawl_enabled=True,
    dir_enum_enabled=True,
)

# Create scanner
scanner = Scanner(target)

# Run scan
results = scanner.scan()

# Access results
print(f"Found IPs: {results.ip_addresses}")
print(f"Found directories: {results.found_directories}")
print(f"Found technologies: {results.technologies}")
```

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_validators.py -v
```

## Architecture

### Design Patterns
- **MVC Pattern**: Separation of UI (views), business logic (core), and data (models)
- **Observer Pattern**: Progress callbacks for real-time updates
- **Strategy Pattern**: Pluggable enumeration modules
- **Factory Pattern**: Report generation

### Threading
- Scans run in background threads to prevent UI blocking
- Thread-safe queue for communication between scanner and GUI
- Progress callbacks update UI in real-time

## Dependencies

- **requests**: HTTP client with retry logic
- **dnspython**: DNS resolution utilities
- **lxml**: HTML/XML parsing
- **python-dotenv**: Environment variable management
- **pytest**: Testing framework (dev)
- **pytest-cov**: Coverage reporting (dev)

## Configuration

### HTTP Client Settings
```python
DEFAULT_TIMEOUT = 10.0          # Request timeout in seconds
DEFAULT_RETRIES = 3             # Number of retries on failure
USER_AGENT = "WebEnum/1.0"      # User agent string
```

### Crawling Settings
```python
MAX_CRAWL_DEPTH = 2             # Maximum crawl depth
MAX_CRAWL_LINKS = 500           # Maximum links to crawl
```

### Threading
```python
MAX_THREADS = 5                 # Maximum worker threads
QUEUE_TIMEOUT = 30              # Queue operation timeout
```

## Error Handling

The tool includes comprehensive error handling:
- Invalid URL detection and normalization
- Network timeout handling
- Graceful degradation when modules fail
- Detailed error logging in the Progress tab

## Legal Notice

⚠️ **Important**: This tool is for authorized security testing and research purposes only. Always ensure you have explicit permission from the website owner before scanning. Unauthorized scanning may violate laws in your jurisdiction.

## Contributing

To contribute improvements:

1. Create a feature branch
2. Implement your changes with tests
3. Ensure all tests pass
4. Submit a pull request

## License

This project is provided as-is for educational and authorized security testing purposes.

## Troubleshooting

### Issues Running the Application

**"Module not found" errors**
- Ensure all dependencies are installed: `pip install -e .`
- Verify you're using the correct Python version (3.8+)
- Try reinstalling in a fresh virtual environment

**Scan takes too long**
- Reduce MAX_CRAWL_LINKS in config.py
- Disable subdomain enumeration for faster scans
- Increase DEFAULT_TIMEOUT if network is slow

**GUI doesn't respond during scan**
- This is normal - the progress bar shows status
- Scans run in background threads

**No results found**
- Verify target URL is accessible
- Check firewall/proxy settings
- Ensure network connectivity
- Verify wordlist files exist in data/wordlists/

## Support

For issues and questions:
1. Check the troubleshooting section above
2. Review test cases for usage examples
3. Check configuration options in app/config.py
4. Review detailed logging in the Progress tab

## Version History

### v1.0.0 (Current)
- Initial release
- Complete enumeration suite
- GUI with real-time progress
- JSON and HTML reporting
- Comprehensive test coverage

---

**Created**: February 2026  
**Status**: Production Ready  
**Python Version**: 3.8+
