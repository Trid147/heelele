
# Heelele - Username Search OSINT Tool

[![PyPI version](https://img.shields.io/pypi/v/heelele.svg)](https://pypi.org/project/heelele/)
[![Python versions](https://img.shields.io/pypi/pyversions/heelele.svg)](https://pypi.org/project/heelele/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/Trid147/heelele.svg)](https://github.com/Trid147/heelele/stargazers)

Heelele is a flexible, asynchronous, console-based Open Source Intelligence tool with a focus on the CIS space.

![heelele](assets/demo.gif)

## Summary
Heelele instantly checks links with username inside existence on widely visited CIS sites and returns the results.

**Heelele does:**
* Retrieve information via asynchronous HTTP GET requests
* Run on python3
* Work completely silently

## Supported Sites
| Site | Work | Metadata | Avatar |
|:----:|:----:|:--------:|:------:|
|VKontakte|Yes|Yes|Yes|
|GitHub|Yes|Yes|Yes|
|Telegram|Yes|Yes|Yes|
|Odnoklassniki|Yes|Yes|Yes|
|YouTube|Yes|Yes|Yes|
|Codeforces|Yes|Yes|Yes|
|Instagram|Yes|Yes|Yes|
|Facebook|Yes|Yes|Yes|
|Habr|Yes|Yes|Yes|
|Pikabu|Yes|Yes|Yes|
|Kwork|Yes|Yes|Yes|
|VC RU|Yes|Yes|Yes|
|Drive2|Yes|Yes|Yes|
|Boosty|Yes|Yes|Yes|
|DTF|Yes|Yes|Yes|
|Twitter|Yes|Yes|No|
|Reddit|Yes|Yes|Yes|
|Snapchat|Yes|Yes|Yes|
|Pinterest|Yes|Yes|Yes|
|Threads|Yes|Yes|Yes|
|Linkedin|Yes|Yes|No|
|TikTok|Yes|Yes|No|
|Tumblr|Yes|Yes|Yes|
|Steam|Yes|Yes|Yes|
|Gravatar|Yes|Yes|Yes|
|Profi|Yes|Yes|Yes|
|Chess|Yes|Yes|Yes|
|GitLab|Yes|Yes|Yes|
|SoundCloud|Yes|Yes|Yes|
|Twitch|Yes|Yes|Yes|

## Installation
### With pipx
```bash
pipx install git+https://github.com/trid147/heelele.git
pipx ensurepath
source ~/.bashrc
```

### With PyPI
```bash
pip3 install heelele
```

### Updating
```bash
pipx upgrade heelele
# or
pip install --upgrade heelele
```

### From GitHub
```bash
git clone https://github.com/trid147/heelele.git
cd heelele
python3 -m venv .venv
source .venv/bin/activate
```

## Command example

### Basic scan
```bash
heelele superdude -m
```

### Deep scan & Export to JSON
```bash
heelele superdude -d -m -o results.json
```

### Scan with Tor
```bash
# Requires active Tor daemon or Tor Browser
heelele superdude --tor
```

### Scan with proxy
```bash
heelele superdude --proxy http://127.0.0.1:8080
```

### Help command
```bash
heelele --help
```

![heelele](assets/help.png)

## Contributing

Contributions are welcome! The easiest way to help is by adding new websites or fixing old ones.

### How to add a new site:
1. Fork the repository and create a new branch (`git checkout -b add-sitename`).
2. Open `src/heelele/modules/username/sites.json`.
3. Add a new entry following the existing format:
```json
"example_site": {
    "url": "https://example.com/{username}",
    "error_type": "status_code",
    "extract": {
        "name": "span.p-name",
        "bio": "div.p-note",
        "location": "span.p-label",
        "avatar": "meta:og:image"
    }
}
```
4. Test your changes locally (`heelele testuser`) to make sure there are no false positives.
5. Open a **Pull Request**!

## Future Roadmap
* [x] Metadata extraction
* [x] Structured output formats
* [x] Proxy & Tor support
* [x] Avatar hash matching
* [ ] Cyrillic-to-Latin transliteration
* [ ] Phone number module

## License
[MIT](LICENSE)

Educational purposes only.