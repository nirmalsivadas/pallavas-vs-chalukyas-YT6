# Pallava vs Chalukya — Production Report

## Actual outputs
- Final H.264 MP4: `renders/Pallava_vs_Chalukya_War_for_Southern_India.mp4`
- Ten 1080×1919 geographic map plates: `assets/maps/plates/`
- Map contact sheet: `assets/maps/map_contact_sheet.jpg`
- Original narration copied unchanged: `source-audio/original_narration.mp3`
- Original transcript copied byte-for-byte: `source-audio/narration_transcript_original.txt`
- Original narration hash: `4f52dacaf3a254f876beb5b2b9bf1753e12088fab4b533c90e74bc1c94e28e2d`
- Original transcript hash: `6c1d7f97e107d19d768e5d22885640f97796168a35044852227b89867bb2cb21`

## Verified render properties
- Runtime: 178.756009 seconds (under 180 seconds)
- Frame size: 1080×1920 (9:16)
- Frame rate: 30 fps
- Video: H.264, yuv420p
- Audio: AAC, 44.1 kHz stereo
- Full narration sample timeline preserved at 178.755873 seconds; no time-stretching or voice trimming was applied.

## Map production method and limitations
- Ten actual map PNGs were generated using the locally installed Matplotlib Basemap coastline/country-boundary dataset. The runtime did not contain QGIS, `qgis_process`, PyQGIS, or a QGIS MCP endpoint; the QGIS script in `scripts/qgis/` was not executed.
- Historical areas are broad, translucent, dashed regional influence envelopes, not exact political borders. Rivers are generalized traces; campaign arrows are explicitly schematic. Pullalur and Peruvalanallur are regional callouts; Pariyala and Suramara are not assigned invented coordinates.
- The maps are geographically oriented around the Deccan and southern peninsula and include Kanchipuram, Vatapi/Badami, Aihole, Vengi, Godavari, Krishna and Kaveri.
- The map labels in the Vatapi scene have some crowding around the Vatapi/Aihole cluster; the map is usable as a first cut but requires cartographic polish before publication.

## Animation and sound
- Map transitions, subtle camera push-ins, animated route reveals and moving markers were rendered in the first eight scenes. The final two map scenes use slow camera movement with the route/callout embedded in their plates.
- A short procedural vector battlefield vignette was composited during the Vatapi sequence, with infantry silhouettes, spears, cavalry/horse and an elephant silhouette plus a brief sword-clash effect. It is stylized motion graphics, not character animation or a photorealistic reconstruction.
- An original synthesized low-level drone/percussion bed and synthesized contextual effects (march/hoof pulse, distant low animal-like texture, metallic clash, temple bell) were mixed beneath the narration. These are synthetic placeholders, not recorded historical foley or a licensed orchestral score.

## Not completed / blockers
- The Windows project path `C:\Users\Nirmal\Social Media\Universal Video Production Pipeline\projects\pallava-chalukya-wars` was not mounted in this execution environment. The Windows PowerShell setup script could not be run here; PowerShell, QGIS and the QGIS MCP connection were not available.
- The requested five Nano Banana images were not generated because Nano Banana was not connected in this environment. The five prepared prompts are included unchanged in `assets/images/nano_banana/`.
- Previous local projects (Magadha, Indus Valley, Chola Empire, Chola–Chalukya Wars, Tripartite Struggle) could not be inspected because the Windows pipeline folder was inaccessible.
- No GitHub uploads were attempted.

This is a real rendered first cut, not a claim that the QGIS/Nano Banana workflow or premium finishing pass is complete.
