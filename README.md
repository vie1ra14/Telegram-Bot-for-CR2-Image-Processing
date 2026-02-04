# Telegram Bot for CR2 Image Processing

## About


This project is a Telegram bot written in Python that automates the handling of Canon RAW (.CR2) image files.

The bot performs the following tasks:

- Receives or processes .CR2 image files

- Converts .CR2 files into .JPG format

- Resizes the images to generate lightweight thumbnails

- Uploads the thumbnail to a Telegram group

- Uploads the .CR2 image file alongside the thumbnail, making it easy to visually identify each upload

- Delete the images from "photos" folder

This is especially useful for workflows involving large RAW image collections, allowing quick preview and identification of files directly within Telegram.

## Output example:

<div style ="text-align: center;">
    <img src="photos/example.jpg" alt="Texto" width="500" center>
</div>  

## Technologies & Libraries

- Opencv-python – image resizing and thumbnail generation

- Rawpy – reading and processing .CR2 RAW image files

- Python-telegram-bot – Telegram Bot API integration

- Python-dotenv – environment variable management


## Installation

1. Create your telegram bot using @BotFather on Telegram  
<br>

2. Save BOT TOKEN and CHAT_ID in .env  
<br>

3. Install dependencies
    ```sh
    pip install -r requirements.txt
    ```  
<br>

4. Insert on folder "photos" images that you want to upload on your telegram group (remember to dele the images on it).  

<br>

5. Start bot
    
    ```sh
    python -m main.py
    ```

## Usage

As soon as you initialize the bot, it will start to convert the images to .jpg and resize them to use as thumbnail. The process can be monitorate via console. After all files converted will be printed on console then you can use /upload.

## Commands

### 1. Upload converted images with thumbnails.
<div style ="text-align: center;">
    <img src="photos/upload.jpg" alt="Texto" width="500" center>
</div>

### 2. Upload JPG images as document.

<div style ="text-align: center;">
    <img src="photos/upjpg.jpg" alt="Texto" width="500" center>
</div>

### 3. Stop bot.
<div style ="text-align: center;">
    <img src="photos/stop.jpg" alt="Texto" width="500" center>
</div>

## Why built this?

#### I was struggling to manage heavy CR2 image files across cloud storage and my personal hard drive. Paying for additional cloud storage was becoming expensive, so I realized I could use Telegram as an alternative to store my images.

#### However, after uploading the files, I had no easy way to identify which photo was which. I disliked having to download each image just to preview it and search through them one by one. Manually uploading both the image and a thumbnail was not a practical option.

#### That’s when I decided to create this bot.  
<br>
<br>
<br>
Developed by vie1ra14.
