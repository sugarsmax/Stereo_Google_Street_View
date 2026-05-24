#!/usr/bin/env python
"""
Google Street View Stereo Image Capture

Captures stereoscopic image pairs from Google Street View using two methods:
  - Heading variation: same location, slightly different camera angles
  - Position offset: same heading, laterally shifted camera position

Each run creates a timestamped session folder under output/ and updates
output/catalog.json with metadata for that session.

Requirements:
    pip install -r requirements.txt

Usage:
    python src/stereo_streetview.py --lat 37.7749 --lng -122.4194 --api_key YOUR_KEY
    python src/stereo_streetview.py --lat 37.7749 --lng -122.4194 --api_key YOUR_KEY --label golden-gate
    python src/stereo_streetview.py ... --dry-run
"""

import argparse
import json
import math
import os
import sys
from datetime import datetime, timezone
from typing import Tuple

import google_streetview.api


def calculate_offset_coordinates(lat: float, lng: float, offset_meters: float = 5.0) -> Tuple[float, float]:
    """Return coordinates shifted east by offset_meters."""
    meters_per_degree = 111320 * math.cos(math.radians(lat))
    lng_offset = offset_meters / meters_per_degree
    return lat, lng + lng_offset


def build_session_id(timestamp: datetime, label: str) -> str:
    return f"{timestamp.strftime('%Y%m%d_%H%M%S')}_{label}"


def sanitize_label(raw: str) -> str:
    """Convert a label string to a filesystem-safe slug."""
    return "".join(c if c.isalnum() or c in "-_" else "-" for c in raw.lower()).strip("-")


def capture_heading_method(
    lat: float, lng: float, api_key: str,
    base_heading: float, heading_offset: float,
    session_dir: str, dry_run: bool
) -> None:
    left_heading = (base_heading - heading_offset) % 360
    right_heading = (base_heading + heading_offset) % 360

    params_left = {
        "size": "640x640",
        "location": f"{lat},{lng}",
        "heading": str(left_heading),
        "pitch": "0",
        "key": api_key,
    }
    params_right = {
        "size": "640x640",
        "location": f"{lat},{lng}",
        "heading": str(right_heading),
        "pitch": "0",
        "key": api_key,
    }

    heading_dir = os.path.join(session_dir, "heading")
    print(f"  Heading method: left={left_heading}°, right={right_heading}°")
    print(f"  Output: {heading_dir}/left.jpg + right.jpg")

    if dry_run:
        return

    os.makedirs(heading_dir, exist_ok=True)
    # Pass both params together so the library names them gsv_0.jpg and gsv_1.jpg
    results = google_streetview.api.results([params_left, params_right])
    results.download_links(heading_dir)
    os.rename(os.path.join(heading_dir, "gsv_0.jpg"), os.path.join(heading_dir, "left.jpg"))
    os.rename(os.path.join(heading_dir, "gsv_1.jpg"), os.path.join(heading_dir, "right.jpg"))


def capture_position_method(
    lat: float, lng: float, api_key: str,
    heading: float, offset_meters: float,
    session_dir: str, dry_run: bool
) -> None:
    lat_right, lng_right = calculate_offset_coordinates(lat, lng, offset_meters)

    params_left = {
        "size": "640x640",
        "location": f"{lat},{lng}",
        "heading": str(heading),
        "pitch": "0",
        "key": api_key,
    }
    params_right = {
        "size": "640x640",
        "location": f"{lat_right},{lng_right}",
        "heading": str(heading),
        "pitch": "0",
        "key": api_key,
    }

    position_dir = os.path.join(session_dir, "position")
    print(f"  Position method: left=({lat:.6f},{lng:.6f}), right=(+{offset_meters}m east)")
    print(f"  Output: {position_dir}/left.jpg + right.jpg")

    if dry_run:
        return

    os.makedirs(position_dir, exist_ok=True)
    # Pass both params together so the library names them gsv_0.jpg and gsv_1.jpg
    results = google_streetview.api.results([params_left, params_right])
    results.download_links(position_dir)
    os.rename(os.path.join(position_dir, "gsv_0.jpg"), os.path.join(position_dir, "left.jpg"))
    os.rename(os.path.join(position_dir, "gsv_1.jpg"), os.path.join(position_dir, "right.jpg"))


