import urllib.request

routes = [
    "/",
    "/index",
    "/index.html",
    "/games",
    "/games.html",
    "/analysis",
    "/analysis.html",
    "/report",
    "/report.html",
    "/about",
    "/about.html",
    "/api/health",
    "/vendor/chessboard.min.js",
    "/vendor/chess.min.js",
    "/static/img/chesspieces/wikipedia/wK.png",
    "/img/chesspieces/wikipedia/wK.png"
]

all_passed = True
for r in routes:
    try:
        res = urllib.request.urlopen("http://127.0.0.1:5000" + r, timeout=5)
        print(f"[OK {res.status}] {r}")
    except Exception as e:
        print(f"[FAIL] {r} -> {e}")
        all_passed = False

if all_passed:
    print("\nALL ROUTES AND ASSET ENDPOINTS PASSED WITH 200 OK!")
else:
    print("\nSOME ROUTES FAILED!")
