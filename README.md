<h1 align="center">ReviewDigest</h1>

<p align="center">Pulls recent App Store customer reviews via Apple's public RSS feed and prints a digest (rating, title, author,…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Pulls recent App Store customer reviews via Apple's public RSS feed and prints a digest (rating, title, author, snippet). Play Store has no public feed — that side needs the Google Play Developer API (noted below). Stdlib only (urllib).

## Usage

```bash
python3 review_digest.py <appstore_numeric_id> [--country us] [--limit 15]
python3 review_digest.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## About

**ReviewDigest** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
