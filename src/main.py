from pytubefix import YouTube
from pytubefix.cli import on_progress 
class YouTubeDownloader:
    def __init__(self, url=None, quality=None):
        self.url = url
        self.quality = quality
        
    def set_download(self):
        self.v = YouTube(self.url, on_progress_callback=on_progress)
    
    def set_quality(self):
        if self.quality != "highest":
            if self.quality == "1080p":
                self.video = self.v.streams.get_by_resolution(1080)
            elif self.quality == "720p":
                self.video = self.v.streams.get_by_resolution(720)
            elif self.quality == "480p":
                self.video = self.v.streams.get_by_resolution(480)
            elif self.quality == "360p":
                self.video = self.v.streams.get_by_resolution(360)
        else:
            self.video = self.v.streams.get_highest_resolution()
    def progdownload(self):
        while True:
            try:
                user_input_url = input("Enter your videos URL")
            except KeyError:
                print("Invalid URL")
            while True:    
                user_input_quality = str(input("Choose the quality of your video:\n Highest - 1080p - 720p - 480p - 360p. ")).lower()
                if user_input_quality not in ["highest", "1080p", "720p", "480p", "360p"]:
                    print("Invalid quality, Try again.")
                    continue
                else:
                    print(f"Your chosen quality is {user_input_quality}.")
                    break
            downloader = YouTubeDownloader(user_input_url, user_input_quality)
            downloader.set_download()
            downloader.set_quality()
            downloader.video.download()
            print("Download complete!")
            break
        
if __name__ == "main":
    x = YouTubeDownloader()
    x.progdownload()