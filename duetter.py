import moviepy.editor as mpy 
import random




#Description: provide 1 target video & 1 duet video to be combined

#run script with ➡️ python3 duetter.py

#source: my own with help of Chatgtp

#instructions
    #1. 🧪select a target & duet .mp4 video to be cut & put in the "duetInputs" folder
    #2. (optional) change the idea width and height of target
    #3. 💥final video will be exported to "duetOutputs" folder and make sure to name it


# add the ideal dimesions of target (duet will automatically copy dimensions)
# make sure to uncomment target resize
# width = 540
# height = 960


#input the target video🧪
target = mpy.VideoFileClip("duetInputs/dumbgenius2.mp4")#.resize(width=width, height=height)
#makes the width, height & duration
targetwidth, targetheight = target.size
targetlength = target.duration

#input the duet video🧪
duetfile = mpy.VideoFileClip("duetInputs/q2f68w.mp4").resize(height=targetheight)
#makes the width, height & duration
duetwidth, duetheight = duetfile.size
duetlength = duetfile.duration



#pick a random part in duet video
x = random.randint(0, (int(duetlength) - int(targetlength)))
y = x + targetlength
duetrandomclip = duetfile.subclip(x,y)


#crop the y axis (still expriemental)
# y1=((duetheight - targetheight)/2), y2=((duetheight - targetheight)/2 * -1


#duet is larger horizontally it will crop the sides to be the same as target video
duet = duetrandomclip.set_duration(target.duration).crop(x1=((duetwidth - targetwidth)/2), x2=((duetwidth - targetwidth)/2 * -1))

#combines target & duet files💥
final_clip = mpy.clips_array([[target,duet]])
final_clip.write_videofile("duetOutputs/duetted2.mp4", fps=30, audio_codec="aac")


#run script with ➡️ python3 duetter.py








