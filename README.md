<!-- AI-generated — reviewed and edited by human -->

# Stereo Google Street View

Generate and view stereoscopic image pairs from Google Street View using two methods: **heading variation** and **position offset**. The result is a side-by-side parallel stereo pair for naked-eye 3D viewing.

---

## Live demo

[https://petermaxfield.github.io/Stereo_Google_Street_View/](https://petermaxfield.github.io/Stereo_Google_Street_View/)

---

## Tools

| Tool | File | Description |
|------|------|-------------|
| Interactive Generator | `interactive_stereo.html` | Pick any location on a live map and generate stereo pairs in-browser |
| Stereo Viewer | `stereo_viewer.html` | Browse all locally captured sessions from the Python script |
| Cardinal Views | `cardinal_views.html` | Empire State Building viewed from auto-discovered N/S/E/W panoramas |
| Python capture script | `src/stereo_streetview.py` | CLI tool to download and catalog stereo pairs locally |

---

## Getting started

### API key setup

All browser-based tools require a Google Maps API key. The key is entered directly in the UI and is never stored.

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create or select a project and enable billing
3. Enable both **Street View Static API** and **Maps JavaScript API**
4. Create an API key under APIs & Services → Credentials
5. Restrict the key to your domain (e.g. `https://petermaxfield.github.io/*`) to prevent unauthorized use

### Web tools (no install)

Open `index.html` locally in a browser, or visit the GitHub Pages URL above. Enter your API key in the field shown on each page.

### Python capture script

```bash
# 1. Create virtual environment and install dependencies
bash setup.sh

# 2. Activate the environment
source venv/bin/activate

# 3. Run a capture
python src/stereo_streetview.py \
  --lat 37.8027 \
  --lng -122.4661 \
  --heading 350 \
  --api_key YOUR_API_KEY \
  --label crissy-field

# Dry-run (no API calls, no files written)
python src/stereo_streetview.py ... --dry-run
```

Full argument reference:

| Argument | Default | Description |
|---|---|---|
| `--lat` | required | Latitude |
| `--lng` | required | Longitude |
| `--api_key` | required | Google Maps API key |
| `--method` | `both` | `heading`, `position`, or `both` |
| `--heading` | `0` | Base camera heading in degrees |
| `--heading_offset` | `3.0` | Degrees offset for heading method |
| `--position_offset` | `5.0` | Lateral offset in meters for position method |
| `--label` | `{lat}_{lng}` | Human-readable session name |
| `--output_dir` | `output` | Root directory for captures |
| `--dry-run` | — | Print what would be written without calling the API |

---

## Output structure

Each run creates a timestamped session folder and updates `output/catalog.json`, which the Stereo Viewer reads to populate its gallery.

```
output/
├── catalog.json
└── YYYYMMDD_HHMMSS_<label>/
    ├── capture.json       ← all parameters used for this session
    ├── heading/
    │   ├── left.jpg
    │   └── right.jpg
    └── position/
        ├── left.jpg
        └── right.jpg
```

---

## Stereo methods

**Heading variation** — same panorama location, camera angle shifted ±N° left and right. Works well for distant subjects.

**Position offset** — same heading, camera shifted ~N meters east. Better depth cues for closer objects.

---

## GitHub Pages setup

1. Push this repo to GitHub as `Stereo_Google_Street_View`
2. Go to Settings → Pages → Source: Deploy from branch → `main` → `/ (root)`
3. The `index.html` at the repo root becomes the site entry point

---

## Dependencies

```
google-streetview>=1.2.4
pillow>=8.0.0
numpy>=1.20.0
```

Install via `bash setup.sh` or `pip install -r requirements.txt`.

---

*AI-generated content — model: Claude Sonnet 4.6*
