"""Video downloader for a-Shell on iPhone.
Called by the "Download Video" shortcut:  python3 ~/Documents/dl.py '<url-encoded clipboard text>'
Saves vid/video.mp4, then runs the "SaveVid" shortcut, which puts it in Photos.
"""
import glob, importlib, os, re, shutil, subprocess, sys, time, urllib.parse

OUT = os.path.join(os.getcwd(), "vid")
STAMP = os.path.expanduser("~/Documents/.dl_last_update")
PKGS = "yt-dlp yt-dlp-ejs yt-dlp-apple-webkit-jsi"


def run(cmd):
    # a-Shell accepts a whole command string; a normal system needs a shell.
    try:
        return subprocess.run(cmd).returncode
    except OSError:
        return os.system(cmd)


def update_daily():
    if os.path.exists(STAMP) and time.time() - os.path.getmtime(STAMP) < 86400:
        return
    print("Updating downloader (once a day)...")
    if run("pip install -U -q --disable-pip-version-check " + PKGS) == 0:
        open(STAMP, "w").close()
    importlib.invalidate_caches()


def progress(d):
    if d.get("status") == "downloading":
        print("\rDownloading " + (d.get("_percent_str") or "").strip() + "      ", end="", flush=True)


def main():
    found = re.search(r"https?://\S+", urllib.parse.unquote(" ".join(sys.argv[1:])))
    if not found:
        sys.exit("ERROR: no link in the clipboard. Copy the video link first.")
    url = found.group(0).strip("'\"")

    update_daily()
    try:
        import yt_dlp
    except ImportError:
        sys.exit("ERROR: yt-dlp is not installed. Run:  pip install -U " + PKGS)

    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    # Photos only plays H.264/HEVC, so prefer those formats.
    apple = "[vcodec~='^(avc|h264|hvc1|hev1|h265)']"
    opts = {
        "outtmpl": os.path.join(OUT, "dl.%(ext)s"),
        "format": f"bv*{apple}+ba[acodec^=mp4a]/b{apple}/b[ext=mp4]/bv*+ba/b",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "playlist_items": "1",
        "quiet": True,
        "noprogress": True,
        "no_warnings": True,
        "progress_hooks": [progress],
        "retries": 5,
        "socket_timeout": 30,
    }
    try:
        with yt_dlp.YoutubeDL(opts) as y:
            y.extract_info(url, download=True)
    except Exception as e:
        sys.exit("\nDownload failed: " + str(e)[:400])

    files = [f for f in glob.glob(os.path.join(OUT, "dl.*")) if not f.endswith((".part", ".ytdl"))]
    if not files:
        sys.exit("\nDownload failed: no video found in this link.")
    os.replace(max(files, key=os.path.getsize), os.path.join(OUT, "video.mp4"))
    print("\nDone. Saving to Photos...")
    run("open shortcuts://run-shortcut?name=SaveVid")


main()
