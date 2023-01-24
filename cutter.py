import moviepy.editor as mpy 

#Description: provide 1 video and ideal length (sec) & it cuts/exports into multiple piece

#run script with ➡️ python3 cutter.py 

#source: my own with help of Chatgtp

#instructions
    #1. 🧪select a target .mp4 video to be cut & put in the "bulkContentToBeCut" folder
    #2. give in seconds the length of cuts clips
    #3. give in seconds the start time
    #4.💥 export to the "cuttedContent" folder


#target file (the one we want to cut)🧪
target = mpy.VideoFileClip("bulkContentToBeCut/5p0oi00000004.mp4")

#duration, and start time
duration = target.duration
subclip_duration = 60
start_time = 0


#for loop that cuts💥
while start_time < duration:
    subclip = target.subclip(start_time, start_time + subclip_duration)
    subclip.write_videofile("cuttedContent/subclip_{}.mp4".format(start_time), fps=30, audio_codec="aac")
    start_time += subclip_duration



#run script with ➡️ python3 cutter.py 