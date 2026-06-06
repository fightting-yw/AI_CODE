import urllib.request

url = 'http://shop-xo.hctestedu.com/index.php?s=/index/user/logininfo.html'
print(f'Fetching: {url}')
html = urllib.request.urlopen(url, timeout=15).read().decode('utf-8', errors='ignore')
print(html[:10000])
