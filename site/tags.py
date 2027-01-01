"""Adds a title and link-preview tags to every built app. Usage: tags.py <folder> <site url>"""
import html
import pathlib
import re
import sys

root, site = pathlib.Path(sys.argv[1]), sys.argv[2].rstrip('/')

APPS = {
    'local-search': ('AasPaas: find local services (React demo)', 'Search nearby services, filter by open now and rating, and ask for a price. Made-up businesses. React and TypeScript.', 'local-search'),
    'fintech': ('FinDemo: fintech app demo (React Native)', 'Login, dashboard, pay, history and profile. Fake server, no real money. Expo, React Native and TypeScript.', 'fintech'),
    'shop': ('Loomera Shop: Flutter e-commerce demo', 'Search, wishlist, cart, coupon, checkout and order tracking. Sample products, no real payments. Flutter.', 'shop'),
    'login-react': ('5 smart login pages in React', 'Glass, phone + OTP, neon, PIN keypad and wave + passkey. Demo logins, nothing is sent anywhere.', 'login-react'),
    'login-flutter': ('5 smart login pages in Flutter', 'Glass, phone + OTP, neon, PIN keypad and wave + passkey. Demo logins, nothing is sent anywhere.', 'login-react'),
    'loaders-react': ('8 smart loaders in React', 'Ring, dots, bars, skeleton, pulse, 3D flip, progress and loading button. No animation library.', 'loaders-react'),
    'loaders-flutter': ('8 smart loaders in Flutter', 'Ring, dots, bars, skeleton, pulse, 3D flip, progress and loading button. No animation library.', 'loaders-react'),
}

for folder, (title, text, img) in APPS.items():
    page = root / folder / 'index.html'
    src = page.read_text(encoding='utf-8')
    src = re.sub(r'\s*<meta name="description"[^>]*>', '', src)
    t, d = html.escape(title), html.escape(text)
    head = f'''<title>{t}</title>
    <meta name="description" content="{d}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{t}">
    <meta property="og:description" content="{d}">
    <meta property="og:url" content="{site}/{folder}/">
    <meta property="og:image" content="{site}/img/{img}.jpg">
    <meta name="twitter:card" content="summary_large_image">'''
    src, n = re.subn(r'<title>.*?</title>', lambda _: head, src, count=1, flags=re.S)
    if n != 1:
        sys.exit(f'No <title> in {page}')
    page.write_text(src, encoding='utf-8')
    print('tagged', folder)
