import re
import tldextract
# from urllib.parse import urlparse

def extract_features(url):
    features = []

    # 1. Length of URL
    features.append(len(url))

    # 2. Number of dots
    features.append(url.count('.'))

    # 3. Presence of IP address
    features.append(1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0)

    # 4. Presence of '@'
    features.append(1 if '@' in url else 0)

    # 5. Number of subdomains
    extracted = tldextract.extract(url)
    features.append(len(extracted.subdomain.split('.')) if extracted.subdomain else 0)

    # 6. HTTPS present or not
    features.append(1 if url.startswith('https') else 0)

    return features
