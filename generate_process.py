#process folder inside user_uploads and process them
#this file looks for new folders in user_uploads and convert them to reel if not converted(not happen in parallel)
# app remain sacalable
#keeps on running for the folders
#convert desc to mp4;(text to speech)

#once folder name is inside done.txt it will not be process again
from text_to_audio import text_to_speech_file
import os
import time
import subprocess

def text_to_audio(folder):
    print(folder)
    with open(os.path.join("user_uploads", folder, "desc.txt"), "r") as f:
        text = f.read()
        print(text,folder)
        text_to_speech_file(text,folder)

def create_reel(folder):
    command = f'''ffmpeg -f concat -safe 0 -i user_uploads/{folder}/input.txt -i user_uploads/{folder}/audio.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=decrease, pad=1080:1920:(ow- iw)/2:(oh- ih)/2:black" -c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p static/reels/{folder}.mp4'''
    subprocess.run(command, shell=True, check=True)
    #run as shell command to convert images and audio.mp3 to video check =true dont show any error
    print(folder)


if __name__=="__main__":
    while True:
        print("Processing folders...")
        with open("done.txt","r") as f:
            done_folders=f.readlines()
            
        done_folders=[f.strip() for f in done_folders]    
        folders=os.listdir("user_uploads")
        for folder in folders:
            if(folder not in done_folders):
                text_to_audio(folder) #generate audio.mp3 from desc.txt
                create_reel(folder) # convert images and audio.mp3 to video
                #after folder is processed write that folder name in done
                with open("done.txt","a") as f:
                    f.write(folder+"\n")
        time.sleep(4)        