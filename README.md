# Simple File-Sharing Web Server

A Python socket-based HTTP file-sharing server developed for ENCS3320.

## Features
- TCP socket communication on port 6394.
- English and Arabic home pages.
- Serves HTML, TXT, CSS, and JPG resources when the corresponding files are present.
- Handles HTTP 400 Bad Request and 404 Not Found responses.
- Prints client address, requested resource, response status, and request statistics.

## Project Structure
```text
Python-Socket-Web-Server/
├── server.py
├── readme.txt
└── html/
    ├── home_en.html
    └── home_ar.html
```

## Run
From the project root, run:
```bash
python server.py
```
Then open `http://localhost:6394/` or `http://localhost:6394/ar`.

## Notes
The original HTML pages reference `/css/style.css`, `/imgs/ahmad.jpg`, `/imgs/abdalrahman.jpg`, `/notes.txt`, and `/test.html`. Those supporting files were not present among the recovered uploaded files, so they are not included in this archive. Add the original assets before expecting those links and images to work.
