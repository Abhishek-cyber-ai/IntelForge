# 🔍 IntelForge — Professional Information Gathering Tool

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Author-Rampariya%20Abhishek-red?style=for-the-badge"/>
</p>

> **IntelForge** is an enterprise-grade, real-time intelligence gathering tool built for security professionals, penetration testers, and researchers. It consolidates multiple OSINT capabilities — IP geolocation, email header forensics, phone validation, port scanning, username enumeration, and web analysis — into a single, unified CLI interface.

---

## 📋 Table of Contents

- [Features](#-features)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [API Keys Setup](#-api-keys-setup)
- [Usage](#-usage)
- [Module Overview](#-module-overview)
- [Supported Platforms (Username OSINT)](#-supported-platforms-username-osint)
- [Output & Reports](#-output--reports)
- [Legal Disclaimer](#%EF%B8%8F-legal-disclaimer)
- [Author](#-author)

---

## ✨ Features

| Module | Description |
|---|---|
| 📧 **Email Header Analysis** | Parse full email headers, extract IPs, check SPF / DKIM / DMARC, and run threat intelligence |
| 📸 **Instagram Intelligence** | Gather public profile data and metadata from Instagram accounts |
| 👤 **Username OSINT** | Cross-platform username enumeration across 40+ websites simultaneously |
| 🌐 **IP Geolocation & Threat Intel** | Multi-source geolocation, ISP info, reverse DNS, proxy/VPN detection, and AbuseIPDB scoring |
| 📱 **Phone Number Intelligence** | International phone validation, carrier lookup, timezone, and number-type detection |
| 🔌 **Port Scanner** | Multi-threaded port scanner with service detection, security recommendations, and custom ranges |
| 🕸️ **Web Intelligence** | Security header analysis, technology detection, meta tag extraction, and link/email harvesting |
| 🧪 **Test Data Generator** | Generate realistic fake identity datasets for compliance and QA testing |
| ⚡ **Network Speed Test** | Real-time ping, download speed measurement using Cloudflare endpoints |

---

## 📦 Requirements

- Python 3.8 or higher
- pip (Python package manager)
- Internet connection

### Dependencies

IntelForge auto-installs all required packages on first run. Alternatively, install manually:

```bash
pip install requests python-whois phonenumbers dnspython shodan colorama
```

---

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/IntelForge.git

# Navigate to the project directory
cd IntelForge

# Run the tool (dependencies will auto-install)
python IntelForge.py
```

> On first launch, if no API keys are detected, you will be prompted to configure them interactively. Keys are saved locally to `api_keys.env`.

---

## 🔑 API Keys Setup

IntelForge works with **free-tier API keys** from the following services. Most modules function without keys using fallback endpoints, but API keys unlock deeper intelligence and higher request limits.

| Service | Purpose | Free Tier | Link |
|---|---|---|---|
| AbuseIPDB | IP abuse reputation scoring | 1,000 queries/day | [Register](https://www.abuseipdb.com/register) |
| VirusTotal | Malware / IP / URL scanning | 4 requests/min | [Register](https://www.virustotal.com/gui/join-us) |
| Shodan | Internet-connected device search | Limited | [Register](https://account.shodan.io/register) |
| NumVerify | Phone number validation | 100 requests/month | [Register](https://numverify.com/product) |
| Hunter.io | Email finder / verifier | 25 searches/month | [Register](https://hunter.io/users/sign_up) |
| IPGeolocation | IP geolocation data | 1,000 requests/day | [Register](https://ipgeolocation.io/) |

### Setting API Keys via Environment Variables (Recommended)

**Linux / macOS:**
```bash
export SHODAN_API_KEY="your_key_here"
export VIRUSTOTAL_API_KEY="your_key_here"
export ABUSEIPDB_API_KEY="your_key_here"
export NUMVERIFY_API_KEY="your_key_here"
```

**Windows (PowerShell):**
```powershell
$env:SHODAN_API_KEY="your_key_here"
$env:VIRUSTOTAL_API_KEY="your_key_here"
$env:ABUSEIPDB_API_KEY="your_key_here"
```

### Setting via `api_keys.env` file

```ini
# api_keys.env
SHODAN_API_KEY=your_key_here
VIRUSTOTAL_API_KEY=your_key_here
ABUSEIPDB_API_KEY=your_key_here
NUMVERIFY_API_KEY=your_key_here
```

Load the file:
```bash
set -a && source api_keys.env && set +a
```

---

## 🖥️ Usage

```bash
python IntelForge.py
```

On launch, the tool displays your hostname, local IP, public IP, and live network speed. You are then presented with the main intelligence menu:

```
╔══════════════════════════════════════════════════════════════════╗
║                         INTELLIGENCE MENU                        ║
╠══════════════════════════════════════════════════════════════════╣
║  1. Email Header Analysis + Threat Intelligence                  ║
║  2. Instagram Intelligence Gathering                             ║
║  3. Cross-Platform Username Investigation (50+ sites)            ║
║  4. Advanced IP Geolocation + Threat Intel                       ║
║  5. Phone Number Validation + Carrier Info                       ║
║  6. Professional Port Scanner + Service Detection                ║
║  7. Web Intelligence + Security Header Analysis                  ║
║  8. Test Data Generator (Compliance Testing)                     ║
║  9. Exit                                                         ║
╚══════════════════════════════════════════════════════════════════╝
```

Enter the option number and follow the on-screen prompts.

---

## 🧩 Module Overview

### 1. Email Header Analysis
- Paste raw email headers directly into the terminal
- Extracts: From, To, Subject, Date, Message-ID, Return-Path, all `Received` hops
- Validates **SPF**, **DKIM**, and **DMARC** records
- Extracts all embedded IP addresses and checks each against threat intelligence feeds
- Reports spam scores from `X-Spam-Status` headers

### 2. Instagram Intelligence
- Fetches public profile metadata from Instagram
- Supports fallback methods if the primary API is rate-limited

### 3. Username OSINT (Cross-Platform)
- Checks a given username across **40+ platforms** concurrently using multithreading
- Platforms include: Twitter, GitHub, Reddit, YouTube, LinkedIn, TikTok, Instagram, Pinterest, Twitch, Medium, Dev.to, Telegram, Steam, Dribbble, Behance, SoundCloud, Replit, Codepen, Kaggle, and more
- Results can be exported to a timestamped `.txt` report

### 4. IP Geolocation & Threat Intelligence
- Queries multiple free geolocation sources (ip-api.com, ipwho.is)
- Reports: Country, Region, City, ZIP, Coordinates, ISP, ASN, Reverse DNS
- Flags: Mobile connection, Proxy/VPN, Hosting provider
- Runs full AbuseIPDB check with recent abuse reports

### 5. Phone Number Intelligence
- Validates phone numbers using the `phonenumbers` library (offline)
- Outputs: International/National/E.164 format, country, carrier, timezone, number type (mobile vs. landline)
- Optional online enrichment via NumVerify API

### 6. Port Scanner
- Covers common ports across Web, Database, Remote Access, Email, File Transfer, and Security categories
- Three scan modes: Quick (50 ports), Full (200+ ports), Custom range
- Multi-threaded (up to 50 concurrent threads) for fast results
- Generates security recommendations for dangerous open ports (e.g., Telnet, RDP, MySQL)
- Saves results to a timestamped `.txt` report

### 7. Web Intelligence
- Fetches and parses any public URL
- Extracts: page title, meta description/keywords/author, Open Graph tags, Twitter Card tags
- Analyzes HTTP security headers (HSTS, CSP, X-Frame-Options, etc.)
- Harvests emails and links from page content

### 8. Test Data Generator
- Generates synthetic identity data for testing and compliance (QA, GDPR compliance tests)
- Fields: Name, username, email, phone, address, company, job, DOB, password
- Supports bulk generation to CSV

---

## 🌐 Supported Platforms (Username OSINT)

Twitter • GitHub • Reddit • YouTube • Instagram • Facebook • LinkedIn • TikTok • Pinterest • Twitch • Spotify • Medium • Dev.to • HackerNews • Keybase • Telegram • Discord • Steam • Snapchat • Tumblr • Flickr • Dribbble • Behance • SoundCloud • Mixcloud • Vimeo • Patreon • Fiverr • Upwork • ProductHunt • AngelList • GitLab • Bitbucket • StackOverflow • Quora • Pastebin • Replit • Codepen • Kaggle • HackerRank

---

## 📁 Output & Reports

IntelForge saves investigation results to the working directory. File naming follows this convention:

| Module | Output Filename Example |
|---|---|
| Username OSINT | `username_intel_johndoe_1718000000.txt` |
| Port Scan | `portscan_192.168.1.1_1718000000.txt` |
| Test Data (bulk) | `test_identities_50_1718000000.csv` |
| Test Data (single) | `test_identity_1718000000.txt` |

---

## ⚖️ Legal Disclaimer

> **IntelForge is intended for authorized security research, penetration testing, and educational use only.**
>
> - **Only scan targets you have explicit permission to test.**
> - Unauthorized port scanning, data scraping, or intelligence gathering on systems you do not own may violate local, national, and international laws including the Computer Fraud and Abuse Act (CFAA), GDPR, and similar regulations.
> - The author assumes **no liability** for misuse of this tool.
> - The Test Data Generator produces synthetic data for **development and compliance testing only** — not for fraud or impersonation.

---

## 👤 Author

**Rampariya Abhishek**

Built with ❤️ for the cybersecurity and OSINT community.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub — it helps others discover the tool!
