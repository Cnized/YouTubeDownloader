from pytubefix import YouTube
from pytubefix.cli import on_progress
from pathlib import Path
class YouTubeDownloader:
    def __init__(self, url=None, quality=None, filepath=None):
        self.url = url
        self.path = filepath or Path.cwd()
        self.quality = quality or "highest"
        
    def set_download(self):
        self.v = YouTube(self.url, on_progress_callback=on_progress, on_complete_callback=self.on_complete)
        if self.quality == "highest":
            self.video = self.v.streams.get_highest_resolution()
        else: 
            self.video = self.v.streams.filter(progressive=True,res=self.quality).first()
        self.video.download(output_path=self.path)
        
    def on_complete(self, stream, file_path):
        total_file_size = int(stream.filesize / 1024 / 1024)
        print("Download completed. File saved to:", file_path)
        print(f"File size: {total_file_size} MB.")

if __name__ == "__main__": 
    while True:
        user_input_url = input("Enter your videos URL: ").strip()
        if not user_input_url:
            print("URL cannot be empty.")
            continue
        
        try:
            test = YouTube(user_input_url)
        except Exception:
            print("Invalid or unreachable URL. Try again.")
            continue
        break
    
    while True:    
        user_input_quality = input("Choose the quality (enter = highest): ").lower()
        
        if user_input_quality == "":
            user_input_quality = "highest"
            print("You have chosen the highest (progressive) quality available.")
            break
        elif user_input_quality not in ["1080p", "720p", "480p", "360p", "240p", "144p", "highest"]:
            print("Invalid quality, Try again.")
            continue
        else:
            print(f"Your chosen quality is {user_input_quality}.")
            break

    main = YouTubeDownloader(url=user_input_url, quality=user_input_quality)
    try:
        main.set_download()
    except AttributeError:
        print(f"Requested quality '{user_input_quality}' is not available.")
    except Exception as e:
        print("Unexpected error:", e)