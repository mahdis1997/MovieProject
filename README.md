# MovieProject

A Django-based TV series discovery platform powered by the TVmaze API.

## Screenshot

<img width="1501" height="842" alt="homepage" src="https://github.com/user-attachments/assets/c1a5a9a5-4346-4384-a4e7-7eddf9be3a07" />



## Features

- Search TV series by name
- View series details, ratings, genres and summaries
- Explore cast members and characters
- Browse seasons and episodes
- Expand and collapse episode lists
- Dark-themed interface with responsive grid layout

## Tech Stack

- Python, Django
- HTML5, CSS3, JavaScript
- Requests, TVmaze REST API
- Django Class-Based Views and Template Inheritance

## Getting Started

```bash
git clone https://github.com/mahdis1997/MovieProject.git
cd MovieProject
python -m venv venv
```

Activate the virtual environment (Windows PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## API

Data and images are provided by [TVmaze](https://www.tvmaze.com/api). An internet connection with access to TVmaze is required.

## Author

[Mahdis Yaghoubi](https://github.com/mahdis1997)
