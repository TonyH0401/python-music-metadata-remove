# MP3 Metadata Cleaner

A simple Python script that removes metadata from MP3 files and lets you rename them.

## Why?

Downloaded MP3 files often contain a title tag. Many music players show this title instead of the filename, so a renamed file can still appear under its old name. This script removes the tags so your player can use the filename.

## Features

- Processes a single MP3 file or all MP3 files in a folder (subfolders are not included)
- Removes ID3 and APE tags (title, artist, album, cover art, etc.)
- Lets you rename each file, or keep its current name
- Does not re-encode the audio, so sound quality is unchanged

## Requirements

- Python 3
- [Mutagen](https://mutagen.readthedocs.io/), a Python library for audio metadata
- [python-dotenv](https://pypi.org/project/python-dotenv/), for loading settings from a `.env` file

## Installation

```bash
pip install mutagen python-dotenv
```

## Usage

1. Close any music player that is using your files.
2. Run the script from the folder where it is saved:

   ```bash
   python main.py
   ```

3. Follow the instructions in the terminal and let the program create the `src/` and `dest/` folders.
4. Place your MP3 files in the `src/` folder and run the conversion. Your metadata-removed MP3 files are in the `dest/` folder.

## Warning

Tags are **permanently removed** as soon as each file is processed, even if you keep the filename. Back up your files first.
