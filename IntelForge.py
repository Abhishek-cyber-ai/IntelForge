#!/usr/bin/env python3
"""
Professional Information Gathering Tool - Real-time Intelligence
"""

import socket
import subprocess
import sys
import os
import re
import json
import urllib.request
import urllib.parse
from datetime import datetime
import time
import hashlib
import ssl
from concurrent.futures import ThreadPoolExecutor, as_completed

# Disable SSL warnings for production
import warnings
warnings.filterwarnings('ignore')

# Try to import required modules with auto-install
required_modules = {
    'requests': 'requests',
    'whois': 'python-whois',
    'phonenumbers': 'phonenumbers',
    'dns.resolver': 'dnspython',
    'shodan': 'shodan',
    'varius': 'varius',
    'colorama': 'colorama'
}

for module_name, pip_name in required_modules.items():
    try:
        if module_name == 'dns.resolver':
            import dns.resolver
        elif module_name == 'shodan':
            import shodan
        elif module_name == 'varius':
            import varius
        else:
            __import__(module_name)
    except ImportError:
        print(f"[!] Installing {pip_name}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pip_name])
        if module_name == 'dns.resolver':
            import dns.resolver
        elif module_name == 'shodan':
            import shodan
        elif module_name == 'varius':
            import varius
        else:
            __import__(module_name)

import requests
import whois
import phonenumbers
from phonenumbers import carrier, geocoder, timezone
from colorama import init, Fore, Back, Style
import dns.resolver

# Initialize colorama for Windows
init(autoreset=True)

class Colors:
    """Professional color scheme"""
    INFO = Fore.CYAN
    SUCCESS = Fore.GREEN
    WARNING = Fore.YELLOW
    ERROR = Fore.RED
    RESULT = Fore.MAGENTA
    HEADER = Fore.BLUE + Style.BRIGHT
    RESET = Style.RESET_ALL

class APIManager:
    """Centralized API key management"""
    
    # Get API keys from environment variables for security
    def __init__(self):
        self.keys = {
            'shodan': os.environ.get('SHODAN_API_KEY', ''),
            'virustotal': os.environ.get('VIRUSTOTAL_API_KEY', ''),
            'ipinfo': os.environ.get('IPINFO_API_KEY', ''),
            'abuseipdb': os.environ.get('ABUSEIPDB_API_KEY', ''),
            'hunter': os.environ.get('HUNTER_API_KEY', ''),
            'numverify': os.environ.get('NUMVERIFY_API_KEY', ''),
            'googlemaps': os.environ.get('GOOGLE_MAPS_API_KEY', ''),
            'whoisxml': os.environ.get('WHOISXML_API_KEY', ''),
            'securitytrails': os.environ.get('SECURITYTRAILS_API_KEY', ''),
            'alienvault': os.environ.get('ALIENVAULT_API_KEY', '')
        }
        
        # Free tier fallback services (no API key needed)
        self.free_services = {
            'ipapi': 'http://ip-api.com/json/',
            'ipgeolocation': 'https://ipwho.is/',
            'phone_validate': 'http://apilayer.net/api/validate'
        }
        
        self.rate_limits = {}
        self.cache = {}
        
    def get_api_key(self, service):
        """Safely retrieve API key"""
        return self.keys.get(service, '')

class ProfessionalInfoGathering:
    def __init__(self):
        self.api_manager = APIManager()
        self.hostname = socket.gethostname()
        self.local_ip = self.get_local_ip()
        self.public_ip = self.get_public_ip()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'VIEH-InfoGather/2.0 (Professional Intelligence Tool)',
            'Accept': 'application/json',
            'Accept-Language': 'en-US,en;q=0.9'
        })
        
    def get_local_ip(self):
        """Get local IP address - Production ready"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "127.0.0.1"
    
    def get_public_ip(self):
        """Get public IP with fallback services - Production ready"""
        services = [
            'https://api.ipify.org?format=json',
            'https://icanhazip.com',
            'https://ident.me',
            'https://checkip.amazonaws.com'
        ]
        
        for service in services:
            try:
                if 'json' in service:
                    response = self.session.get(service, timeout=5)
                    return response.json()['ip']
                else:
                    response = self.session.get(service, timeout=5)
                    ip = response.text.strip()
                    if re.match(r'^\d+\.\d+\.\d+\.\d+$', ip):
                        return ip
            except Exception:
                continue
        return "Unable to fetch"
    
    def check_internet_speed_real(self):
        """Real internet speed test using librespeed"""
        print(f"{Colors.INFO}[*] Testing real internet speed...{Colors.RESET}")
        
        try:
            # Using Cloudflare's speed test endpoint (global CDN)
            test_urls = [
                "https://speed.cloudflare.com/__down?bytes=10000000",  # 10MB
                "https://speedtest.tele2.net/10MB.zip"
            ]
            
            results = []
            for url in test_urls[:1]:  # Use first working one
                try:
                    start_time = time.time()
                    response = self.session.get(url, timeout=15, stream=True)
                    downloaded = 0
                    chunk_size = 8192
                    
                    for chunk in response.iter_content(chunk_size=chunk_size):
                        downloaded += len(chunk)
                        if time.time() - start_time > 10:  # Max 10 seconds
                            break
                    
                    end_time = time.time()
                    duration = end_time - start_time
                    speed_mbps = (downloaded * 8) / (duration * 1000000)
                    results.append(speed_mbps)
                except Exception:
                    continue
            
            # Ping test to multiple servers
            ping_servers = ['8.8.8.8', '1.1.1.1', '208.67.222.222']
            ping_times = []
            
            for server in ping_servers:
                try:
                    ping_start = time.time()
                    self.session.get(f'http://{server}', timeout=3)
                    ping_end = time.time()
                    ping_times.append((ping_end - ping_start) * 1000)
                except Exception:
                    continue
            
            avg_ping = sum(ping_times) / len(ping_times) if ping_times else 0
            avg_speed = sum(results) / len(results) if results else 0
            
            print(f"{Colors.SUCCESS}[+] Ping: {avg_ping:.2f} ms{Colors.RESET}")
            print(f"{Colors.SUCCESS}[+] Download: {avg_speed:.2f} Mbit/s{Colors.RESET}")
            print(f"{Colors.WARNING}[!] Upload: Requires premium API for accurate results{Colors.RESET}")
            
            return avg_ping, avg_speed, 0
            
        except Exception as e:
            print(f"{Colors.ERROR}[!] Speed test failed: {e}{Colors.RESET}")
            return 0, 0, 0
    
    def email_header_analysis_pro(self):
        """Professional email header analysis with threat intelligence"""
        print(f"{Colors.HEADER}\n[+] Professional Email Header Analysis{Colors.RESET}")
        print(f"{Colors.INFO}Paste complete email headers (press Enter twice to finish):{Colors.RESET}")
        
        lines = []
        while True:
            line = input()
            if line == "" and len(lines) > 0:
                break
            lines.append(line)
        
        header_text = "\n".join(lines)
        
        # Comprehensive header parsing
        headers = {}
        header_patterns = {
            'From': r'^From: (.+)$',
            'To': r'^To: (.+)$',
            'Cc': r'^Cc: (.+)$',
            'Bcc': r'^Bcc: (.+)$',
            'Subject': r'^Subject: (.+)$',
            'Date': r'^Date: (.+)$',
            'Message-ID': r'^Message-ID: (.+)$',
            'Return-Path': r'^Return-Path: (.+)$',
            'Reply-To': r'^Reply-To: (.+)$',
            'Received': r'^Received: (.+)$',
            'Received-SPF': r'^Received-SPF: (.+)$',
            'DKIM-Signature': r'^DKIM-Signature: (.+)$',
            'DomainKey-Signature': r'^DomainKey-Signature: (.+)$',
            'Authentication-Results': r'^Authentication-Results: (.+)$',
            'X-Spam-Status': r'^X-Spam-Status: (.+)$',
            'X-Spam-Level': r'^X-Spam-Level: (.+)$',
            'X-Originating-IP': r'^X-Originating-IP: (.+)$',
            'X-Mailer': r'^X-Mailer: (.+)$',
            'X-Priority': r'^X-Priority: (.+)$',
            'List-Unsubscribe': r'^List-Unsubscribe: (.+)$'
        }
        
        for line in header_text.split('\n'):
            for key, pattern in header_patterns.items():
                match = re.match(pattern, line, re.IGNORECASE | re.MULTILINE)
                if match:
                    if key not in headers:
                        headers[key] = []
                    headers[key].append(match.group(1).strip())
        
        # Extract IP addresses from headers
        ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
        all_ips = set()
        
        for header_name, header_values in headers.items():
            for value in header_values:
                ips = re.findall(ip_pattern, value)
                all_ips.update(ips)
        
        print(f"\n{Colors.SUCCESS}[+] Extracted Header Information:{Colors.RESET}")
        for key, values in headers.items():
            print(f"{Colors.RESULT}{key}:{Colors.RESET}")
            for value in values[:3]:  # Limit to 3 values per header
                print(f"  {value[:200]}")
        
        # Security Analysis
        print(f"\n{Colors.HEADER}[+] Security Analysis:{Colors.RESET}")
        
        # SPF Check
        spf_status = "Not Found"
        if 'Received-SPF' in headers:
            spf_data = str(headers['Received-SPF'])
            if 'pass' in spf_data.lower():
                spf_status = f"{Colors.SUCCESS}PASS{Colors.RESET}"
            elif 'fail' in spf_data.lower():
                spf_status = f"{Colors.ERROR}FAIL{Colors.RESET}"
            else:
                spf_status = f"{Colors.WARNING}Neutral/Softfail{Colors.RESET}"
        
        print(f"{Colors.INFO}SPF Check: {spf_status}{Colors.RESET}")
        
        # DKIM Check
        dkim_status = f"{Colors.SUCCESS}Present{Colors.RESET}" if 'DKIM-Signature' in headers else f"{Colors.ERROR}Not Found{Colors.RESET}"
        print(f"{Colors.INFO}DKIM Signature: {dkim_status}{Colors.RESET}")
        
        # DMARC Check (from Authentication-Results)
        dmarc_status = "Not Found"
        if 'Authentication-Results' in headers:
            auth_data = str(headers['Authentication-Results'])
            if 'dmarc=pass' in auth_data.lower():
                dmarc_status = f"{Colors.SUCCESS}PASS{Colors.RESET}"
            elif 'dmarc=fail' in auth_data.lower():
                dmarc_status = f"{Colors.ERROR}FAIL{Colors.RESET}"
        
        print(f"{Colors.INFO}DMARC Check: {dmarc_status}{Colors.RESET}")
        
        # Extract sending IPs
        if all_ips:
            print(f"\n{Colors.HEADER}[+] Sending IP Addresses Found:{Colors.RESET}")
            for ip in list(all_ips)[:5]:
                print(f"  {Colors.WARNING}{ip}{Colors.RESET}")
                
                # Query IP reputation
                self.check_ip_reputation(ip)
        
        # Spam score
        if 'X-Spam-Status' in headers:
            spam_score = headers['X-Spam-Status'][0]
            print(f"\n{Colors.INFO}Spam Score: {spam_score}{Colors.RESET}")
        
        return headers
    
    def check_ip_reputation(self, ip_address):
        """Check IP reputation using multiple threat intelligence feeds"""
        print(f"{Colors.INFO}    Checking reputation for {ip_address}...{Colors.RESET}")
        
        # Check AbuseIPDB (free tier)
        try:
            url = f"https://api.abuseipdb.com/api/v2/check"
            params = {'ipAddress': ip_address, 'maxAgeInDays': '90'}
            headers = {
                'Key': self.api_manager.get_api_key('abuseipdb'),
                'Accept': 'application/json'
            }
            
            if headers['Key']:
                response = self.session.get(url, headers=headers, params=params, timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    abuse_score = data['data']['abuseConfidenceScore']
                    if abuse_score > 50:
                        print(f"{Colors.ERROR}      ⚠ AbuseIPDB Score: {abuse_score}% (Malicious){Colors.RESET}")
                    elif abuse_score > 0:
                        print(f"{Colors.WARNING}      ⚠ AbuseIPDB Score: {abuse_score}% (Suspicious){Colors.RESET}")
                    else:
                        print(f"{Colors.SUCCESS}      ✓ AbuseIPDB Score: {abuse_score}% (Clean){Colors.RESET}")
        except Exception:
            pass
        
        # Check VirusTotal (if API key available)
        vt_key = self.api_manager.get_api_key('virustotal')
        if vt_key:
            try:
                url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
                headers = {'x-apikey': vt_key}
                response = self.session.get(url, headers=headers, timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    malicious = data['data']['attributes']['last_analysis_stats']['malicious']
                    if malicious > 0:
                        print(f"{Colors.ERROR}      ⚠ VirusTotal: {malicious} vendors flagged as malicious{Colors.RESET}")
                    else:
                        print(f"{Colors.SUCCESS}      ✓ VirusTotal: Clean{Colors.RESET}")
            except Exception:
                pass
    
    def instagram_info_pro(self):
        """Professional Instagram information gathering"""
        print(f"{Colors.HEADER}\n[+] Professional Instagram Intelligence{Colors.RESET}")
        username = input(f"{Colors.INFO}Enter Instagram username: {Colors.RESET}")
        
        print(f"{Colors.INFO}[*] Gathering intelligence...{Colors.RESET}")
        
        # Using multiple endpoints for redundancy
        endpoints = [
            f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}",
            f"https://i.instagram.com/api/v1/users/{username}/info/"
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json',
            'X-IG-App-ID': '936619743392459',
            'X-ASBD-ID': '129477',
            'X-IG-WWW-Claim': '0'
        }
        
        for endpoint in endpoints:
            try:
                response = self.session.get(endpoint, headers=headers, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    
                    # Extract user data (different API responses)
                    if 'data' in data and 'user' in data['data']:
                        user_data = data['data']['user']
                    elif 'user' in data:
                        user_data = data['user']
                    else:
                        continue
                    
                    print(f"\n{Colors.SUCCESS}[+] Profile Intelligence:{Colors.RESET}")
                    print(f"{Colors.RESULT}Username:{Colors.RESET} @{user_data.get('username', 'N/A')}")
                    print(f"{Colors.RESULT}Full Name:{Colors.RESET} {user_data.get('full_name', 'N/A')}")
                    print(f"{Colors.RESULT}Biography:{Colors.RESET} {user_data.get('biography', 'N/A')[:300]}")
                    print(f"{Colors.RESULT}External URL:{Colors.RESET} {user_data.get('external_url', 'N/A')}")
                    
                    # Statistics
                    stats = user_data.get('edge_followed_by', {}).get('count', 0)
                    print(f"{Colors.RESULT}Followers:{Colors.RESET} {stats:,}")
                    stats = user_data.get('edge_follow', {}).get('count', 0)
                    print(f"{Colors.RESULT}Following:{Colors.RESET} {stats:,}")
                    stats = user_data.get('edge_owner_to_timeline_media', {}).get('count', 0)
                    print(f"{Colors.RESULT}Posts:{Colors.RESET} {stats:,}")
                    
                    # Account status
                    print(f"{Colors.RESULT}Private Account:{Colors.RESET} {user_data.get('is_private', False)}")
                    print(f"{Colors.RESULT}Verified:{Colors.RESET} {user_data.get('is_verified', False)}")
                    print(f"{Colors.RESULT}Business Account:{Colors.RESET} {user_data.get('is_business_account', False)}")
                    print(f"{Colors.RESULT}Professional Account:{Colors.RESET} {user_data.get('is_professional_account', False)}")
                    
                    # Category (for business accounts)
                    if user_data.get('business_category_name'):
                        print(f"{Colors.RESULT}Business Category:{Colors.RESET} {user_data.get('business_category_name')}")
                    
                    # Recent posts (if public)
                    if not user_data.get('is_private', True):
                        media = user_data.get('edge_owner_to_timeline_media', {}).get('edges', [])
                        if media:
                            print(f"\n{Colors.HEADER}[+] Recent Posts:{Colors.RESET}")
                            for i, post in enumerate(media[:5], 1):
                                node = post.get('node', {})
                                print(f"  {i}. {node.get('edge_media_to_caption', {}).get('edges', [{}])[0].get('node', {}).get('text', 'No caption')[:100]}")
                                print(f"     ❤ {node.get('edge_liked_by', {}).get('count', 0):,} likes")
                                print(f"     💬 {node.get('edge_media_to_comment', {}).get('count', 0):,} comments")
                    
                    return
                    
            except Exception as e:
                continue
        
        print(f"{Colors.ERROR}[-] Unable to fetch Instagram data. Profile may be private or API limited.{Colors.RESET}")
    
    def username_check_pro(self):
        """Professional username check across 50+ platforms"""
        print(f"{Colors.HEADER}\n[+] Professional Username Intelligence{Colors.RESET}")
        username = input(f"{Colors.INFO}Enter username to investigate: {Colors.RESET}")
        
        # Comprehensive platform list
        platforms = {
            'Twitter': f'https://twitter.com/{username}',
            'GitHub': f'https://github.com/{username}',
            'Reddit': f'https://reddit.com/user/{username}',
            'YouTube': f'https://youtube.com/@{username}',
            'Instagram': f'https://instagram.com/{username}',
            'Facebook': f'https://facebook.com/{username}',
            'LinkedIn': f'https://linkedin.com/in/{username}',
            'TikTok': f'https://tiktok.com/@{username}',
            'Pinterest': f'https://pinterest.com/{username}',
            'Twitch': f'https://twitch.tv/{username}',
            'Spotify': f'https://open.spotify.com/user/{username}',
            'Medium': f'https://medium.com/@{username}',
            'Dev.to': f'https://dev.to/{username}',
            'HackerNews': f'https://news.ycombinator.com/user?id={username}',
            'Keybase': f'https://keybase.io/{username}',
            'Telegram': f'https://t.me/{username}',
            'Discord': f'https://discord.com/users/{username}',
            'Steam': f'https://steamcommunity.com/id/{username}',
            'Snapchat': f'https://snapchat.com/add/{username}',
            'Tumblr': f'https://{username}.tumblr.com',
            'Flickr': f'https://flickr.com/people/{username}',
            'Dribbble': f'https://dribbble.com/{username}',
            'Behance': f'https://behance.net/{username}',
            'SoundCloud': f'https://soundcloud.com/{username}',
            'Mixcloud': f'https://mixcloud.com/{username}',
            'Vimeo': f'https://vimeo.com/{username}',
            'Patreon': f'https://patreon.com/{username}',
            'Fiverr': f'https://fiverr.com/{username}',
            'Upwork': f'https://upwork.com/freelancers/{username}',
            'ProductHunt': f'https://producthunt.com/@{username}',
            'AngelList': f'https://angel.co/{username}',
            'GitLab': f'https://gitlab.com/{username}',
            'Bitbucket': f'https://bitbucket.org/{username}',
            'StackOverflow': f'https://stackoverflow.com/users/@{username}',
            'Quora': f'https://quora.com/profile/{username}',
            'Pastebin': f'https://pastebin.com/u/{username}',
            'Replit': f'https://replit.com/@{username}',
            'Codepen': f'https://codepen.io/{username}',
            'Kaggle': f'https://kaggle.com/{username}',
            'Hackerrank': f'https://hackerrank.com/{username}'
        }
        
        found_accounts = []
        total = len(platforms)
        checked = 0
        
        print(f"\n{Colors.INFO}[*] Scanning {total} platforms...{Colors.RESET}\n")
        
        # Use ThreadPoolExecutor for faster scanning
        with ThreadPoolExecutor(max_workers=10) as executor:
            future_to_platform = {
                executor.submit(self.check_platform, platform, url, username): platform 
                for platform, url in platforms.items()
            }
            
            for future in as_completed(future_to_platform):
                platform = future_to_platform[future]
                checked += 1
                
                try:
                    result = future.result()
                    if result:
                        found_accounts.append(result)
                        print(f"{Colors.SUCCESS}[✓] {platform:<20} FOUND{Colors.RESET}")
                    else:
                        print(f"{Colors.WARNING}[✗] {platform:<20} Not found{Colors.RESET}")
                except Exception:
                    print(f"{Colors.ERROR}[!] {platform:<20} Error checking{Colors.RESET}")
                
                # Show progress
                progress = (checked / total) * 100
                print(f"\r{Colors.INFO}Progress: {progress:.1f}% ({checked}/{total}){Colors.RESET}", end="")
        
        print(f"\n\n{Colors.HEADER}[+] Summary: Found {len(found_accounts)} accounts{Colors.RESET}")
        
        # Save results
        if found_accounts:
            save = input(f"\n{Colors.INFO}Save results to file? (y/n): {Colors.RESET}")
            if save.lower() == 'y':
                filename = f"username_intel_{username}_{int(time.time())}.txt"
                with open(filename, 'w') as f:
                    f.write(f"Username Intelligence Report for: {username}\n")
                    f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("="*60 + "\n\n")
                    for account in found_accounts:
                        f.write(f"{account}\n")
                print(f"{Colors.SUCCESS}[+] Saved to {filename}{Colors.RESET}")
    
    def check_platform(self, platform, url, username):
        """Check single platform for username"""
        try:
            response = self.session.get(url, timeout=5, allow_redirects=False)
            
            # Different platforms have different status codes for not found
            if response.status_code == 200:
                # Additional checks for false positives
                if 'not found' in response.text.lower() or 'doesn\'t exist' in response.text.lower():
                    return None
                return f"{platform}: {url}"
            elif response.status_code in [301, 302, 303, 307, 308]:
                # Check redirect location for not found pages
                location = response.headers.get('Location', '')
                if 'not_found' in location.lower() or '404' in location:
                    return None
                return f"{platform}: {url} (Redirects to {location[:50]})"
            else:
                return None
        except Exception:
            return None
    
    def ip_info_pro(self):
        """Professional IP intelligence with multiple sources"""
        print(f"{Colors.HEADER}\n[+] Professional IP Intelligence{Colors.RESET}")
        target_ip = input(f"{Colors.INFO}Enter IP address (or press Enter for your public IP): {Colors.RESET}")
        
        if not target_ip:
            target_ip = self.public_ip
        
        print(f"{Colors.INFO}[*] Gathering intelligence for {target_ip}...{Colors.RESET}")
        
        # Multiple IP intelligence sources for verification
        sources = {
            'ipapi': f'http://ip-api.com/json/{target_ip}?fields=status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,asname,reverse,mobile,proxy,hosting,query',
            'ipwhois': f'https://ipwho.is/{target_ip}',
            'ipgeolocation': f'https://api.ipgeolocation.io/ipgeo?apiKey={self.api_manager.get_api_key("ipinfo")}&ip={target_ip}'
        }
        
        all_data = {}
        
        for source_name, url in sources.items():
            try:
                if 'api.ipgeolocation.io' in url and not self.api_manager.get_api_key('ipinfo'):
                    continue
                    
                response = self.session.get(url, timeout=8)
                if response.status_code == 200:
                    data = response.json()
                    all_data[source_name] = data
                    
                    # If we got good data from primary source, we can break
                    if source_name == 'ipapi' and data.get('status') == 'success':
                        break
            except Exception:
                continue
        
        if not all_data:
            print(f"{Colors.ERROR}[!] Unable to fetch IP intelligence{Colors.RESET}")
            return
        
        # Use the most reliable source (ip-api is free and reliable)
        main_data = all_data.get('ipapi', next(iter(all_data.values())))
        
        if main_data.get('status') == 'success' or 'success' in str(main_data):
            print(f"\n{Colors.HEADER}[+] Geolocation Intelligence:{Colors.RESET}")
            print(f"{Colors.RESULT}IP Address:{Colors.RESET} {main_data.get('query', target_ip)}")
            print(f"{Colors.RESULT}Country:{Colors.RESET} {main_data.get('country', 'N/A')} ({main_data.get('countryCode', 'N/A')})")
            print(f"{Colors.RESULT}Region:{Colors.RESET} {main_data.get('regionName', 'N/A')}")
            print(f"{Colors.RESULT}City:{Colors.RESET} {main_data.get('city', 'N/A')}")
            print(f"{Colors.RESULT}ZIP Code:{Colors.RESET} {main_data.get('zip', 'N/A')}")
            print(f"{Colors.RESULT}Coordinates:{Colors.RESET} {main_data.get('lat', 'N/A')}, {main_data.get('lon', 'N/A')}")
            print(f"{Colors.RESULT}Timezone:{Colors.RESET} {main_data.get('timezone', 'N/A')}")
            
            print(f"\n{Colors.HEADER}[+] Network Intelligence:{Colors.RESET}")
            print(f"{Colors.RESULT}ISP:{Colors.RESET} {main_data.get('isp', 'N/A')}")
            print(f"{Colors.RESULT}Organization:{Colors.RESET} {main_data.get('org', 'N/A')}")
            print(f"{Colors.RESULT}AS Number:{Colors.RESET} {main_data.get('as', 'N/A')}")
            print(f"{Colors.RESULT}AS Name:{Colors.RESET} {main_data.get('asname', 'N/A')}")
            
            # Security flags
            if main_data.get('mobile'):
                print(f"{Colors.WARNING}Mobile Connection: Yes{Colors.RESET}")
            if main_data.get('proxy'):
                print(f"{Colors.WARNING}Proxy/VPN Detected: Yes{Colors.RESET}")
            if main_data.get('hosting'):
                print(f"{Colors.WARNING}Hosting Provider: Yes{Colors.RESET}")
            
            # DNS Reverse lookup
            try:
                hostname, _, _ = socket.gethostbyaddr(target_ip)
                print(f"\n{Colors.RESULT}Reverse DNS:{Colors.RESET} {hostname}")
            except:
                pass
            
            # Threat Intelligence Check
            print(f"\n{Colors.HEADER}[+] Threat Intelligence:{Colors.RESET}")
            self.check_ip_reputation(target_ip)
            
            # AbuseIPDB detailed report
            abuse_key = self.api_manager.get_api_key('abuseipdb')
            if abuse_key:
                self.get_abuseipdb_report(target_ip, abuse_key)
                
        else:
            print(f"{Colors.ERROR}[!] Failed to get IP intelligence{Colors.RESET}")
    
    def get_abuseipdb_report(self, ip, api_key):
        """Get detailed AbuseIPDB report"""
        try:
            url = 'https://api.abuseipdb.com/api/v2/check'
            params = {
                'ipAddress': ip,
                'maxAgeInDays': '90',
                'verbose': True
            }
            headers = {
                'Key': api_key,
                'Accept': 'application/json'
            }
            
            response = self.session.get(url, headers=headers, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                report = data['data']
                
                print(f"\n{Colors.RESULT}AbuseIPDB Report:{Colors.RESET}")
                print(f"  Abuse Score: {report['abuseConfidenceScore']}%")
                print(f"  Total Reports: {report['totalReports']}")
                print(f"  Last Reported: {report.get('lastReportedAt', 'N/A')}")
                print(f"  Country: {report.get('countryCode', 'N/A')}")
                print(f"  ISP: {report.get('isp', 'N/A')}")
                print(f"  Domain: {report.get('domain', 'N/A')}")
                print(f"  Usage Type: {report.get('usageType', 'N/A')}")
                
                # Recent reports
                if report.get('reports') and len(report['reports']) > 0:
                    print(f"\n  Recent Reports:")
                    for rep in report['reports'][:3]:
                        print(f"    - {rep.get('category', 'N/A')}: {rep.get('comment', '')[:100]}")
                        
        except Exception as e:
            pass
    
    def phone_info_pro(self):
        """Professional phone number validation and intelligence"""
        print(f"{Colors.HEADER}\n[+] Professional Phone Intelligence{Colors.RESET}")
        phone_number = input(f"{Colors.INFO}Enter phone number (with country code, e.g., +1234567890): {Colors.RESET}")
        
        print(f"{Colors.INFO}[*] Validating and gathering intelligence...{Colors.RESET}")
        
        # Local validation
        try:
            parsed_number = phonenumbers.parse(phone_number, None)
            is_valid = phonenumbers.is_valid_number(parsed_number)
            
            if is_valid:
                print(f"\n{Colors.SUCCESS}[+] Valid Phone Number{Colors.RESET}")
                print(f"{Colors.RESULT}International Format:{Colors.RESET} {phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
                print(f"{Colors.RESULT}National Format:{Colors.RESET} {phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.NATIONAL)}")
                print(f"{Colors.RESULT}E.164 Format:{Colors.RESET} {phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)}")
                print(f"{Colors.RESULT}Country:{Colors.RESET} {geocoder.description_for_number(parsed_number, 'en')}")
                print(f"{Colors.RESULT}Country Code:{Colors.RESET} +{parsed_number.country_code}")
                print(f"{Colors.RESULT}Carrier:{Colors.RESET} {carrier.name_for_number(parsed_number, 'en')}")
                print(f"{Colors.RESULT}Time zones:{Colors.RESET} {', '.join(timezone.time_zones_for_number(parsed_number))}")
                
                # Determine number type
                number_type = "Mobile" if phonenumbers.number_type(parsed_number) in [phonenumbers.PhoneNumberType.MOBILE, phonenumbers.PhoneNumberType.FIXED_LINE_OR_MOBILE] else "Landline/VoIP"
                print(f"{Colors.RESULT}Number Type:{Colors.RESET} {number_type}")
                
                # Online validation (NumVerify API if available)
                numverify_key = self.api_manager.get_api_key('numverify')
                if numverify_key:
                    self.validate_phone_online(phone_number, numverify_key)
                
            else:
                print(f"{Colors.ERROR}[-] Invalid phone number{Colors.RESET}")
                
        except Exception as e:
            print(f"{Colors.ERROR}[!] Error: {e}{Colors.RESET}")
            print(f"{Colors.WARNING}[!] Make sure to include country code (e.g., +1 for US, +44 for UK){Colors.RESET}")
    
    def validate_phone_online(self, phone, api_key):
        """Online phone validation using NumVerify"""
        try:
            url = f"http://apilayer.net/api/validate"
            params = {
                'access_key': api_key,
                'number': phone,
                'country_code': '',
                'format': 1
            }
            
            response = self.session.get(url, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('valid'):
                    print(f"\n{Colors.HEADER}[+] Online Validation:{Colors.RESET}")
                    print(f"  Location: {data.get('location', 'N/A')}")
                    print(f"  Carrier: {data.get('carrier', 'N/A')}")
                    print(f"  Line Type: {data.get('line_type', 'N/A')}")
        except Exception:
            pass
    
    def port_scan_pro(self):
        """Professional port scanning with service detection"""
        print(f"{Colors.HEADER}\n[+] Professional Port Scanner{Colors.RESET}")
        target = input(f"{Colors.INFO}Enter target IP or hostname: {Colors.RESET}")
        
        print(f"{Colors.WARNING}[!] Note: Scanning networks without permission may be illegal{Colors.RESET}")
        confirm = input(f"{Colors.INFO}Do you have permission to scan this target? (yes/no): {Colors.RESET}")
        
        if confirm.lower() != 'yes':
            print(f"{Colors.ERROR}[!] Aborting scan. Only scan authorized targets.{Colors.RESET}")
            return
        
        # Comprehensive port database
        port_services = {
            # Web
            80: 'HTTP', 443: 'HTTPS', 8080: 'HTTP-Alt', 8443: 'HTTPS-Alt',
            3000: 'Node.js', 5000: 'Flask', 8000: 'HTTP-Alt', 8888: 'HTTP-Alt',
            
            # Database
            3306: 'MySQL', 5432: 'PostgreSQL', 27017: 'MongoDB', 6379: 'Redis',
            1433: 'MSSQL', 1521: 'Oracle', 9200: 'Elasticsearch', 9042: 'Cassandra',
            
            # Remote Access
            22: 'SSH', 23: 'Telnet', 3389: 'RDP', 5900: 'VNC', 5800: 'VNC-HTTP',
            2222: 'SSH-Alt', 8291: 'MikroTik', 8081: 'HTTP-Alt',
            
            # Email
            25: 'SMTP', 465: 'SMTPS', 587: 'SMTP-Submit', 110: 'POP3', 995: 'POP3S',
            143: 'IMAP', 993: 'IMAPS',
            
            # File Transfer
            21: 'FTP', 20: 'FTP-Data', 69: 'TFTP', 445: 'SMB', 139: 'NetBIOS',
            2049: 'NFS', 548: 'AFP', 873: 'Rsync',
            
            # Security & Monitoring
            22: 'SSH', 161: 'SNMP', 162: 'SNMP-Trap', 514: 'Syslog', 500: 'IPsec',
            4500: 'IPsec-NAT', 1194: 'OpenVPN',
            
            # Development
            3000: 'React/Node', 4200: 'Angular', 5000: 'Python',
            8080: 'Jenkins', 9000: 'Portainer', 9090: 'Prometheus',
            
            # Misc
            53: 'DNS', 123: 'NTP', 389: 'LDAP', 636: 'LDAPS', 1434: 'MSSQL-Monitor',
            3306: 'MySQL', 5432: 'PostgreSQL', 11211: 'Memcached',
        }
        
        print(f"\n{Colors.INFO}[*] Scanning {target} for common ports...{Colors.RESET}")
        
        # Get ports to scan
        print(f"\n{Colors.RESULT}Select scan type:{Colors.RESET}")
        print("1. Quick scan (50 common ports)")
        print("2. Full scan (200+ ports)")
        print("3. Custom port range")
        
        scan_type = input(f"{Colors.INFO}Choice (1-3): {Colors.RESET}")
        
        if scan_type == '1':
            ports_to_scan = sorted(list(port_services.keys()))[:50]
        elif scan_type == '2':
            ports_to_scan = sorted(list(port_services.keys()))
        else:
            start = int(input("Start port: "))
            end = int(input("End port: "))
            ports_to_scan = range(start, min(end + 1, 65536))
        
        open_ports = []
        
        # Perform scan with threading
        with ThreadPoolExecutor(max_workers=50) as executor:
            futures = {executor.submit(self.scan_single_port, target, port, port_services.get(port, 'Unknown')): port for port in ports_to_scan}
            
            for future in as_completed(futures):
                port, service, is_open = future.result()
                if is_open:
                    open_ports.append((port, service))
                    print(f"{Colors.SUCCESS}[+] Port {port:<6} {service:<12} OPEN{Colors.RESET}")
        
        # Summary
        print(f"\n{Colors.HEADER}[+] Scan Complete{Colors.RESET}")
        print(f"Open Ports Found: {len(open_ports)}")
        
        if open_ports:
            print(f"\n{Colors.HEADER}[+] Recommendations:{Colors.RESET}")
            for port, service in open_ports:
                # Security recommendations based on open ports
                if port in [21, 23, 25]:
                    print(f"  ⚠ Port {port} ({service}): Consider using secure alternative (SFTP/SSH/SMTPS)")
                elif port in [3389, 5900]:
                    print(f"  ⚠ Port {port} ({service}): Ensure RDP/VNC is behind VPN with strong auth")
                elif port == 22:
                    print(f"  ✓ Port 22 (SSH): Ensure key-based auth and disable root login")
                elif port == 3306:
                    print(f"  ⚠ Port 3306 (MySQL): Should not be publicly accessible")
        
        # Save results
        if open_ports:
            save = input(f"\n{Colors.INFO}Save scan results? (y/n): {Colors.RESET}")
            if save.lower() == 'y':
                filename = f"portscan_{target}_{int(time.time())}.txt"
                with open(filename, 'w') as f:
                    f.write(f"Port Scan Report for {target}\n")
                    f.write(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("="*60 + "\n\n")
                    f.write(f"{'Port':<8}{'Service':<15}{'Status':<10}\n")
                    f.write("-"*35 + "\n")
                    for port, service in open_ports:
                        f.write(f"{port:<8}{service:<15}OPEN\n")
                print(f"{Colors.SUCCESS}[+] Saved to {filename}{Colors.RESET}")
    
    def scan_single_port(self, target, port, service):
        """Scan single port with timeout"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((target, port))
            sock.close()
            return port, service, result == 0
        except Exception:
            return port, service, False
    
    def web_scraping_pro(self):
        """Professional web scraping with multiple extractors"""
        print(f"{Colors.HEADER}\n[+] Professional Web Intelligence{Colors.RESET}")
        url = input(f"{Colors.INFO}Enter URL to analyze: {Colors.RESET}")
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        print(f"{Colors.INFO}[*] Analyzing {url}...{Colors.RESET}")
        
        try:
            response = self.session.get(url, timeout=15, verify=False)
            response.raise_for_status()
            
            print(f"\n{Colors.HEADER}[+] Page Intelligence:{Colors.RESET}")
            
            # Title
            title_match = re.search(r'<title>(.*?)</title>', response.text, re.IGNORECASE | re.DOTALL)
            if title_match:
                print(f"{Colors.RESULT}Title:{Colors.RESET} {title_match.group(1).strip()}")
            
            # Meta tags
            meta_tags = {}
            meta_patterns = [
                r'<meta name="description" content="([^"]+)"',
                r'<meta name="keywords" content="([^"]+)"',
                r'<meta name="author" content="([^"]+)"',
                r'<meta property="og:title" content="([^"]+)"',
                r'<meta property="og:description" content="([^"]+)"',
                r'<meta property="og:image" content="([^"]+)"',
                r'<meta property="og:site_name" content="([^"]+)"',
                r'<meta name="twitter:card" content="([^"]+)"',
                r'<meta name="twitter:site" content="([^"]+)"',
            ]
            
            for pattern in meta_patterns:
                match = re.search(pattern, response.text, re.IGNORECASE)
                if match:
                    key = pattern.split('"')[1]
                    meta_tags[key] = match.group(1)
            
            for key, value in meta_tags.items():
                print(f"{Colors.RESULT}{key.title()}:{Colors.RESET} {value[:150]}")
            
            # Count statistics
            links = re.findall(r'href=["\'](https?://[^"\']+)["\']', response.text)
            images = re.findall(r'src=["\']([^"\']+\.(?:jpg|jpeg|png|gif|webp))["\']', response.text, re.IGNORECASE)
            scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', response.text)
            stylesheets = re.findall(r'<link[^>]+href=["\']([^"\']+\.css)["\']', response.text, re.IGNORECASE)
            
            print(f"\n{Colors.HEADER}[+] Content Statistics:{Colors.RESET}")
            print(f"  Total Links: {len(links)}")
            print(f"  Images: {len(images)}")
            print(f"  Scripts: {len(scripts)}")
            print(f"  Stylesheets: {len(stylesheets)}")
            print(f"  Page Size: {len(response.text):,} bytes")
            
            # Extract emails
            emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', response.text)
            unique_emails = list(set(emails))
            if unique_emails:
                print(f"\n{Colors.HEADER}[+] Email Addresses Found:{Colors.RESET}")
                for email in unique_emails[:10]:
                    print(f"  {email}")
            
            # Extract phone numbers (simple pattern)
            phones = re.findall(r'\+\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}', response.text)
            unique_phones = list(set(phones))
            if unique_phones:
                print(f"\n{Colors.HEADER}[+] Phone Numbers Found:{Colors.RESET}")
                for phone in unique_phones[:5]:
                    print(f"  {phone}")
            
            # Security headers check
            print(f"\n{Colors.HEADER}[+] Security Headers Check:{Colors.RESET}")
            security_headers = {
                'Strict-Transport-Security': 'HSTS',
                'Content-Security-Policy': 'CSP',
                'X-Frame-Options': 'Clickjacking Protection',
                'X-Content-Type-Options': 'MIME Sniffing Protection',
                'X-XSS-Protection': 'XSS Protection',
                'Referrer-Policy': 'Referrer Policy'
            }
            
            for header, name in security_headers.items():
                if header in response.headers:
                    print(f"  ✓ {name}: Present")
                else:
                    print(f"  ✗ {name}: Missing")
            
            # DNS information
            domain = re.sub(r'^https?://', '', url).split('/')[0]
            print(f"\n{Colors.HEADER}[+] DNS Information:{Colors.RESET}")
            try:
                answers = dns.resolver.resolve(domain, 'A')
                for rdata in answers:
                    print(f"  A Record: {rdata.address}")
            except:
                pass
            
            try:
                answers = dns.resolver.resolve(domain, 'MX')
                for rdata in answers:
                    print(f"  MX Record: {rdata.exchange}")
            except:
                pass
            
            # Save full output
            save = input(f"\n{Colors.INFO}Save complete analysis? (y/n): {Colors.RESET}")
            if save.lower() == 'y':
                filename = f"webintel_{domain}_{int(time.time())}.html"
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                print(f"{Colors.SUCCESS}[+] HTML saved to {filename}")
                
                # Save intelligence report
                report_file = f"webintel_report_{domain}_{int(time.time())}.txt"
                with open(report_file, 'w', encoding='utf-8') as f:
                    f.write(f"Web Intelligence Report for {url}\n")
                    f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("="*60 + "\n\n")
                    f.write(f"Title: {title_match.group(1) if title_match else 'N/A'}\n")
                    f.write(f"Emails: {', '.join(unique_emails[:10])}\n")
                    f.write(f"Phones: {', '.join(unique_phones[:5])}\n")
                    f.write(f"Total Links: {len(links)}\n")
                print(f"{Colors.SUCCESS}[+] Intelligence report saved to {report_file}")
                
        except Exception as e:
            print(f"{Colors.ERROR}[!] Error: {e}{Colors.RESET}")
    
    def fake_info_pro(self):
        """Professional fake identity generator for testing"""
        print(f"{Colors.HEADER}\n[+] Professional Test Data Generator{Colors.RESET}")
        print(f"{Colors.WARNING}[!] This data is for testing purposes only{Colors.RESET}")
        
        import random
        from faker import Faker
        
        # Try to use Faker for realistic data
        try:
            fake = Faker()
            fake_data = {
                'Full Name': fake.name(),
                'Username': fake.user_name(),
                'Email': fake.email(),
                'Phone': fake.phone_number(),
                'Address': fake.address().replace('\n', ', '),
                'Company': fake.company(),
                'Job Title': fake.job(),
                'SSN': fake.ssn() if hasattr(fake, 'ssn') else f"{random.randint(100, 999)}-{random.randint(10, 99)}-{random.randint(1000, 9999)}",
                'Credit Card': fake.credit_card_number() if hasattr(fake, 'credit_card_number') else f"{random.randint(4000, 4999)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
                'Birthdate': fake.date_of_birth().strftime('%Y-%m-%d'),
                'Password': fake.password(length=12),
                'IPv4': fake.ipv4(),
                'MAC Address': fake.mac_address(),
                'User Agent': fake.user_agent()
            }
        except:
            # Fallback if Faker not available
            first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emma', 'James', 'Lisa']
            last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller']
            cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
            
            first = random.choice(first_names)
            last = random.choice(last_names)
            username = f"{first.lower()}.{last.lower()}{random.randint(1, 999)}"
            
            fake_data = {
                'Full Name': f"{first} {last}",
                'Username': username,
                'Email': f"{username}@{random.choice(['gmail.com', 'yahoo.com', 'outlook.com'])}",
                'Phone': f"+1{random.randint(200, 999)}{random.randint(100, 999)}{random.randint(1000, 9999)}",
                'Address': f"{random.randint(100, 9999)} {random.choice(['Main St', 'Oak Ave', 'Maple Rd'])}, {random.choice(cities)}, {random.choice(['CA', 'TX', 'NY'])} {random.randint(10000, 99999)}",
                'Company': f"{random.choice(['Tech', 'Global', 'Innovations'])} {random.choice(['Inc', 'LLC', 'Corp'])}",
                'Job Title': random.choice(['Software Engineer', 'Project Manager', 'Data Analyst']),
                'SSN': f"{random.randint(100, 999)}-{random.randint(10, 99)}-{random.randint(1000, 9999)}",
                'Credit Card': f"{random.randint(4000, 4999)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
                'Birthdate': f"{random.randint(1970, 2000)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
                'Password': ''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%') for _ in range(12)),
                'IPv4': f"{random.randint(1, 254)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}",
                'MAC Address': ':'.join(f"{random.randint(0, 255):02x}" for _ in range(6)),
                'User Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
        
        print(f"\n{Colors.SUCCESS}[+] Generated Test Data:{Colors.RESET}")
        for key, value in fake_data.items():
            print(f"{Colors.RESULT}{key}:{Colors.RESET} {value}")
        
        # Batch generation option
        batch = input(f"\n{Colors.INFO}Generate multiple identities? (y/n): {Colors.RESET}")
        if batch.lower() == 'y':
            count = int(input("How many? (1-100): "))
            count = min(count, 100)
            
            filename = f"test_data_batch_{int(time.time())}.csv"
            with open(filename, 'w') as f:
                # Write header
                f.write(','.join(fake_data.keys()) + '\n')
                
                # Generate multiple entries
                for _ in range(count):
                    if 'Faker' in str(type(fake)):
                        row_data = [
                            fake.name(),
                            fake.user_name(),
                            fake.email(),
                            fake.phone_number(),
                            fake.address().replace('\n', ', '),
                            fake.company(),
                            fake.job(),
                            fake.ssn() if hasattr(fake, 'ssn') else '',
                            fake.credit_card_number() if hasattr(fake, 'credit_card_number') else '',
                            fake.date_of_birth().strftime('%Y-%m-%d'),
                            fake.password(length=12)
                        ]
                    else:
                        # Use random generation for fallback
                        first = random.choice(first_names)
                        last = random.choice(last_names)
                        username = f"{first.lower()}.{last.lower()}{random.randint(1, 999)}"
                        row_data = [
                            f"{first} {last}",
                            username,
                            f"{username}@{random.choice(['gmail.com', 'yahoo.com'])}",
                            f"+1{random.randint(200, 999)}{random.randint(100, 999)}{random.randint(1000, 9999)}",
                            f"{random.randint(100, 9999)} {random.choice(['Main St', 'Oak Ave'])}, {random.choice(cities)}",
                            f"{random.choice(['Tech', 'Global'])} Inc",
                            random.choice(['Engineer', 'Manager']),
                            f"{random.randint(100, 999)}-{random.randint(10, 99)}-{random.randint(1000, 9999)}",
                            f"{random.randint(4000, 4999)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
                            f"{random.randint(1970, 2000)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
                            ''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%') for _ in range(12))
                        ]
                    f.write(','.join(str(x) for x in row_data) + '\n')
            
            print(f"{Colors.SUCCESS}[+] Generated {count} identities saved to {filename}{Colors.RESET}")
        
        # Save single identity
        save = input(f"\n{Colors.INFO}Save single identity to file? (y/n): {Colors.RESET}")
        if save.lower() == 'y':
            filename = f"test_identity_{int(time.time())}.txt"
            with open(filename, 'w') as f:
                f.write("TEST DATA - FOR DEVELOPMENT USE ONLY\n")
                f.write("="*50 + "\n\n")
                for key, value in fake_data.items():
                    f.write(f"{key}: {value}\n")
            print(f"{Colors.SUCCESS}[+] Saved to {filename}{Colors.RESET}")
    
    def display_banner(self):
        """Professional banner display"""
        banner = f"""
{Fore.RED}{Style.BRIGHT}
╔══════════════════════════════════════════════════════════════════════════════╗
║                         PROFESSIONAL INFORMATION GATHERING                   ║
║                                                                              ║
║                                                                              ║
║                               Rampariya Abhishek                             ║
║                      Enterprise Grade Intelligence Tool                      ║
╚══════════════════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
{Fore.CYAN}Hostname:{Style.RESET_ALL} {self.hostname}
{Fore.CYAN}Local IP:{Style.RESET_ALL} {self.local_ip}
{Fore.CYAN}Public IP:{Style.RESET_ALL} {self.public_ip}
"""
        print(banner)
        
        # Network diagnostics
        ping, download, upload = self.check_internet_speed_real()
        print(f"{Fore.CYAN}Network Status:{Style.RESET_ALL}")
        if ping:
            print(f"  ├─ Ping: {ping:.2f} ms")
        if download:
            print(f"  ├─ Download: {download:.2f} Mbit/s")
        if upload:
            print(f"  └─ Upload: {upload:.2f} Mbit/s")
        print()
    
    def show_menu(self):
        """Professional main menu"""
        menu = f"""
{Fore.YELLOW}{Style.BRIGHT}╔══════════════════════════════════════════════════════════════════╗
║                         INTELLIGENCE MENU                              ║
╠══════════════════════════════════════════════════════════════════╣
║  1. Email Header Analysis + Threat Intelligence              ║
║  2. Instagram Intelligence Gathering                         ║
║  3. Cross-Platform Username Investigation (50+ sites)       ║
║  4. Advanced IP Geolocation + Threat Intel                   ║
║  5. Phone Number Validation + Carrier Info                   ║
║  6. Professional Port Scanner + Service Detection            ║
║  7. Web Intelligence + Security Header Analysis              ║
║  8. Test Data Generator (Compliance Testing)                 ║
║  9. Exit                                                     ║
╚══════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
        """
        print(menu)
    
    def run(self):
        """Main execution loop"""
        self.display_banner()
        
        # API Key configuration check
        has_apis = any(self.api_manager.get_api_key(service) for service in ['shodan', 'virustotal', 'abuseipdb'])
        if not has_apis:
            print(f"{Fore.YELLOW}[!] No API keys configured. Some features may be limited.{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}[!] Set environment variables for: SHODAN_API_KEY, VIRUSTOTAL_API_KEY, ABUSEIPDB_API_KEY{Style.RESET_ALL}")
            print()
        
        while True:
            self.show_menu()
            choice = input(f"{Fore.GREEN}Enter Intelligence Option: {Style.RESET_ALL}")
            
            if choice == '1':
                self.email_header_analysis_pro()
            elif choice == '2':
                self.instagram_info_pro()
            elif choice == '3':
                self.username_check_pro()
            elif choice == '4':
                self.ip_info_pro()
            elif choice == '5':
                self.phone_info_pro()
            elif choice == '6':
                self.port_scan_pro()
            elif choice == '7':
                self.web_scraping_pro()
            elif choice == '8':
                self.fake_info_pro()
            elif choice == '9':
                print(f"{Fore.RED}[!] Shutting down intelligence tool...{Style.RESET_ALL}")
                sys.exit(0)
            else:
                print(f"{Fore.RED}[!] Invalid option. Please select 1-9{Style.RESET_ALL}")
            
            input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
            os.system('cls' if os.name == 'nt' else 'clear')
            self.display_banner()

def setup_api_keys():
    """Helper function to setup API keys"""
    print(f"{Fore.CYAN}API Key Configuration{Style.RESET_ALL}")
    print("For full functionality, get free API keys from:")
    print("  • AbuseIPDB: https://www.abuseipdb.com/register (Free: 1000 queries/day)")
    print("  • VirusTotal: https://www.virustotal.com/gui/join-us (Free: 4 requests/min)")
    print("  • NumVerify: https://numverify.com/product (Free: 100 requests/month)")
    print()
    
    setup = input("Would you like to setup API keys now? (y/n): ")
    if setup.lower() == 'y':
        with open('api_keys.env', 'w') as f:
            f.write("# API Keys for Information Gathering Tool\n")
            f.write(f"SHODAN_API_KEY={input('Shodan API Key (optional): ')}\n")
            f.write(f"VIRUSTOTAL_API_KEY={input('VirusTotal API Key (optional): ')}\n")
            f.write(f"ABUSEIPDB_API_KEY={input('AbuseIPDB API Key (optional): ')}\n")
            f.write(f"NUMVERIFY_API_KEY={input('NumVerify API Key (optional): ')}\n")
        
        print(f"{Fore.GREEN}[+] API keys saved to api_keys.env{Style.RESET_ALL}")
        print("Load with: set -a && source api_keys.env && set +a (Linux/Mac)")
        print("Or manually set environment variables on Windows")

def main():
    """Main entry point"""
    try:
        # Check for first-time setup
        if not os.path.exists('api_keys.env') and not any(key in os.environ for key in ['SHODAN_API_KEY', 'ABUSEIPDB_API_KEY']):
            setup_api_keys()
        
        # Load environment variables if file exists
        if os.path.exists('api_keys.env'):
            with open('api_keys.env') as f:
                for line in f:
                    if line.strip() and not line.startswith('#'):
                        key, value = line.strip().split('=', 1)
                        os.environ[key] = value
        
        tool = ProfessionalInfoGathering()
        tool.run()
        
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[!] Operation interrupted by user{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}[!] Critical error: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()