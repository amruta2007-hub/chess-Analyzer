import subprocess
import urllib.request
import json

print("=== CHECKING ALL FLASK TEMPLATES AND ROUTING ===")

routes_to_test = [
    ("/", "chesscomUsername"),
    ("/index", "chesscomUsername"),
    ("/index.html", "chesscomUsername"),
    ("/games", "gamesGrid"),
    ("/games.html", "gamesGrid"),
    ("/analysis", "chessBoard"),
    ("/analysis.html", "chessBoard"),
    ("/report", "reportWhiteAcc"),
    ("/report.html", "reportWhiteAcc"),
    ("/about", "About Chess Analyzer"),
    ("/about.html", "About Chess Analyzer"),
    ("/api/health", "healthy")
]

all_passed = True
for route, expected_token in routes_to_test:
    url = f"http://127.0.0.1:5000{route}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    with urllib.request.urlopen(req) as response:
        content = response.read().decode('utf-8', errors='ignore')
        status = response.status
        found = expected_token in content
        if status == 200 and found:
            print(f"[PASS] {route} -> HTTP {status}, contains '{expected_token}'")
        else:
            print(f"[FAIL] {route} -> HTTP {status}, found={found}")
            all_passed = False

if all_passed:
    print("\n>>> ALL FLASK PAGE & ASSET ROUTES RETURN 200 OK WITH VALID DOM TARGETS! <<<")
else:
    print("\n>>> SOME ROUTES FAILED <<<")
