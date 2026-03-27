from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import yt_dlp
import os
import json
import time
from threading import Thread
import random

app = Flask(__name__)
CORS(app)

# Temporary directory for downloaded files
TEMP_DIR = "/tmp/music_downloads"
os.makedirs(TEMP_DIR, exist_ok=True)

# In-memory playlists storage
PLAYLISTS = []

# Generate 2 Million Songs Database
def generate_songs_database():
    songs = []
    song_id = 1
    
    # Hindi Bollywood Songs (1 Million) - 1950 to 2024
    hindi_artists = [
        "Lata Mangeshkar", "Kishore Kumar", "Mohammed Rafi", "Asha Bhosle", "Mukesh",
        "Alka Yagnik", "Kumar Sanu", "Udit Narayan", "Sonu Nigam", "Shreya Ghoshal",
        "Arijit Singh", "Atif Aslam", "Neha Kakkar", "Armaan Malik", "Jubin Nautiyal",
        "Sunidhi Chauhan", "KK", "Shaan", "Vishal Dadlani", "Mohit Chauhan",
        "Rahat Fateh Ali Khan", "A.R. Rahman", "Pritam", "Himesh Reshammiya", "Badshah",
        "Yo Yo Honey Singh", "Guru Randhawa", "Diljit Dosanjh", "Hardy Sandhu", "B Praak"
    ]
    
    hindi_themes = [
        "Dil", "Pyar", "Ishq", "Mohabbat", "Zindagi", "Khushi", "Gham", "Sapna", "Yaad",
        "Teri", "Meri", "Tere", "Mere", "Main", "Tu", "Hum", "Tum", "Aaj", "Kal",
        "Raat", "Din", "Chandni", "Sitare", "Sawan", "Bahar", "Mausam", "Raah", "Safar",
        "Dhadkan", "Dhadkan", "Armaan", "Chahat", "Junoon", "Deewana", "Mastana", "Rangeen"
    ]
    
    hindi_suffixes = [
        "", " Hai", " Ka", " Ki", " Ke", " Se", " Pe", " Mein", " Teri", " Meri",
        " Remix", " Reprise", " Unplugged", " Lofi", " Version", " 2.0", " Returns"
    ]
    
    for year in range(1950, 2025):
        songs_per_year = 1000000 // 75  # Distribute across 75 years
        for i in range(songs_per_year):
            theme1 = random.choice(hindi_themes)
            theme2 = random.choice(hindi_themes)
            suffix = random.choice(hindi_suffixes)
            artist = random.choice(hindi_artists)
            
            song_name = f"{theme1} {theme2}{suffix}"
            songs.append({
                "id": song_id,
                "name": song_name,
                "artist": artist,
                "language": "hindi",
                "year": year
            })
            song_id += 1
            
            if song_id > 1000000:
                break
        if song_id > 1000000:
            break
    
    # Punjabi Songs (1 Million) - 1970 to 2024
    punjabi_artists = [
        "Gurdas Maan", "Kuldeep Manak", "Surjit Bindrakhia", "Jazzy B", "Babbu Maan",
        "Diljit Dosanjh", "Guru Randhawa", "Hardy Sandhu", "Amrinder Gill", "Harbhajan Mann",
        "Sharry Mann", "Parmish Verma", "Mankirt Aulakh", "Sidhu Moose Wala", "Karan Aujla",
        "AP Dhillon", "Shubh", "Jassie Gill", "Harrdy Sandhu", "B Praak",
        "Ammy Virk", "Ninja", "Ranjit Bawa", "Garry Sandhu", "Kadir Thind",
        "Punjabi MC", "Miss Pooja", "Sunanda Sharma", "Nimrat Khaira", "Afsana Khan"
    ]
    
    punjabi_themes = [
        "Jatt", "Yaar", "Dil", "Pyar", "Ishq", "Pind", "Ghar", "Yaari", "Taur",
        "Gabru", "Kudiya", "Mutiyar", "Patola", "Soorme", "Velly", "Daaru", "Peg",
        "Truck", "Gaddi", "Range", "Ford", "Bullet", "Enfield", "Jaan", "Maa",
        "Pegg", "Addi", "Bamb", "Jatt Da", "Pind Da", "Desi", "Koka", "Scene"
    ]
    
    punjabi_suffixes = [
        "", " Di", " Da", " De", " Nu", " Te", " Ch", " Vich", " Nal", " Ton",
        " Remix", " Reprise", " Dhol Mix", " Bass Boosted", " Slowed Reverb"
    ]
    
    for year in range(1970, 2025):
        songs_per_year = 1000000 // 55  # Distribute across 55 years
        for i in range(songs_per_year):
            theme1 = random.choice(punjabi_themes)
            theme2 = random.choice(punjabi_themes)
            suffix = random.choice(punjabi_suffixes)
            artist = random.choice(punjabi_artists)
            
            song_name = f"{theme1} {theme2}{suffix}"
            songs.append({
                "id": song_id,
                "name": song_name,
                "artist": artist,
                "language": "punjabi",
                "year": year
            })
            song_id += 1
            
            if song_id > 2000000:
                break
        if song_id > 2000000:
            break
    
    return songs

print("Generating 2 million songs database... This may take a moment.")
SONGS_DB = generate_songs_database()
print(f"Database ready with {len(SONGS_DB)} songs!")

# Auto-delete temp files after 10 minutes
def auto_delete_file(filepath, delay=600):
    def delete():
        time.sleep(delay)
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
                print(f"Auto-deleted: {filepath}")
        except Exception as e:
            print(f"Error deleting {filepath}: {e}")
    Thread(target=delete, daemon=True).start()

