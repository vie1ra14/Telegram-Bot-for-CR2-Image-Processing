# type: ignore
import os
from pathlib import Path
import rawpy
import cv2

PATH_IMAGE = Path(__file__).parent / "photos"


def convertRAWtoJPG():
    pasta = PATH_IMAGE

    for root, dirs, files in os.walk(pasta):
        for file in files:

            if not file.lower().endswith(".cr2"):
                continue

            input_path = Path(root) / file
            output_path = input_path.with_suffix(".jpg")

            if output_path.exists():
                continue

            print(f"Converting: {input_path.name}")

            with rawpy.imread(str(input_path)) as raw:
                rgb = raw.postprocess(
                    output_color=rawpy.ColorSpace.sRGB,  # type: ignore
                    output_bps=8,
                    use_camera_wb=True
                )

            bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
            height = bgr.shape[0]
            width = bgr.shape[1]
            if height > width:
                proporcao = float(width/height)
                newWidth = 1621
                newHeight = int(newWidth*proporcao)
                newbgr = cv2.resize(bgr, (newHeight, newWidth))
            else:
                proporcao = float(width/height)
                newWidth = 1080
                newHeight = int(newWidth * proporcao)
                newbgr = cv2.resize(bgr, (newHeight, newWidth))

            cv2.imwrite(
                str(output_path),
                newbgr,
                [cv2.IMWRITE_JPEG_QUALITY, 95]
            )

    print('All files converted.')


if '__main__' == __name__:
    convertRAWtoJPG()
