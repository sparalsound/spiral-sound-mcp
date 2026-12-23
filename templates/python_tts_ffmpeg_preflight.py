"""
Reference Python pipeline:
  1. Queries Spiral Sound 16-language TTS FinOps Router before selecting a synthesis tier.
  2. Runs preflight ITU-R BS.1770-4 LUFS / Amazon ACX compliance inspection on generated audio.
  3. Extracts the exact calibrated two-pass FFmpeg -af mastering command.

Usage:
  export APIFY_API_TOKEN="apify_api_..."
  python python_tts_ffmpeg_preflight.py
"""

from __future__ import annotations

import json
import os
import urllib.request
from typing import Any, Dict, List

APIFY_BASE = "https://api.apify.com/v2/acts"


def call_spiral_sound_actor(actor_slug: str, payload: Dict[str, Any], token: str) -> List[Dict[str, Any]]:
    url = f"{APIFY_BASE}/spiral-sound~{actor_slug}/run-sync-get-dataset-items"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN environment variable (https://console.apify.com/settings/integrations).")

    # Step 1: Route lowest-cost commercial TTS plan across multilingual workloads
    quotes = call_spiral_sound_actor(
        "ai-voice-tts-cost-estimator",
        {
            "billingCycle": "annual",
            "retakeFactor": 1.35,
            "workloads": [
                {"label": "Korean 2hr Dub", "language": "ko", "finishedMinutes": 120},
                {"label": "Spanish 2hr Dub", "language": "es", "finishedMinutes": 120},
            ],
        },
        token,
    )
    for q in quotes:
        print(f"[{q['label']}] Winner: {q['lowest_studio_vendor']} ({q['lowest_studio_tier']}) -> ${q['lowest_studio_monthly_usd']}/mo")

    # Step 2: Run audio compliance & two-pass FFmpeg loudnorm calibration
    qc_reports = call_spiral_sound_actor(
        "audiobook-acx-lufs-qc-validator",
        {
            "targetProfile": "acx_audiobook",
            "demoFallbackProfile": "fail_raw_tts",
        },
        token,
    )
    rep = qc_reports[0]
    print(f"[Audio QC] ACX={rep['acx_score']} | LUFS={rep['integrated_lufs']} | TruePeak={rep['true_peak_dbtp']} dBTP")
    print(f"[Calibrated FFmpeg Command] {rep['ffmpeg_cli_command']}")


if __name__ == "__main__":
    main()
