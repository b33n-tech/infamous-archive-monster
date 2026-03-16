import subprocess
from concurrent.futures import ThreadPoolExecutor

MAX_WORKERS = 4   # ← tu peux mettre 10

urls = [
    "https://gallica.bnf.fr/ark:/12148/xxxx",
    "https://archive.org/details/xxxx",
]

def run(url):
    cmd = ["python", "downloader.py", url, "~/Desktop"]
    subprocess.run(cmd)

with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
    ex.map(run, urls)
