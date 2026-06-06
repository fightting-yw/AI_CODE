import urllib.request

url = "http://shop-xo.hctestedu.com/"
print(f"Fetching: {url}")

resp = urllib.request.urlopen(url, timeout=15)
html = resp.read().decode("utf-8", errors="ignore")
print(html[:8000])
