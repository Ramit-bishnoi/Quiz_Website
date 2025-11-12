# Quiz Automation Project (Selenium)

## What this project contains
- `index.html` — Single-file Quiz application (frontend-only, uses Chart.js CDN).
- `selenium_test.py` — Selenium script that automates the quiz interactions, takes screenshots, and saves results/logs.
- `requirements.txt` — Python dependencies.
- `README.md` — This file.

## How to run locally
1. Install Python 3.8+ and pip.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Serve the `index.html` or open it directly:
   - Option A (recommended): start a simple HTTP server in the project folder:
     ```bash
     python -m http.server 8000
     # then use URL: http://localhost:8000/index.html
     ```
   - Option B: use the file URL (e.g., `file:///full/path/to/index.html`) — some browsers block certain APIs when opened as file: so HTTP is safer.

4. Run the Selenium test (example):
   ```bash
   python selenium_test.py --url http://localhost:8000/index.html --outdir ./test_artifacts
   ```

## Screen recording
Record the desktop while tests run. Example using `ffmpeg` on Linux/macOS/Windows WSL:
```bash
# Linux X11 example:
ffmpeg -video_size 1366x768 -framerate 15 -f x11grab -i :0.0 -y test_recording.mp4
# Press q to stop recording, then run your selenium test in another terminal.
```
On Windows, use tools like OBS Studio (manual) or `ffmpeg` with gdigrab:
```bash
ffmpeg -f gdigrab -framerate 15 -i desktop -y test_recording.mp4
```

## Test artifacts to collect and include in report
- Screen recording file (e.g., `test_recording.mp4`) — upload to Google Drive and share link.
- Screenshots from `test_artifacts/` (landing_page.png, q1_selected_option.png, ..., result_displayed.png).
- `results.txt`, `page_info.txt`, `browser_console.log`, `error.log` (if any).
- A short test report (can be a markdown or docx) describing steps taken, results, and any failures.

## Notes & Troubleshooting
- The script uses `webdriver-manager` to automatically download ChromeDriver. Make sure the machine has internet access or place the chromedriver binary manually and adjust the script.
- If running headless, disable screen recording or use a virtual display (Xvfb) on Linux.
