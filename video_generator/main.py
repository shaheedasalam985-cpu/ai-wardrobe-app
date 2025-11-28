from moviepy.video.compositing.CompositeVideoClip import CompositeVideoClip
from moviepy.video.VideoClip import TextClip

def generate_video():
    """
    Generates a simple video with a text clip.
    """
    # Create a text clip
    txt_clip = TextClip(text="Hello, world!", font_size=70, color='white', size=(640, 480))

    # Set the duration of the clip
    txt_clip = txt_clip.with_duration(5)

    # Set the position of the text clip
    txt_clip = txt_clip.with_position('center')

    # Create a composite video clip
    final_clip = CompositeVideoClip([txt_clip])

    # Write the result to a file
    final_clip.write_videofile("hello_world.mp4", fps=24)

    print("Video 'hello_world.mp4' has been generated successfully!")

if __name__ == "__main__":
    generate_video()
