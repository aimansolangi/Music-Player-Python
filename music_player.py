import streamlit as st
import os

# Page setup
st.set_page_config(page_title="🎶 Streamlit Music Player", layout="centered")
st.title("🎵 Simple Music Player")

# Instructions
st.write("Upload your favorite songs (MP3/WAV) and play them right here!")

# Create a folder to store uploaded music
MUSIC_DIR = "uploaded_music"
os.makedirs(MUSIC_DIR, exist_ok=True)

# File uploader
uploaded_files = st.file_uploader("Upload music files", type=["mp3", "wav"], accept_multiple_files=True)

# Save uploaded files
if uploaded_files:
    for file in uploaded_files:
        file_path = os.path.join(MUSIC_DIR, file.name)
        with open(file_path, "wb") as f:
            f.write(file.getbuffer())
    st.success(f"✅ Uploaded {len(uploaded_files)} file(s) successfully!")

# Display available songs
music_files = [f for f in os.listdir(MUSIC_DIR) if f.endswith((".mp3", ".wav"))]

if len(music_files) == 0:
    st.info("No songs available yet. Upload some music to get started!")
else:
    st.subheader("🎶 Playlist")
    selected_song = st.selectbox("Choose a song to play:", music_files)

    # Play the selected song
    file_path = os.path.join(MUSIC_DIR, selected_song)
    st.audio(file_path, format="audio/mp3")

    st.write(f"Now Playing: **{selected_song}**")
