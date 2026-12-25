# Pallava–Chalukya Wars — V3 production and QA report

## Delivered cut
V3 is separate from V1 and V2. This is a **rendered interim V3 cut pending the ten requested Nano Banana paintings**, not a claim of final premium painterly quality. No source was overwritten and no GitHub uploads were attempted. The requested Windows path, QGIS/PyQGIS and previous Windows projects were unavailable; the existing accessible V2 workspace was used instead. All output was produced in the accessible project directory.

## Actual changes
- Ten refined map plates and ten caption-safe layout exports. Larger capital names and leader lines, refined label positions, separate caption band, consistent legend and explicit uncertainty language. V2 geographical backdrop and reconstructed region shapes retained. No independently verified new period-specific boundaries were available; interpretive metadata improved. See `RESEARCH_V3.md` and `political_states.geojson`.
- Five geographic territory reveal/retreat transitions, route animation (including the Kaveri advance and a schematic withdrawal), pulsing capitals and eased camera movement. Regional insets and a complete allied/feudatory political atlas remain incomplete. Some labels can still overlap when the route crosses them.
- Six animated reconstruction sequences, nominal 37.35 seconds (20.9% of duration, excluding dissolve weighting). Maps occupy about 79.1% before dissolve weighting. Ranks with 30-phase walking cycles, shields, spears, cavalry, elephant cycles, depth layers, dust particles, simple sandstone and city backdrops, and two sword-contact cues at 72.55 and 118.40 s. Four reusable sprite sheets and four backgrounds exported. These are original stylized procedural graphics, not painterly or realistically rigged historical figures, and do not reproduce documented formations. The temple scene is a generalized architectural reconstruction, not a verified depiction of Kailasanatha or a specific royal ceremony. No generated illustrations were incorporated. Ten copy-ready prompts and replacement-slot metadata are provided; source supports inserting the supplied paintings into the timed slots without changing the narration.
- 73 phrase-based English captions; SRT, ASS and editable TSV/JSON exported. Delivery tags removed; normalized caption text exactly matches the authoritative transcript. Timing follows detected silence boundaries, manually assigned phrase groups and proportional splitting of long groups. No automatic phoneme/word forced alignment or full listening verification was available; exact speech-caption synchronization has not been certified. The rendered frames were visually checked for lower-safe-area placement.
- Retained V2 original soundfont score, mixed layered varied footsteps, equipment, hoof-like and heavy steps, wind, bells and metallic contact accents, speech-responsive ducking, and modest swells. Retained source narration at unity gain. All additional foley remains generated/procedural, not professional recorded battlefield ambience. No new recorded sound library was available. Audio stems and lossless final mix included.

## Technical QA (actual outputs)
| Check | Result |
|---|---|
| H.264, vertical | h264, 1080 × 1920 |
| Frame rate | 30/1; all 5363 picture samples rendered at 30 fps in six independent segments; no 15 fps frame doubling |
| Video duration | 178.766667 seconds |
| AAC audio duration | 178.756009 seconds |
| Under 180 s | Pass |
| Full video/audio decode | Pass, no decoder errors |
| Native motion check | 5363 decoded frames; 3 exactly equal adjacent downsampled grayscale frames across full video; 0 among 939 sampled battle-interior adjacent comparisons |
| Narration source | Byte-identical MP3 and transcript; SHA-256 recorded in `qa/source_hashes.txt` |
| Voice samples | 7,883,136 original decoded samples retained at unity gain, padded to 7,883,140 only at tail; no trim, time-stretch, regeneration or voice filtering |
| Final programme loudness | -20.0 LUFS; true peak -2.2 dBFS |
| Visual review | 13 sampled final frames plus map plate contact sheet checked; not a full human playback review |

The final MP4 encodes a mixed AAC track; the MP3 source remains byte-identical, not bit-for-bit embedded inside the AAC mix. Static plates are 1080×1920; the picture animation uses a 720×1280 working raster scaled to 1080×1920, captions rendered at final resolution. The adjacent-frame check is a downsampled diagnostic, not a certification of perceived fluidity or optical motion. No final claim of premium illustration, precise historical boundaries, professional foley, or word-level sync is made. The missing Nano Banana paintings are the central remaining artistic blocker.

## Editable files
`atlas.py`, `render_v3.py`, `v2_motion_reference.py`, `audio_mix_v3.py`, `assemble_v3.py`, `subtitles/`, `political_states.geojson`, `work/` map layers, `assets/battlefield/`, `assets/images/nano_banana/`, `audio/` lossless stems, `source-audio/`, and `qa/`. Segment MP4s and full final MP4 are separate from the compact editable source archive; the six segments can be regenerated from the included source and map layers. Linux font paths and the local Python/Basemap/OpenCV/FFmpeg dependencies need adaptation on Windows. No QGIS export is claimed.