def update_catalog(catalog_path: str, entry: dict, dry_run: bool) -> None:
    if dry_run:
        print(f"\n  catalog.json entry that would be added:")
        print(json.dumps(entry, indent=2))
        return

    catalog: list = []
    if os.path.exists(catalog_path):
        with open(catalog_path, "r", encoding="utf-8") as f:
            catalog = json.load(f)

    # Avoid duplicate session IDs (e.g. if re-run at same second)
    catalog = [c for c in catalog if c.get("id") != entry["id"]]
    catalog.append(entry)

    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture stereo image pairs from Google Street View")
    parser.add_argument("--lat", type=float, required=True, help="Latitude coordinate")
    parser.add_argument("--lng", type=float, required=True, help="Longitude coordinate")
    parser.add_argument("--api_key", required=True, help="Google Street View API key")
    parser.add_argument("--method", choices=["heading", "position", "both"], default="both",
                        help="Stereo capture method (default: both)")
    parser.add_argument("--heading", type=float, default=0, help="Base camera heading in degrees (default: 0)")
    parser.add_argument("--heading_offset", type=float, default=3.0,
                        help="Heading variation in degrees for heading method (default: 3.0)")
    parser.add_argument("--position_offset", type=float, default=5.0,
                        help="Lateral offset in meters for position method (default: 5.0)")
    parser.add_argument("--label", type=str, default=None,
                        help="Human-readable slug for this session (e.g. crissy-field). "
                             "Defaults to lat_lng if omitted.")
    parser.add_argument("--output_dir", type=str, default="output",
                        help="Root output directory (default: output)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print what would be written without calling the API or creating files")
    args = parser.parse_args()

    now = datetime.now(timezone.utc)
    raw_label = args.label if args.label else f"{args.lat:.4f}_{args.lng:.4f}"
    label = sanitize_label(raw_label)
    session_id = build_session_id(now, label)
    session_dir = os.path.join(args.output_dir, session_id)
    catalog_path = os.path.join(args.output_dir, "catalog.json")

    methods_run: list = []

    print(f"{'[DRY RUN] ' if args.dry_run else ''}Session: {session_id}")
    print(f"  Location: {args.lat}, {args.lng}  Heading: {args.heading}°")
    print(f"  Method: {args.method}")

    if not args.dry_run:
        os.makedirs(session_dir, exist_ok=True)

    if args.method in ["heading", "both"]:
        print("\nCapturing heading variation pair...")
        capture_heading_method(
            args.lat, args.lng, args.api_key,
            args.heading, args.heading_offset,
            session_dir, args.dry_run
        )
        methods_run.append("heading")

    if args.method in ["position", "both"]:
        print("\nCapturing position offset pair...")
        capture_position_method(
            args.lat, args.lng, args.api_key,
            args.heading, args.position_offset,
            session_dir, args.dry_run
        )
        methods_run.append("position")

    # Write capture.json for this session
    capture_meta = {
        "timestamp": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "label": label,
        "lat": args.lat,
        "lng": args.lng,
        "heading": args.heading,
        "heading_offset_deg": args.heading_offset,
        "position_offset_meters": args.position_offset,
        "method": args.method,
        "image_size": "640x640",
    }

    if not args.dry_run:
        with open(os.path.join(session_dir, "capture.json"), "w", encoding="utf-8") as f:
            json.dump(capture_meta, f, indent=2)
    else:
        print(f"\n  capture.json that would be written to {session_dir}/:")
        print(json.dumps(capture_meta, indent=2))

    # Update catalog
    catalog_entry = {
        "id": session_id,
        "label": label,
        "timestamp": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "lat": args.lat,
        "lng": args.lng,
        "heading": args.heading,
        "methods": methods_run,
    }
    update_catalog(catalog_path, catalog_entry, args.dry_run)

    if not args.dry_run:
        print(f"\nCapture complete. Session saved to: {session_dir}")
        print(f"Catalog updated: {catalog_path}")


if __name__ == "__main__":
    main()
