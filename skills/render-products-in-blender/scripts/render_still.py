"""Render an existing Blender scene to a new delivery directory."""
import argparse
from pathlib import Path
import sys

import bpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--camera")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if not args.name.strip() or args.name in {".", ".."} or Path(args.name).name != args.name:
        parser.error("--name must be a filename stem")
    if not bpy.data.filepath:
        parser.error("Open the source .blend first")
    scene = bpy.context.scene
    camera = scene.objects.get(args.camera) if args.camera else scene.camera
    if camera is None or camera.type != "CAMERA":
        parser.error("Select an existing scene camera")
    if scene.render.use_multiview:
        parser.error("This helper expects a single-view still")
    directory = args.output.expanduser().resolve()
    directory.mkdir(parents=True, exist_ok=False)
    png = directory / (args.name + ".png")
    scene.camera = camera
    scene.render.image_settings.file_format = "PNG"
    scene.render.use_file_extension = True
    # Save As relocates paths relative to the source scene to their new base.
    scene.render.filepath = bpy.path.relpath(str(png))
    bpy.ops.wm.save_as_mainfile(filepath=str(directory / (args.name + ".blend")),
                                relative_remap=True)
    bpy.ops.render.render(write_still=True)
    if not png.is_file():
        raise RuntimeError(f"Expected rendered still at {png}")


if __name__ == "__main__":
    main()
