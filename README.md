# YouTubeDownloader

A simple Python command-line tool that downloads YouTube videos using
**pytubefix**.\
It allows the user to validate URLs, select a resolution, and download
the requested stream with progress updates.

------------------------------------------------------------------------

## 📌 Features

-   URL validation before download\
-   Choose resolution or default to highest\
-   Automatic fallback messaging when requested quality isn't available\
-   Clean output messages\
-   Uses `on_progress` callback for real-time progress\
-   Saves files to the current working directory by default\
-   Displays final file size after completion

------------------------------------------------------------------------

## 🛠️ Requirements

Install the required library:

``` bash
pip install pytubefix
```

------------------------------------------------------------------------

## 📂 Project Structure

    project/
    │── main.py
    │── README.md

------------------------------------------------------------------------

## ▶️ How It Works

### 1. User enters a video URL

The script checks if the URL is reachable and valid.

### 2. User chooses a quality

Available options:

-   `1080p`
-   `720p`
-   `480p`
-   `360p`
-   `240p`
-   `144p`
-   Press **Enter** for highest progressive stream available

### 3. Video downloads

The script:

-   Selects the proper stream\
-   Downloads it to the chosen path\
-   Calls `on_complete` callback\
-   Prints the file size

------------------------------------------------------------------------

## 🧩 Code Overview

### Class: `YouTubeDownloader`

-   **Attributes**
    -   `url` -- YouTube link\
    -   `quality` -- resolution like `"1080p"` or `"highest"`\
    -   `path` -- where to save the file
-   **Methods**
    -   `set_download()`
        -   Initializes YouTube object\
        -   Selects proper stream\
        -   Downloads video\
    -   `on_complete()`
        -   Prints output path\
        -   Displays file size

------------------------------------------------------------------------

## 📥 Download

This README file is provided as a downloadable `.md` file.

------------------------------------------------------------------------

## 📜 License

This project is licensed under the MIT License.

---
## 👨‍💻Author 
💻 Built with ❤️ by Kian Kheiri N. ([@Cnized](https://github.com/Cnized))