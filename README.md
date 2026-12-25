# X-ray windows

A webcam toy: windows on the screen reveal a glowing skeleton that follows your head, body and hands.

## Files

- `xray-windows.html`: the finished single file. Open it in a browser and allow the camera.
- `ui/index.html`: the editable source.
- `ui/bones.js`: the packed bone meshes.
- `build.py`: packs `ui/` into `xray-windows.html`.

`ui/` can be ahead of `xray-windows.html`. Building replaces the finished file with whatever is in `ui/`.

## Edit and build

Preview at http://localhost:8792:

    python3 -m http.server 8792 --bind 127.0.0.1 --directory ui

Pack the single file:

    python3 build.py

An internet connection is needed, because the tracking library (MediaPipe) loads from a CDN.

## Credits

Bones: BodyParts3D, © The Database Center for Life Science, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Meshes were taken from [human-atlas](https://github.com/ashemag/human-atlas), then reduced to the upper body and repacked. Keep this credit, and the one in the Skull model panel, when sharing.
