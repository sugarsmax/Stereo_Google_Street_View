> **AI-generated** — created May 24, 2026 from the Cursor agent session that built this repo.

# Stereo Google Street View — Project Setup Notes

## Repo

| | |
|---|---|
| GitHub | [github.com/sugarsmax/Stereo_Google_Street_View](https://github.com/sugarsmax/Stereo_Google_Street_View) |
| Local clone | `~/git/Stereo_Google_Street_View` |
| GitHub Pages | `https://sugarsmax.github.io/Stereo_Google_Street_View/` |
| Branch | `main` |
| Remote | `git@github.com:sugarsmax/Stereo_Google_Street_View.git` |

> The old working folder `~/git/Google_Street_View_` was the original Gemini-built project. The `Stereo_Google_Street_View` clone is the canonical repo going forward.

---

## What was built / changed from the original

The original project was a set of individually-dated files (`*_20240914.*`) with no git history, hardcoded API keys, and a flat `output/` structure that overwrote itself on every run.

### File rename map

| Original | Renamed to |
|---|---|
| `interactive_stereo_20240914.html` | `interactive_stereo.html` |
| `stereo_viewer_parallel_20240914.html` | `stereo_viewer.html` |
| `empire_state_building_cardinal_views_20240914.html` | `cardinal_views.html` |
| `mt_hood_cardinal_views_20240914.html` | *(deleted — byte-identical duplicate)* |
| `src/stereo_streetview_20240914.py` | `src/stereo_streetview.py` |
| `setup_20240914.sh` | `setup.sh` |
| `README_20240914.md` | `README.md` |
| `*_20240914.md` docs | `docs/*.md` (date suffixes stripped) |

### New files added

| File | Purpose |
|---|---|
| `index.html` | GitHub Pages landing page with links to the three tools |
| `.gitignore` | Excludes `.DS_Store`, `venv/`, `__pycache__/`, `.env` |
| `.nojekyll` | Tells GitHub Pages to skip Jekyll processing |
| `output/catalog.json` | Master index of all captured sessions |
| `output/<session>/capture.json` | Per-session capture parameters |

---

## Output / catalog structure

Each Python capture run creates a timestamped session folder. The viewer reads `catalog.json` to populate its gallery.

```
output/
├── catalog.json                          ← auto-updated master index
└── YYYYMMDD_HHMMSS_<label>/
    ├── capture.json                      ← parameters used for this run
    ├── heading/
    │   ├── left.jpg
    │   └── right.jpg
    └── position/
        ├── left.jpg
        └── right.jpg
```

`catalog.json` schema (array of entries):

```json
{
  "id": "20240914_000000_crissy-field",
  "label": "crissy-field",
  "timestamp": "2024-09-14T00:00:00Z",
  "lat": 37.8027,
  "lng": -122.4661,
  "heading": 350,
  "methods": ["heading", "position"]
}
```

`capture.json` schema (single object per session):

```json
{
  "timestamp": "2024-09-14T00:00:00Z",
  "label": "crissy-field",
  "lat": 37.8027,
  "lng": -122.4661,
  "heading": 350,
  "heading_offset_deg": 3.0,
  "position_offset_meters": 5.0,
  "method": "both",
  "image_size": "640x640"
}
```

The existing Crissy Field capture was migrated to `output/20240914_000000_crissy-field/`.

---

## Python script usage

```bash
# Setup (one-time)
bash setup.sh
source venv/bin/activate

# Basic capture (both methods, default offsets)
python src/stereo_streetview.py \
  --lat 37.8027 --lng -122.4661 \
  --heading 350 \
  --api_key YOUR_API_KEY \
  --label crissy-field

# Heading method only, custom offset
python src/stereo_streetview.py \
  --lat 37.8027 --lng -122.4661 \
  --method heading --heading_offset 5.0 \
  --api_key YOUR_API_KEY \
  --label crissy-field-wide

# Dry run (no API calls, no files written)
python src/stereo_streetview.py ... --dry-run
```

### Full argument reference

| Argument | Default | Description |
|---|---|---|
| `--lat` | required | Latitude |
| `--lng` | required | Longitude |
| `--api_key` | required | Google Maps API key |
| `--method` | `both` | `heading`, `position`, or `both` |
| `--heading` | `0` | Base camera heading in degrees |
| `--heading_offset` | `3.0` | Degrees offset for heading method |
| `--position_offset` | `5.0` | Lateral offset in meters for position method |
| `--label` | `{lat}_{lng}` | Human-readable session name (slugified) |
| `--output_dir` | `output` | Root directory for captures |
| `--dry-run` | — | Print what would be written, no API calls |

---

## API key

A hardcoded GCP API key (`AIzaSy...`) was present in the original files and has been replaced with `YOUR_API_KEY_HERE` throughout the repo. **Rotate or revoke that key in [Google Cloud Console](https://console.cloud.google.com/) if it has not already been restricted.**

Each HTML tool has a visible API key input field — users paste their own key there at runtime. It is never stored.

Required APIs on the key:
- Street View Static API
- Maps JavaScript API

Restrict the key to `https://sugarsmax.github.io/*` in Cloud Console.

---

## GitHub Pages

- Source: `main` branch, `/ (root)` folder
- Entry point: `index.html` at repo root
- `.nojekyll` present to skip Jekyll
- Activate at: `https://github.com/sugarsmax/Stereo_Google_Street_View/settings/pages`

---

## Stereo methods

**Heading variation** — same panorama location, camera rotated ±N° left/right. Good for distant landscapes.

**Position offset** — same heading, camera shifted ~N meters east. Better depth cues for near subjects.

Both produce a side-by-side parallel stereo pair for wall-eyed (non-crossed) 3D viewing.

---

*AI-generated by Claude Sonnet 4.6 via Cursor agent, May 24, 2026*
