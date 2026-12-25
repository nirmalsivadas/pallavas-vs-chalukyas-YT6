# Final V4 production report

## Delivery
- Final H.264/AAC MP4: 1080 × 1920, 30 fps, 5,363 frames.
- Video duration: 178.766667 s; audio stream duration: 178.756009 s.
- Original narration SHA-256: 4f52dacaf3a254f876beb5b2b9bf1753e12088fab4b533c90e74bc1c94e28e2d.
- Source narration matches the V3 source byte-for-byte. Narration gain in the mix is unity; no speed change or trim. AAC encoding is used for the final mixed soundtrack.
- English SRT is byte-identical to V3; existing styled ASS retained and embedded. Sample frames were inspected.
- Full FFmpeg decode returned 0 with no errors.
- V1–V3 files were not modified.

## Editorial changes
- All ten supplied 756 × 1344 Nano Banana paintings integrated in their corresponding scene slots.
- New painted cutaways have mild camera motion, localized image-plane movement, drifting dust, and an impact accent at 72.55 s. Existing articulated troop/horse/elephant animations retained on other battle shots. Paintings are not independently rigged characters.
- Between 80.15 and 87.3 s the translucent, hatched Pallava reach extends to Vatapi; it recedes between 91.77 and 97.5 s as Badami Chalukya power returns. This is a schematic indication of military reach and temporary influence, not a proven continuous annexation corridor. The exact boundaries and march route are uncertain.
- Earlier and later V3 geographic transitions and route animations retained. The base atlas uses geographic Basemap data; QGIS and the Windows production directory were not accessible.
- Retained original V3 score and contextual effects (marching, armour, horse/elephant percussion, clashes and bells); boosted effects in battle intervals, added low wind/dust ambience and remixed with speech-responsive ducking. Effects remain synthesized/procedural, not recorded foley.
- V4 animation rendered at 720 × 1280, then scaled to 1080 × 1920, as in V3. Unchanged opening and closing segments were reused; updated segments rendered at native 30 fps.

## Sources for the Vatapi change
- Archaeological Survey of India, *Cave-Temples of the Pallavas*, digital archive: https://ignca.gov.in/Asi_data/58405.pdf (capture around 642 and Pallava sway in the southern Chalukya dominions).
- *The Chalukyas of Badami*, digital archive: https://ignca.gov.in/Asi_data/48215.pdf (occupation of Badami and surrounding regions, followed by recovery).
- Existing V3 historical research remains included.

## GitHub
Repository: https://github.com/nirmalsivadas/pallavas-vs-chalukyas-YT6
Repository metadata was accessible; both attempts to write (contents API and Git blob API) returned HTTP 403: Resource not accessible by integration. Nothing was committed or pushed. The binary MP4 is also larger than GitHub's regular 100 MB per-file limit and would require Git LFS or a release asset.
