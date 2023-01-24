import moviepy.editor as mpy 
from moviepy.video.fx.all import crop
from skimage.filters import gaussian


#Description: provide a video
    #and it gives you a vertical blur background & zoomed in tiktok format video

#run script with ➡️ python3 tiktokformatter.py

#source: my own with help of Chatgtp

#instructions
    #1. 🧪 give a target file (so far mp4 horizontal 1280x720) and put it in the "bulkToBeFormatted" folder
        #target = mpy.VideoFileClip("bulkToBeFormatted/u1d82w.mp4")
    #2. 💥change where the files gets exported (in the "formattedForTiktok" folder)
        #final_clip.write_videofile("my_concatenation7.mp4", fps=30, audio_codec="aac")


def blur(image):
    """ Returns a blurred (radius=8 pixels) version of the image """
    return gaussian(image.astype(float), sigma=10)


#target file🧪
target = mpy.VideoFileClip("content/u1d82w.mp4")#.subclip(0,5) to test only the first 5 seconds

#crops the sides
cropped_target = crop(target, x1=int(target.w*0.34), x2=-int(target.w*0.34))

#zooms in by 210%, but you can change it
zoomed_target = cropped_target.resize(height=target.h*2.10, width=target.w*2.10)

#blurs the background
background_blurred = zoomed_target.fl_image( blur )

#zooms in
zoomed_target = crop(target, x1=int(target.w*0.16), x2=-int(target.w*0.16))

#adds the clips together, zoomed_target in center & exports it💥
final_clip = mpy.CompositeVideoClip([background_blurred, zoomed_target.set_pos(('center', 'center'))])
final_clip.write_videofile("formattedForTiktok/my_concatenation7.mp4", fps=30, audio_codec="aac")


#run script with ➡️ python3 tiktokformatter.py

