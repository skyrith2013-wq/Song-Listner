from pathlib import Path
import yt_dlp
import time
import pygame
import random
import os

folder_path = Path("song_library")

theme = input("\nEnter Type You Want (Random/Specific/Playlist) or (Add/Delete) --> ").lower()

def options(text):
    
    if text == "p":
        pygame.mixer.music.pause()
        print("Paused")
    elif text == "s":
        pygame.mixer.music.stop()
        print("Stopped")
    elif text == "r":
        pygame.mixer.music.unpause()
        print("Resumed")
    else:
        print("Enter Something Valid!")


if theme == "specific":

    print("\nAvailable Playlists")

    for idx, file in enumerate(os.listdir(folder_path)):
        print(f"""{idx + 1}. '{file}'""")

    try:
        playlist_name = int(input("\nEnter Playlist Index Number --> "))

        playlist_name = os.listdir(folder_path)[playlist_name - 1]

    except:
        print("Enter Something Valid!")
        exit()

    playlist_path = folder_path / playlist_name

    if not playlist_path.exists():
        print("Playlist Not Found!")
        exit()

    print(f"\nAvailable Songs in '{playlist_name}' Playlist")

    for idx, file in enumerate(os.listdir(f"{folder_path}/{playlist_name}")):
        File = Path(file)
        print(f"""{idx + 1}. {repr(File.stem)}""")

    try:
        songname = int(input("\nEnter Song Index Number --> "))

        songname = os.listdir(playlist_path)[songname - 1]

    except:
        print("Enter Something Valid!")
        exit()

    song_path = folder_path / playlist_name / songname

    if song_path.exists():

        time.sleep(1.2)
        pygame.init()
        pygame.mixer.init()

        pygame.mixer.music.load(song_path)
        pygame.mixer.music.play()
        print("Now playing:", repr(song_path.stem))
        print("Song is playing!")

        while True:
            ask = str(input("P for Pause, R for Resume & S for Stop --> ")).lower()
            options(ask)

            if ask == "s":
                break
   
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

    else:
        print("That Song Don't Exist in Our Library!\nPlease Enter, The Youtube URL Of The Song")

        url = input("Enter URL --> ")
        name = str(input("Enter Name of The Song --> ")).lower()
        playlist = str(input("Enter Playlist of The Song --> ")).lower()

        options = {
            'format': 'bestaudio',
            'outtmpl': f"{folder_path}/{playlist}/{name}.%(ext)s",
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                ydl.download([url])
                print("✅ Downloaded!")

        except Exception as e:
            print("Enter a proper YouTube URL!")


elif theme == "random":

    all_files = [p for p in folder_path.rglob("*") if p.is_file()]

    pygame.init()
    pygame.mixer.init()

    def get_random_song():
        random_file = random.choice(all_files)
        return random_file

    for _ in all_files:

        time.sleep(1.2)
        random_file = get_random_song()
        pygame.mixer.music.load(random_file)
        pygame.mixer.music.play()

        random_file = Path(random_file)
        print("Now playing:", repr(random_file.stem))

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)


elif theme == "playlist":

    print("\nAvailable Playlists")
    for idx, file in enumerate(os.listdir(folder_path)):
        print(f"""{idx + 1}. '{file}'""")

    try:
        play = int(input("\nEnter Playlist Index Number --> "))

        play = os.listdir(folder_path)[play - 1]

    except:
        print("Enter Something Valid!")
        exit()

    if not play in os.listdir(folder_path):
        print("This Playlist Don't Exists")
        exit()

    print(f"\nAvailable Songs in '{play}' Playlist")
    for idx, file in enumerate(os.listdir(f"{folder_path}/{play}")):
        File = Path(file)
        print(f"""{idx + 1}. {repr(File.stem)}""")

    pygame.init()
    pygame.mixer.init()

    for file in os.listdir(f"{folder_path}/{play}"):
                
        time.sleep(1.2)
        pygame.mixer.music.load(f"{folder_path}/{play}/{file}")
        pygame.mixer.music.play()
        File = Path(file)
        print("\nNow playing:", repr(File.stem))

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

elif theme == "add":
    print("\nPlease Enter Youtube URL Of The Song")

    url = input("Enter URL --> ")
    name = str(input("Enter Name of The Song --> ")).lower()
    playlist = str(input("Enter Playlist of The Song --> ")).lower()

    options = {
        'format': 'bestaudio',
        'outtmpl': f"{folder_path}/{playlist}/{name}.%(ext)s",
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])
            print("Downloaded!")

    except Exception as e:
        print("Enter a proper YouTube URL!")

elif theme == "delete":
    Ask = str(input("What Do You Want To Delete (Playlist/File) --> ")).lower()

    if Ask == "playlist":

        print("\nAvailable Playlists")
        for idx, file in enumerate(os.listdir(folder_path)):
            print(f"""{idx + 1}. '{file}'""")

        try:
            dele = int(input("\nWhich One Do You Wanna Delete (Index Number) --> "))

            dele = os.listdir(folder_path)[dele - 1]

        except:
            print("Enter Something Valid!")
            exit()

        path = folder_path/dele

        if not path.exists():
            print("This Playlist Don't Exist!")
            exit()

        try:
            os.remove(path)
        
        except Exception as e:
            print("We don't Have Acsses to delete Your Files!")
            exit()

    elif Ask == "file":

        print("\nAvailable Playlists")
        for idx, file in enumerate(os.listdir(folder_path)):
            print(f"""{idx + 1}. '{file}'""")

        try:
            dele_play = int(input("\nFrom Which Playlist Is Your Song (Index Number) --> "))
            dele_play = os.listdir(folder_path)[dele_play - 1]

        except:
            print("Enter Something Valid!")
            exit()

        play = folder_path/dele_play

        if not play.exists():
            print("This Playlist Don't Exist!")
            exit() 

        if dele_play == []:
            print("This Folder Is Empty!")
            exit()

        print(f"\nAvailable Songs in '{dele_play}' Playlist")

        for idx, file in enumerate(os.listdir(f"{folder_path}/{dele_play}")):
            File = Path(file)
            print(f"""{idx + 1}. {repr(File.stem)}""")

        try:
            dele_file = int(input("\nWhich Song Do You Wanna Delete (Index Number) --> "))

            dele_file = os.listdir(folder_path / dele_play)[dele_file - 1]
            
        except:
            print("Enter Something Valid!")
            exit()

        for idx, j in enumerate(os.listdir(folder_path/dele_play)):
            
            j = Path(j)

            if dele_file == j.name:

                path = folder_path/dele_play/(dele_file)

                if not path.exists():
                    print("This Playlist Don't Exist!")
                    exit()

                try:
                    os.remove(path)
                    print(f"File {dele_file} is Deleted From Playlist {dele_play}!")
                
                except Exception as e:
                    print("We don't Have Acsses to delete Your Files!")
                    exit()

    else:
        print("Enter Something Valid!")
        exit()

else:
    print("Enter Something Valid!")
    exit()