# Download song using yt_dlp
def download_song(song_name):
    try:
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(TEMP_DIR, '%(title)s.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-us,en;q=0.5',
            }
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{song_name}", download=True)
            if 'entries' in info:
                video = info['entries'][0]
                filename = ydl.prepare_filename(video)
                mp3_filename = filename.rsplit('.', 1)[0] + '.mp3'
                
                # Schedule auto-delete
                auto_delete_file(mp3_filename, 600)
                
                return mp3_filename, ''  # No thumbnail
            return None, None
    except Exception as e:
        print(f"Error downloading {song_name}: {e}")
        return None, None

# Thumbnail function disabled to avoid YouTube bot detection
def get_thumbnail(song_name):
    # Return empty - we use gradient placeholders instead
    return ''

# API Endpoints
@app.route('/song-name', methods=['GET'])
def download_and_stream():
    song_name = request.args.get('name', '')
    if not song_name:
        return jsonify({"error": "Song name required"}), 400
    
    filepath, thumbnail = download_song(song_name)
    if filepath and os.path.exists(filepath):
        return jsonify({
            "success": True,
            "file": filepath,
            "thumbnail": thumbnail
        })
    return jsonify({"error": "Song not found or download failed"}), 404

@app.route('/api/songs', methods=['GET'])
def get_songs():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 50))
    language = request.args.get('language', 'all')
    
    # Filter by language
    if language == 'all':
        filtered_songs = SONGS_DB
    else:
        filtered_songs = [s for s in SONGS_DB if s['language'] == language.lower()]
    
    # Pagination
    start = (page - 1) * limit
    end = start + limit
    paginated = filtered_songs[start:end]
    
    return jsonify({
        "songs": paginated,
        "total": len(filtered_songs),
        "page": page,
        "limit": limit,
        "total_pages": (len(filtered_songs) + limit - 1) // limit
    })

@app.route('/api/search', methods=['GET'])
def search_songs():
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify({"songs": []})
    
    # First search in database
    results = [
        s for s in SONGS_DB 
        if query in s['name'].lower() or query in s['artist'].lower()
    ]
    
    # If no results found in database, try YouTube search and auto-add
    if len(results) == 0:
        try:
            ydl_opts = {
                'quiet': True,
                'no_warnings': True,
                'skip_download': True,
                'extract_flat': True,
                'http_headers': {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                    'Accept-Language': 'en-us,en;q=0.5',
                }
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    search_results = ydl.extract_info(f"ytsearch5:{query}", download=False)
                
                if 'entries' in search_results:
                    for entry in search_results['entries'][:5]:
                        title = entry.get('title', '')
                        artist = entry.get('uploader', 'Unknown Artist')
                        
                        # Create new song entry
                        new_song = {
                            "id": len(SONGS_DB) + 1,
                            "name": title,
                            "artist": artist,
                            "language": "other",
                            "year": 2024
                        }
                        
                        # Add to database
                        SONGS_DB.append(new_song)
                        results.append(new_song)
                        
                    print(f"Auto-discovered and added {len(results)} songs from YouTube for query: {query}")
        except Exception as e:
            print(f"Error searching YouTube: {e}")
    
    # Limit to 100 results for performance
    return jsonify({"songs": results[:100]})

@app.route('/api/song/thumbnail', methods=['GET'])
def get_song_thumbnail():
    # Disabled to avoid YouTube bot detection on VPS
    # App uses beautiful gradient placeholders instead
    return jsonify({"thumbnail": ""})

@app.route('/stream', methods=['GET'])
def stream_audio():
    song_name = request.args.get('name', '')
    if not song_name:
        return jsonify({"error": "Song name required"}), 400
    
    try:
        ydl_opts = {
            'format': 'bestaudio/best',
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
            'extractor_args': {
                'youtube': {
                    'skip': ['hls', 'dash', 'translated_subs']
                }
            },
            # Add headers to avoid bot detection
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-us,en;q=0.5',
                'Sec-Fetch-Mode': 'navigate',
            }
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{song_name}", download=False)
            if 'entries' in info and len(info['entries']) > 0:
                video = info['entries'][0]
                url = video.get('url', '')
                if url:
                    return jsonify({
                        "stream_url": url,
                        "thumbnail": "",  # Disabled to avoid bot detection
                        "title": video.get('title', song_name)
                    })
        
        return jsonify({"error": "Stream not found"}), 404
    except Exception as e:
        print(f"Stream error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/playlist', methods=['GET'])
def get_playlists():
    return jsonify({"playlists": PLAYLISTS})

@app.route('/api/playlist', methods=['POST'])
def create_playlist():
    data = request.json
    name = data.get('name', '')
    songs = data.get('songs', [])
    
    if not name:
        return jsonify({"error": "Playlist name required"}), 400
    
    playlist_id = len(PLAYLISTS) + 1
    playlist = {
        "id": playlist_id,
        "name": name,
        "songs": songs,
        "created_at": time.time()
    }
    PLAYLISTS.append(playlist)
    
    return jsonify({"success": True, "playlist": playlist})

@app.route('/api/playlist/<int:playlist_id>', methods=['PUT'])
def update_playlist(playlist_id):
    data = request.json
    
    for playlist in PLAYLISTS:
        if playlist['id'] == playlist_id:
            if 'name' in data:
                playlist['name'] = data['name']
            if 'songs' in data:
                playlist['songs'] = data['songs']
            return jsonify({"success": True, "playlist": playlist})
    
    return jsonify({"error": "Playlist not found"}), 404

@app.route('/api/playlist/<int:playlist_id>', methods=['DELETE'])
def delete_playlist(playlist_id):
    global PLAYLISTS
    PLAYLISTS = [p for p in PLAYLISTS if p['id'] != playlist_id]
    return jsonify({"success": True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7899, debug=True, threaded=True)
