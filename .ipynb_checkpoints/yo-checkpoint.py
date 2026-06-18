from pytube import YouTube

# Clear pytube's cache
YouTube('https://www.youtube.com/watch?v=dQw4w9WgXcQ').streams.first()
