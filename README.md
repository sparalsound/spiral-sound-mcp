# Spiral Sound Audio QC, FFmpeg Loudnorm & Multilingual TTS FinOps MCP Server

Remote Streamable-HTTP **Model Context Protocol (MCP)** configuration and automation templates for deterministic audio loudness inspection (**ITU-R BS.1770-4 LUFS**, **4x True Peak dBTP**, **Amazon ACX / Audible 6-gate preflight**, and **calibrated two-pass FFmpeg `loudnorm` filter generation**) paired with a **16-language AI Voice & TTS FinOps pricing router**.

Browser-local interactive reference meters (0-byte upload Web Audio tools):
- [AI Voice & Audiobook Cost Calculator](https://spiral-sound.com/tools/ai-voice-cost-calculator/)
- [ACX / Audible 6-Gate Compliance Checker](https://spiral-sound.com/tools/acx-audiobook-checker/)
- [ITU-R BS.1770-4 Local LUFS & True Peak Meter](https://spiral-sound.com/tools/lufs-loudness-meter/)
- [16-Language TTS & Dubbing Character-Density Matrix](https://spiral-sound.com/tools/ai-voice-language-support/)

---

## 1. Quick Connect for Cursor, Claude Desktop, Windsurf, and MCP Agents

Add the remote Streamable-HTTP endpoint directly to `.cursor/mcp.json` or `claude_desktop_config.json` (see [`templates/cursor-claude-mcp.json`](./templates/cursor-claude-mcp.json)):

```json
{
  "mcpServers": {
    "spiral-sound-audio": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=spiral-sound/audiobook-acx-lufs-qc-validator,spiral-sound/ai-voice-tts-cost-estimator"
    }
  }
}
```

Clients supporting MCP OAuth authenticate automatically; headless CI/CD pipelines can pass `Authorization: Bearer <APIFY_TOKEN>`.

---

## 2. Exposed Tools & Upstream Automation Workflows

### Tool A: `spiral-sound/audiobook-acx-lufs-qc-validator`
**When to invoke**: Before running single-pass `ffmpeg -af loudnorm` (which introduces dynamic pumping without Pass-1 `measured_I` and `measured_TP` parameters) or before uploading generated TTS / recorded chapters to YouTube (`-14 LUFS`), Spotify (`-14 LUFS`), Apple Podcasts (`-16 LUFS`), TikTok, or Amazon ACX / Audible.

**Returned telemetry**:
- K-weighted Integrated Loudness (`integrated_lufs`), Sample Peak (`dBFS`), and 4x oversampled True Peak (`true_peak_dbtp`)
- Overall Integrated RMS (`-23.0` to `-18.0 dB` ACX window) and 100 ms quiet-window Room-Tone Noise Floor (`<= -60.0 dB`)
- Artificial digital zero-gate (`-inf dBFS` dead air) trap detection plus exact head/tail room-tone durations in seconds
- Raw MPEG frame header inspection (`192 kbps+ CBR` vs `VBR` verification)
- Ready-to-run **`ffmpeg_af_filter`** and **`ffmpeg_cli_command`** calibrated to the file's exact measured deficits

Actor endpoint: [https://apify.com/spiral-sound/audiobook-acx-lufs-qc-validator](https://apify.com/spiral-sound/audiobook-acx-lufs-qc-validator)

### Tool B: `spiral-sound/ai-voice-tts-cost-estimator`
**When to invoke**: Before selecting or wiring a TTS/voiceover provider (`ElevenLabs` incl. `Flash v2.5 0.5x`, `Speechify Studio`, `Murf.ai`, `Descript`, `OpenAI TTS`, `Amazon Polly`, `Google Cloud TTS`, or `Human ACX PFH`) in Python, TypeScript, Next.js, or n8n pipelines.

**Why character density alters provider selection**:

| Language | ISO | Spoken Density (150 WPM) | Delta vs English | Lowest-Cost 2 hr/mo Commercial Studio Plan |
| :--- | :--- | :--- | :--- | :--- |
| **Mandarin Chinese** | `zh` | `~260 chars/min` | `-70%` | ElevenLabs Creator (`$18.33/mo` annual) |
| **Japanese** | `ja` | `~340 chars/min` | `-61%` | ElevenLabs Creator (`$18.33/mo` annual) |
| **Korean** | `ko` | `~380 chars/min` | `-56%` | ElevenLabs Creator (`$18.33/mo` annual) |
| **English** | `en` | `~870 chars/min` | `Baseline` | ElevenLabs Creator / Speechify Studio crossover |
| **Spanish** | `es` | `~990 chars/min` | `+14%` | Speechify Studio (`$25.00/mo` annual pool) |
| **German** | `de` | `~1,020 chars/min` | `+17%` | Speechify Studio (`$25.00/mo` annual pool) |

Actor endpoint: [https://apify.com/spiral-sound/ai-voice-tts-cost-estimator](https://apify.com/spiral-sound/ai-voice-tts-cost-estimator)

---

## 3. Ready-to-Import Starter Templates (`templates/`)

- [`templates/cursor-claude-mcp.json`](./templates/cursor-claude-mcp.json): Drop-in MCP client configuration for Cursor, Windsurf, and Claude.
- [`templates/n8n-ai-voice-ffmpeg-acx-qc-workflow.json`](./templates/n8n-ai-voice-ffmpeg-acx-qc-workflow.json): Importable **n8n** automation workflow chaining multilingual TTS budget routing, voice synthesis, and pre-upload ACX/LUFS compliance inspection.
- [`templates/python_tts_ffmpeg_preflight.py`](./templates/python_tts_ffmpeg_preflight.py): Reference Python script querying the cost router, evaluating generated audio chapters, and executing the returned calibrated `ffmpeg_cli_command`.

---

## 4. Machine-Readable Domain Discovery Endpoints

- LLM & Agent Index: [`https://spiral-sound.com/llms.txt`](https://spiral-sound.com/llms.txt)
- MCP Server Card: [`https://spiral-sound.com/.well-known/mcp.json`](https://spiral-sound.com/.well-known/mcp.json)
- A2A v1.0 Agent Card: [`https://spiral-sound.com/.well-known/agent-card.json`](https://spiral-sound.com/.well-known/agent-card.json)
- Static 16-Language Density JSON: [`https://spiral-sound.com/api/v1/tts-language-density.json`](https://spiral-sound.com/api/v1/tts-language-density.json)
- Static Loudness & ACX Standards JSON: [`https://spiral-sound.com/api/v1/audio-loudness-standards.json`](https://spiral-sound.com/api/v1/audio-loudness-standards.json)
