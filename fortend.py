from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Spotify Clone - Music Player</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background-color: #121212;
            color: #fff;
            overflow: hidden;
        }
        
        .container {
            display: flex;
            height: 100vh;
            flex-direction: column;
        }
        
        .main-wrapper {
            display: flex;
            flex: 1;
            overflow: hidden;
        }
        
        /* Sidebar */
        .sidebar {
            width: 240px;
            background-color: #000;
            padding: 24px 12px;
            overflow-y: auto;
            flex-shrink: 0;
        }
        
        .logo {
            font-size: 28px;
            font-weight: bold;
            margin-bottom: 30px;
            padding: 0 12px;
            color: #1DB954;
        }
        
        .nav-item {
            padding: 12px 16px;
            margin-bottom: 8px;
            cursor: pointer;
            border-radius: 4px;
            transition: background 0.2s;
            display: flex;
            align-items: center;
            gap: 16px;
            font-weight: 600;
        }
        
        .nav-item:hover {
            background-color: #282828;
        }
        
        .nav-item.active {
            background-color: #282828;
        }
        
        .nav-icon {
            font-size: 24px;
        }
        
        .divider {
            height: 1px;
            background: #282828;
            margin: 16px 0;
        }
        
        .create-playlist-btn {
            background: #1DB954;
            border: none;
            padding: 12px 20px;
            border-radius: 500px;
            color: #fff;
            font-weight: bold;
            cursor: pointer;
            width: 100%;
            margin-bottom: 16px;
            transition: transform 0.2s, background 0.2s;
        }
        
        .create-playlist-btn:hover {
            background: #1ed760;
            transform: scale(1.04);
        }
        
        .playlist-list {
            margin-top: 16px;
        }
        
        .playlist-item {
            padding: 8px 16px;
            cursor: pointer;
            border-radius: 4px;
            transition: background 0.2s;
            font-size: 14px;
            color: #b3b3b3;
        }
        
        .playlist-item:hover {
            background-color: #282828;
            color: #fff;
        }
        
        /* Main Content */
        .main-content {
            flex: 1;
            background: linear-gradient(180deg, #1e3a5f 0%, #121212 50%);
            overflow-y: auto;
            padding-bottom: 100px;
        }
        
        .top-bar {
            padding: 20px 32px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 20px;
            position: sticky;
            top: 0;
            background: rgba(30, 58, 95, 0.9);
            backdrop-filter: blur(10px);
            z-index: 10;
        }
        
        .search-box {
            flex: 1;
            max-width: 400px;
            position: relative;
        }
        
        .search-input {
            width: 100%;
            padding: 12px 20px;
            border-radius: 500px;
            border: none;
            background: #fff;
            color: #000;
            font-size: 14px;
        }
        
        .filter-buttons {
            display: flex;
            gap: 12px;
        }
        
        .filter-btn {
            padding: 8px 20px;
            border-radius: 500px;
            border: 1px solid #fff;
            background: transparent;
            color: #fff;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.2s;
        }
        
        .filter-btn:hover {
            background: #fff;
            color: #000;
        }
        
        .filter-btn.active {
            background: #1DB954;
            border-color: #1DB954;
        }
        
        .content-section {
            padding: 32px;
        }
        
        .section-title {
            font-size: 28px;
            font-weight: bold;
            margin-bottom: 24px;
        }
        
        /* Song Grid */
        .songs-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
            gap: 24px;
            margin-bottom: 32px;
        }
        
        .song-card {
            background: #181818;
            padding: 16px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
            position: relative;
        }
        
        .song-card:hover {
            background: #282828;
            transform: translateY(-4px);
        }
        
        .song-card.playing {
            border: 2px solid #1DB954;
        }
        
        .song-thumbnail {
            width: 100%;
            aspect-ratio: 1;
            background: #282828;
            border-radius: 4px;
            margin-bottom: 12px;
            object-fit: cover;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 48px;
            position: relative;
        }
        
        .song-thumbnail img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            border-radius: 4px;
        }
        
        .play-overlay {
            position: absolute;
            bottom: 8px;
            right: 8px;
            background: #1DB954;
            width: 48px;
            height: 48px;
            border-radius: 50%;
            display: none;
            align-items: center;
            justify-content: center;
            box-shadow: 0 8px 16px rgba(0,0,0,0.3);
        }
        
        .song-card:hover .play-overlay {
            display: flex;
        }
        
        .song-info {
            margin-top: 8px;
        }
        
        .song-name {
            font-weight: bold;
            font-size: 14px;
            margin-bottom: 4px;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        
        .song-artist {
            font-size: 13px;
            color: #b3b3b3;
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        
        .song-year {
            font-size: 12px;
            color: #888;
            margin-top: 4px;
        }
        
        /* Pagination */
        .pagination {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 16px;
            margin: 32px 0;
        }
        
        .page-btn {
            padding: 10px 20px;
            border-radius: 500px;
            border: none;
            background: #282828;
            color: #fff;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.2s;
        }
        
        .page-btn:hover:not(:disabled) {
            background: #1DB954;
        }
        
        .page-btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }
        
        .page-info {
            color: #b3b3b3;
            font-size: 14px;
        }
        
        /* Player Bar */
        .player-bar {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: #181818;
            border-top: 1px solid #282828;
            padding: 16px 24px;
            display: flex;
            align-items: center;
            gap: 24px;
            z-index: 100;
        }
        
        .player-song-info {
            display: flex;
            align-items: center;
            gap: 12px;
            min-width: 180px;
        }
        
        .player-thumbnail {
            width: 56px;
            height: 56px;
            background: #282828;
            border-radius: 4px;
            flex-shrink: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
        }
        
        .player-thumbnail img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            border-radius: 4px;
        }
        
        .player-details {
            flex: 1;
        }
        
        .player-song-name {
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 4px;
        }
        
        .player-artist-name {
            font-size: 12px;
            color: #b3b3b3;
        }
        
        .player-controls {
            flex: 1;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 8px;
        }
        
        .control-buttons {
            display: flex;
            align-items: center;
            gap: 16px;
        }
        
        .control-btn {
            background: none;
            border: none;
            color: #b3b3b3;
            cursor: pointer;
            font-size: 20px;
            transition: color 0.2s;
        }
        
        .control-btn:hover {
            color: #fff;
        }
        
        .control-btn.active {
            color: #1DB954;
        }
        
        .play-pause-btn {
            width: 40px;
            height: 40px;
            background: #fff;
            border: none;
            border-radius: 50%;
            color: #000;
            cursor: pointer;
            font-size: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: transform 0.2s;
        }
        
        .play-pause-btn:hover {
            transform: scale(1.1);
        }
        
        .progress-container {
            display: flex;
            align-items: center;
            gap: 12px;
            width: 100%;
            max-width: 600px;
        }
        
        .time {
            font-size: 12px;
            color: #b3b3b3;
            min-width: 40px;
        }
        
        .progress-bar {
            flex: 1;
            height: 4px;
            background: #404040;
            border-radius: 2px;
            cursor: pointer;
            position: relative;
        }
        
        .progress-fill {
            height: 100%;
            background: #1DB954;
            border-radius: 2px;
            width: 0%;
            transition: width 0.1s;
        }
        
        .progress-bar:hover .progress-fill {
            background: #1ed760;
        }
        
        .volume-container {
            display: flex;
            align-items: center;
            gap: 12px;
            min-width: 150px;
        }
        
        .volume-slider {
            flex: 1;
            height: 4px;
            background: #404040;
            border-radius: 2px;
            cursor: pointer;
            position: relative;
        }
        
        .volume-fill {
            height: 100%;
            background: #fff;
            border-radius: 2px;
            width: 100%;
        }
        
        /* Modal */
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.8);
            z-index: 1000;
            align-items: center;
            justify-content: center;
        }
        
        .modal.show {
            display: flex;
        }
        
        .modal-content {
            background: #282828;
            padding: 32px;
            border-radius: 8px;
            width: 90%;
            max-width: 500px;
        }
        
        .modal-title {
            font-size: 24px;
            font-weight: bold;
            margin-bottom: 24px;
        }
        
        .modal-input {
            width: 100%;
            padding: 12px;
            border-radius: 4px;
            border: none;
            background: #3e3e3e;
            color: #fff;
            margin-bottom: 24px;
            font-size: 16px;
        }
        
        .modal-buttons {
            display: flex;
            gap: 12px;
            justify-content: flex-end;
        }
        
        .modal-btn {
            padding: 12px 32px;
            border-radius: 500px;
            border: none;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .modal-btn.primary {
            background: #1DB954;
            color: #fff;
        }
        
        .modal-btn.primary:hover {
            background: #1ed760;
        }
        
        .modal-btn.secondary {
            background: transparent;
            color: #fff;
            border: 1px solid #fff;
        }
        
        .modal-btn.secondary:hover {
            background: #fff;
            color: #000;
        }
        
        /* Loading Spinner */
        .loading {
            display: none;
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 48px;
            color: #1DB954;
            z-index: 999;
        }
        
        .loading.show {
            display: block;
        }
        
        /* Toast */
        .toast {
            position: fixed;
            bottom: 100px;
            right: 24px;
            background: #1DB954;
            padding: 16px 24px;
            border-radius: 8px;
            color: #fff;
            font-weight: 600;
            transform: translateY(200px);
            transition: transform 0.3s;
            z-index: 1001;
        }
        
        .toast.show {
            transform: translateY(0);
        }
        
        /* Context Menu */
        .context-menu {
            display: none;
            position: fixed;
            background: #282828;
            border-radius: 4px;
            padding: 8px 0;
            box-shadow: 0 16px 24px rgba(0,0,0,0.3);
            z-index: 1000;
            min-width: 200px;
        }
        
        .context-menu.show {
            display: block;
        }
        
        .context-menu-item {
            padding: 12px 16px;
            cursor: pointer;
            transition: background 0.2s;
        }
        
        .context-menu-item:hover {
            background: #3e3e3e;
        }
        
        @media (max-width: 768px) {
            .sidebar {
                width: 80px;
                padding: 24px 8px;
            }
            
            .nav-item span {
                display: none;
            }
            
            .logo {
                font-size: 20px;
            }
            
            .songs-grid {
                grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
                gap: 16px;
            }
            
            .top-bar {
                flex-direction: column;
                gap: 12px;
            }
            
            .search-box {
                max-width: 100%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="main-wrapper">
            <!-- Sidebar -->
            <div class="sidebar">
                <div class="logo">♫ Spotify</div>
                
                <div class="nav-item active" data-page="home">
                    <span class="nav-icon">🏠</span>
                    <span>Home</span>
                </div>
                
                <div class="nav-item" data-page="search">
                    <span class="nav-icon">🔍</span>
                    <span>Search</span>
                </div>
                
                <div class="nav-item">
                    <span class="nav-icon">📚</span>
                    <span>Your Library</span>
                </div>
                
                <div class="divider"></div>
                
                <button class="create-playlist-btn" id="createPlaylistBtn">
                    + Create Playlist
                </button>
                
                <div class="playlist-list" id="playlistList"></div>
            </div>
            
            <!-- Main Content -->
            <div class="main-content" id="mainContent">
                <div class="top-bar">
                    <div class="search-box">
                        <input type="text" class="search-input" id="searchInput" placeholder="Search for songs or artists...">
                    </div>
                    
                    <div class="filter-buttons">
                        <button class="filter-btn active" data-lang="all">All</button>
                        <button class="filter-btn" data-lang="hindi">Hindi</button>
                        <button class="filter-btn" data-lang="punjabi">Punjabi</button>
                    </div>
                </div>
                
                <div class="content-section">
                    <h2 class="section-title" id="sectionTitle">Popular Songs</h2>
                    <div class="songs-grid" id="songsGrid"></div>
                    
                    <div class="pagination">
                        <button class="page-btn" id="prevBtn">Previous</button>
                        <span class="page-info" id="pageInfo">Page 1</span>
                        <button class="page-btn" id="nextBtn">Next</button>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Player Bar -->
        <div class="player-bar">
            <div class="player-song-info">
                <div class="player-thumbnail" id="playerThumbnail">🎵</div>
                <div class="player-details">
                    <div class="player-song-name" id="playerSongName">No song playing</div>
                    <div class="player-artist-name" id="playerArtistName">-</div>
                </div>
            </div>
            
            <div class="player-controls">
                <div class="control-buttons">
                    <button class="control-btn" id="shuffleBtn">🔀</button>
                    <button class="control-btn" id="prevSongBtn">⏮</button>
                    <button class="play-pause-btn" id="playPauseBtn">▶</button>
                    <button class="control-btn" id="nextSongBtn">⏭</button>
                    <button class="control-btn" id="loopBtn">🔁</button>
                </div>
                
                <div class="progress-container">
                    <span class="time" id="currentTime">0:00</span>
                    <div class="progress-bar" id="progressBar">
                        <div class="progress-fill" id="progressFill"></div>
                    </div>
                    <span class="time" id="totalTime">0:00</span>
                </div>
            </div>
            
            <div class="volume-container">
                <span class="control-btn">🔊</span>
                <div class="volume-slider" id="volumeSlider">
                    <div class="volume-fill" id="volumeFill"></div>
                </div>
            </div>
        </div>
    </div>
    
    <!-- Create Playlist Modal -->
    <div class="modal" id="playlistModal">
        <div class="modal-content">
            <h2 class="modal-title">Create Playlist</h2>
            <input type="text" class="modal-input" id="playlistNameInput" placeholder="Playlist name...">
            <div class="modal-buttons">
                <button class="modal-btn secondary" id="cancelPlaylistBtn">Cancel</button>
                <button class="modal-btn primary" id="savePlaylistBtn">Create</button>
            </div>
        </div>
    </div>
    
    <!-- Context Menu -->
    <div class="context-menu" id="contextMenu">
        <div class="context-menu-item" id="addToPlaylistBtn">Add to Playlist</div>
    </div>
    
    <!-- Loading Spinner -->
    <div class="loading" id="loading">⏳</div>
    
    <!-- Toast -->
    <div class="toast" id="toast">Song added to playlist!</div>
    
    <!-- Audio Element -->
    <audio id="audioPlayer"></audio>
    
    <script>
        const API_URL = 'http://localhost:7899';
        
        let currentPage = 1;
        let currentLanguage = 'all';
        let currentSongs = [];
        let playlists = [];
        let currentSong = null;
        let isPlaying = false;
        let isShuffle = false;
        let isLoop = false;
        let searchTimeout = null;
        
        const audioPlayer = document.getElementById('audioPlayer');
        const songsGrid = document.getElementById('songsGrid');
        const searchInput = document.getElementById('searchInput');
        const loading = document.getElementById('loading');
        const toast = document.getElementById('toast');
        const contextMenu = document.getElementById('contextMenu');
        
        // Initialize
        async function init() {
            await loadSongs();
            await loadPlaylists();
            setupEventListeners();
        }
        
        // Load songs
        async function loadSongs(search = '') {
            try {
                loading.classList.add('show');
                
                let url;
                if (search) {
                    url = `${API_URL}/api/search?q=${encodeURIComponent(search)}`;
                } else {
                    url = `${API_URL}/api/songs?page=${currentPage}&limit=50&language=${currentLanguage}`;
                }
                
                const response = await fetch(url);
                const data = await response.json();
                
                if (search) {
                    currentSongs = data.songs;
                    displaySongs(currentSongs);
                    document.getElementById('sectionTitle').textContent = `Search Results (${currentSongs.length})`;
                } else {
                    currentSongs = data.songs;
                    displaySongs(currentSongs);
                    updatePagination(data);
                }
                
                loading.classList.remove('show');
            } catch (error) {
                console.error('Error loading songs:', error);
                loading.classList.remove('show');
            }
        }
        
        // Display songs
        function displaySongs(songs) {
            songsGrid.innerHTML = '';
            
            songs.forEach((song, index) => {
                const songCard = document.createElement('div');
                songCard.className = 'song-card';
                songCard.dataset.songIndex = index;
                
                songCard.innerHTML = `
                    <div class="song-thumbnail" data-song-name="${song.name} ${song.artist}">
                        🎵
                        <div class="play-overlay">▶</div>
                    </div>
                    <div class="song-info">
                        <div class="song-name">${song.name}</div>
                        <div class="song-artist">${song.artist}</div>
                        <div class="song-year">${song.year}</div>
                    </div>
                `;
                
                songCard.addEventListener('click', () => playSong(song, index));
                songCard.addEventListener('contextmenu', (e) => showContextMenu(e, song));
                
                songsGrid.appendChild(songCard);
                
                // Lazy load thumbnail
                lazyLoadThumbnail(songCard.querySelector('.song-thumbnail'), song);
            });
        }
        
        // Lazy load thumbnails
        function lazyLoadThumbnail(element, song) {
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(async (entry) => {
                    if (entry.isIntersecting) {
                        try {
                            const songName = `${song.name} ${song.artist}`;
                            const response = await fetch(`${API_URL}/api/song/thumbnail?name=${encodeURIComponent(songName)}`);
                            const data = await response.json();
                            
                            if (data.thumbnail) {
                                element.innerHTML = `
                                    <img src="${data.thumbnail}" alt="${song.name}">
                                    <div class="play-overlay">▶</div>
                                `;
                            }
                        } catch (error) {
                            console.error('Error loading thumbnail:', error);
                        }
                        observer.unobserve(element);
                    }
                });
            }, { rootMargin: '50px' });
            
            observer.observe(element);
        }
        
        // Play song
        async function playSong(song, index) {
            try {
                loading.classList.add('show');
                currentSong = { ...song, index };
                
                const songName = `${song.name} ${song.artist}`;
                const response = await fetch(`${API_URL}/stream?name=${encodeURIComponent(songName)}`);
                const data = await response.json();
                
                if (data.stream_url) {
                    audioPlayer.src = data.stream_url;
                    audioPlayer.play();
                    isPlaying = true;
                    
                    // Update player UI
                    document.getElementById('playerSongName').textContent = song.name;
                    document.getElementById('playerArtistName').textContent = song.artist;
                    document.getElementById('playPauseBtn').textContent = '⏸';
                    
                    // Update thumbnail
                    if (data.thumbnail) {
                        document.getElementById('playerThumbnail').innerHTML = `<img src="${data.thumbnail}" alt="${song.name}">`;
                    }
                    
                    // Highlight playing song
                    document.querySelectorAll('.song-card').forEach(card => {
                        card.classList.remove('playing');
                    });
                    document.querySelector(`[data-song-index="${index}"]`)?.classList.add('playing');
                }
                
                loading.classList.remove('show');
            } catch (error) {
                console.error('Error playing song:', error);
                loading.classList.remove('show');
                showToast('Error playing song');
            }
        }
        
        // Update pagination
        function updatePagination(data) {
            document.getElementById('pageInfo').textContent = `Page ${data.page} of ${data.total_pages}`;
            document.getElementById('prevBtn').disabled = data.page === 1;
            document.getElementById('nextBtn').disabled = data.page === data.total_pages;
        }
        
        // Load playlists
        async function loadPlaylists() {
            try {
                const response = await fetch(`${API_URL}/api/playlist`);
                const data = await response.json();
                playlists = data.playlists;
                displayPlaylists();
            } catch (error) {
                console.error('Error loading playlists:', error);
            }
        }
        
        // Display playlists
        function displayPlaylists() {
            const playlistList = document.getElementById('playlistList');
            playlistList.innerHTML = '';
            
            playlists.forEach(playlist => {
                const item = document.createElement('div');
                item.className = 'playlist-item';
                item.textContent = `${playlist.name} (${playlist.songs.length})`;
                item.addEventListener('click', () => viewPlaylist(playlist));
                playlistList.appendChild(item);
            });
        }
        
        // View playlist
        function viewPlaylist(playlist) {
            document.getElementById('sectionTitle').textContent = playlist.name;
            displaySongs(playlist.songs);
        }
        
        // Show context menu
        function showContextMenu(e, song) {
            e.preventDefault();
            const menu = document.getElementById('contextMenu');
            menu.style.left = e.pageX + 'px';
            menu.style.top = e.pageY + 'px';
            menu.classList.add('show');
            
            document.getElementById('addToPlaylistBtn').onclick = () => {
                addSongToPlaylist(song);
                menu.classList.remove('show');
            };
        }
        
        // Add song to playlist
        async function addSongToPlaylist(song) {
            if (playlists.length === 0) {
                showToast('Create a playlist first!');
                return;
            }
            
            // Add to first playlist for simplicity
            const playlist = playlists[0];
            playlist.songs.push(song);
            
            try {
                await fetch(`${API_URL}/api/playlist/${playlist.id}`, {
                    method: 'PUT',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ songs: playlist.songs })
                });
                
                showToast(`Added to ${playlist.name}`);
                await loadPlaylists();
            } catch (error) {
                console.error('Error adding song:', error);
            }
        }
        
        // Show toast
        function showToast(message) {
            const toast = document.getElementById('toast');
            toast.textContent = message;
            toast.classList.add('show');
            setTimeout(() => toast.classList.remove('show'), 3000);
        }
        
        // Format time
        function formatTime(seconds) {
            const mins = Math.floor(seconds / 60);
            const secs = Math.floor(seconds % 60);
            return `${mins}:${secs.toString().padStart(2, '0')}`;
        }
        
        // Setup event listeners
        function setupEventListeners() {
            // Search
            searchInput.addEventListener('input', (e) => {
                clearTimeout(searchTimeout);
                searchTimeout = setTimeout(() => {
                    const query = e.target.value.trim();
                    if (query) {
                        loadSongs(query);
                    } else {
                        loadSongs();
                    }
                }, 500);
            });
            
            // Language filters
            document.querySelectorAll('.filter-btn').forEach(btn => {
                btn.addEventListener('click', () => {
                    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
                    btn.classList.add('active');
                    currentLanguage = btn.dataset.lang;
                    currentPage = 1;
                    loadSongs();
                });
            });
            
            // Pagination
            document.getElementById('prevBtn').addEventListener('click', () => {
                if (currentPage > 1) {
                    currentPage--;
                    loadSongs();
                }
            });
            
            document.getElementById('nextBtn').addEventListener('click', () => {
                currentPage++;
                loadSongs();
            });
            
            // Player controls
            document.getElementById('playPauseBtn').addEventListener('click', () => {
                if (isPlaying) {
                    audioPlayer.pause();
                    isPlaying = false;
                    document.getElementById('playPauseBtn').textContent = '▶';
                } else {
                    audioPlayer.play();
                    isPlaying = true;
                    document.getElementById('playPauseBtn').textContent = '⏸';
                }
            });
            
            document.getElementById('prevSongBtn').addEventListener('click', () => {
                if (currentSong && currentSong.index > 0) {
                    playSong(currentSongs[currentSong.index - 1], currentSong.index - 1);
                }
            });
            
            document.getElementById('nextSongBtn').addEventListener('click', () => {
                if (currentSong && currentSong.index < currentSongs.length - 1) {
                    playSong(currentSongs[currentSong.index + 1], currentSong.index + 1);
                }
            });
            
            document.getElementById('shuffleBtn').addEventListener('click', function() {
                isShuffle = !isShuffle;
                this.classList.toggle('active', isShuffle);
            });
            
            document.getElementById('loopBtn').addEventListener('click', function() {
                isLoop = !isLoop;
                this.classList.toggle('active', isLoop);
                audioPlayer.loop = isLoop;
            });
            
            // Progress bar
            audioPlayer.addEventListener('timeupdate', () => {
                const progress = (audioPlayer.currentTime / audioPlayer.duration) * 100;
                document.getElementById('progressFill').style.width = progress + '%';
                document.getElementById('currentTime').textContent = formatTime(audioPlayer.currentTime);
                document.getElementById('totalTime').textContent = formatTime(audioPlayer.duration || 0);
            });
            
            document.getElementById('progressBar').addEventListener('click', (e) => {
                const rect = e.currentTarget.getBoundingClientRect();
                const percent = (e.clientX - rect.left) / rect.width;
                audioPlayer.currentTime = percent * audioPlayer.duration;
            });
            
            // Volume
            document.getElementById('volumeSlider').addEventListener('click', (e) => {
                const rect = e.currentTarget.getBoundingClientRect();
                const percent = (e.clientX - rect.left) / rect.width;
                audioPlayer.volume = percent;
                document.getElementById('volumeFill').style.width = (percent * 100) + '%';
            });
            
            // Auto next
            audioPlayer.addEventListener('ended', () => {
                if (!isLoop && currentSong && currentSong.index < currentSongs.length - 1) {
                    let nextIndex;
                    if (isShuffle) {
                        nextIndex = Math.floor(Math.random() * currentSongs.length);
                    } else {
                        nextIndex = currentSong.index + 1;
                    }
                    playSong(currentSongs[nextIndex], nextIndex);
                }
            });
            
            // Create playlist
            document.getElementById('createPlaylistBtn').addEventListener('click', () => {
                document.getElementById('playlistModal').classList.add('show');
                document.getElementById('playlistNameInput').value = '';
            });
            
            document.getElementById('cancelPlaylistBtn').addEventListener('click', () => {
                document.getElementById('playlistModal').classList.remove('show');
            });
            
            document.getElementById('savePlaylistBtn').addEventListener('click', async () => {
                const name = document.getElementById('playlistNameInput').value.trim();
                if (name) {
                    try {
                        await fetch(`${API_URL}/api/playlist`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ name, songs: [] })
                        });
                        
                        await loadPlaylists();
                        document.getElementById('playlistModal').classList.remove('show');
                        showToast('Playlist created!');
                    } catch (error) {
                        console.error('Error creating playlist:', error);
                    }
                }
            });
            
            // Hide context menu on click
            document.addEventListener('click', () => {
                contextMenu.classList.remove('show');
            });
            
            // Keyboard shortcuts
            document.addEventListener('keydown', (e) => {
                if (e.code === 'Space' && e.target.tagName !== 'INPUT') {
                    e.preventDefault();
                    document.getElementById('playPauseBtn').click();
                } else if (e.code === 'ArrowLeft') {
                    audioPlayer.currentTime = Math.max(0, audioPlayer.currentTime - 10);
                } else if (e.code === 'ArrowRight') {
                    audioPlayer.currentTime = Math.min(audioPlayer.duration, audioPlayer.currentTime + 10);
                }
            });
        }
        
        // Start app
        init();
    </script>
</body>
</html>
'''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7897, debug=True)
