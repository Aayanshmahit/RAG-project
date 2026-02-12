#import os
import subprocess

"""files = os.listdir("Videos")
for file in files:
    #print(file)
    tutorial_name = file.split("[")[0].split(".")[1]
    tutorial_num = file.split(".")[0]
    print(tutorial_num , tutorial_name)
    
    subprocess.run(["ffmpeg" , "-i" , f"videos/{file}" , f"audios/{tutorial_name}_{tutorial_num}.mp3"])"""

sample = subprocess.run([
    "ffmpeg",
    "-i", r"C:\RAG Project\audios\Gradient_Descent_From_Scratch_End_to_End_Gradient_Descent_Gradient_Descent_Animation_56.mp3",
    "-ss", "0", "-t", "10",
    "-acodec", "copy",
    "sample.mp3"
])   