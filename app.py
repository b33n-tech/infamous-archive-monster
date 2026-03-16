import streamlit as st
import subprocess
from concurrent.futures import ThreadPoolExecutor

st.title("Downloader Gallica / Archive")

MAX_WORKERS = st.slider("Workers", 1, 10, 4)

urls_text = st.text_area(
    "URLs (1 par ligne)",
    height=200
)

output = st.text_input(
    "Output folder",
    "~/Desktop"
)

if st.button("START DOWNLOAD"):

    urls = [u.strip() for u in urls_text.splitlines() if u.strip()]

    st.write("Running…")

    def run(url):
        cmd = ["python", "downloader.py", url, output]
        subprocess.run(cmd)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        ex.map(run, urls)

    st.success("Done")
