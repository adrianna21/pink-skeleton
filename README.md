# Pink skeleton

A webcam toy: windows on the screen reveal a glowing skeleton that follows your head, body and hands.

## Files

- `xray-windows.html`: the finished single file. Open it in a browser and allow the camera.
- `ui/index.html`: the editable source.
- `ui/bones.js`: the packed bone meshes.
- `build.py`: packs `ui/` into `xray-windows.html`.

The two have different hair right now: `xray-windows.html` has straight bangs, `ui/` has newer layered hair. Building replaces the finished file with whatever is in `ui/`.

## Edit and build

Preview at http://localhost:8792:

    python3 -m http.server 8792 --bind 127.0.0.1 --directory ui

Pack the single file:

    python3 build.py

## Privacy

Your camera video is processed in your browser and is not uploaded. Photos and recordings are saved only when you press the buttons. The page does need the internet: it downloads the tracking library from jsDelivr, the tracking models from Google, and fonts from Google Fonts.

## If something is off

- Use a recent Chrome, Edge, Safari or Firefox with WebGL 2.
- If the camera won't start when you open the file directly, run the preview command above and open the localhost address.

## License

The code is under the [MIT License](LICENSE). The bone meshes, in `ui/bones.js` and inside `xray-windows.html`, are not: they stay under CC BY 4.0, credited below.

## Credits

Bones: BodyParts3D, © The Database Center for Life Science, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Meshes were taken from [human-atlas](https://github.com/ashemag/human-atlas), then reduced to the upper body and repacked. Keep this credit, and the one in the Skull model panel, when sharing.
