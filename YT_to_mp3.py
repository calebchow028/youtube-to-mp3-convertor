#import YoutubeDL from yt_dlp
from yt_dlp import YoutubeDL

#get amount of urls
amount = int(input("How many urls to convert? "))

#create urls list
urls = []

#get all urls
for num in range(amount):
    url = input(f"url #{num + 1}: ")
    urls.append(url)

#config dictionary
ydl_opts = {
    "format": "bestaudio/best",   #download best audio
    "outtmpl": "%(title)s.%(ext)s",  #save file as video title and ext
    "postprocessors": [{
        "key": "FFmpegExtractAudio",  #extract audio
        "preferredcodec": "mp3",     #preferred ext mp3
        "preferredquality": "192"    #bitrate
    }]
}

#download and convert all urls
with YoutubeDL(ydl_opts) as ydl:
    ydl.download(urls)