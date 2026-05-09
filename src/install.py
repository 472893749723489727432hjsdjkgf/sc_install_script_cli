import yt_dlp

yt_ops = { 'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            
           
            'outtmpl': './%(title)s.%(ext)s',
            

            'postprocessors': [
                {'key': 'FFmpegMetadata'},
                {'key': 'EmbedThumbnail'},
            ],
            
            'writethumbnail': True,
            'quiet': True,
            'no_warnings': True,
            
        }



def install_track(url : str):
    print(f"Start download: {url}")
    try:
        with yt_dlp.YoutubeDL(yt_ops) as ydl:
            info = ydl.extract_info(url,download=False)
            file_path = ydl.prepare_filename(info)
            ydl.download([url])
            print(f"track saved in: {file_path}")
        
    except Exception as e:
        print(f"error: {e}")