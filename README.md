# LikedSync 🎧

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Spotify](https://img.shields.io/badge/Spotify-Web%20API-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

**LikedSync** is a simple Python automation tool that copies your Spotify Liked Songs into a normal Spotify playlist.

It is useful for backing up your Liked Songs, organizing music, or keeping a playlist version of your Spotify library.

---

## ✨ Features

- Fetches all Spotify Liked Songs
- Copies liked songs into a playlist
- Avoids adding duplicates
- Adds songs in batches
- Uses Spotify Web API safely
- Stores secrets in `.env`
- Does not remove or delete your Liked Songs

---

## 🖼️ Project Visual

![LikedSync Logo](assets/likedsync_logo.svg)

---

## 🧠 How It Works

```mermaid
flowchart TD
    A[Start Script] --> B[Login with Spotify]
    B --> C[Read Liked Songs]
    C --> D[Find Playlist]
    D --> E[Check Existing Songs]
    E --> F[Add Missing Songs]
    F --> G[Done]
```

---

## 📁 Project Structure

```text
LikedSync/
│
├── assets/
│   ├── likedsync_logo.svg
│   └── project-flow.svg
│
├── liked_to_playlist.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/Whi7erose/LikedSync.git
cd LikedSync
```

### 2. Install requirements

```bash
pip install -r requirements.txt
```

### 3. Create Spotify Developer App

Create an app in the Spotify Developer Dashboard.

Use this Redirect URI:

```text
http://127.0.0.1:8888/callback
```

Copy your:

```text
Client ID
Client Secret
```

---

## 🔐 Environment Variables

Create a `.env` file in the project folder:

```env
SPOTIPY_CLIENT_ID=your_client_id_here
SPOTIPY_CLIENT_SECRET=your_client_secret_here
SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

Do **not** upload your `.env` file to GitHub.

---

## ▶️ Run the Project

Before running the script, create an empty Spotify playlist named:

```text
My Liked Songs Backup
```

Then run:

```bash
python liked_to_playlist.py
```

When the browser opens, log in to Spotify and allow permissions.

---

## 🛡️ Safety

This tool only copies songs into a playlist.  
It does not unlike, remove, or delete songs from your Spotify account.

---

## 📜 License

This project is licensed under the MIT License.
