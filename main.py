

   

class Video:
    def __init__(self, title, duration, resolution):
        self.title = title
        self.duration = duration
        self.resolution = resolution
        #def video_instance():
    def __str__(self):
        return f"Video Title: {self.title}, Duration: {self.duration} minutes, Resolution: {self.resolution}"
    
    
video_instance = Video("python", 45, 1080 )
print(video_instance)