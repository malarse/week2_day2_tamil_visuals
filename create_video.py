import imageio.v2 as imageio
import numpy as np
from PIL import Image

def create_video():
    try:
        image = Image.open("image1_base.png").convert("RGB")
        width, height = image.size

        writer = imageio.get_writer(
            "tamil_video.mp4",
            fps=24,
            codec="libx264"
        )

        for i in range(120):
            zoom = 1 + (i / 120) * 0.08
            new_width = int(width / zoom)
            new_height = int(height / zoom)

            left = (width - new_width) // 2
            top = (height - new_height) // 2

            frame = image.crop(
                (left, top, left + new_width, top + new_height)
            ).resize((width, height))

            writer.append_data(np.array(frame))

        writer.close()
        print("Video created: tamil_video.mp4")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    create_video()