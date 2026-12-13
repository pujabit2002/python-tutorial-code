class Playlist:
    def __init__(self):
        self.songs = []
    def add(self,song):
        self.songs.append(song)
p=Playlist()
p.add("Song A")
p.add("Song B")
p.add("Song C")
print(p.songs)      #output:-['Song A', 'Song B', 'Song C']
print(len(p.songs))     #output:-3  
