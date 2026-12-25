"""Packs ui/ into the single file xray-windows.html. Run: python3 build.py"""
import pathlib
here=pathlib.Path(__file__).parent; page=(here/'ui/index.html').read_text(); tag='<script src="bones.js"></script>'
assert page.count(tag)==1
(here/'xray-windows.html').write_text(page.replace(tag,'<script>/* packed bone meshes */\n'+(here/'ui/bones.js').read_text()+'</script>'))
print('Built xray-windows.html')
