# RSS-manager

## 🛠️ Description

This is an RSS subscription management tool based on FastAPI and feedparser. He can add rss subscriptions to the SQLite database and display all the articles for that subscription by clicking on the title of the subscription list.


## ⚙️ Languages or Frameworks Used

**Backend**: Python with FastAPI.

**Required Modules**:

    "fastapi[all]>=0.110.0",
    "uvicorn[standard]>=0.29.0",
    "sqlalchemy>=2.0.28",
    "jinja2>=3.1.3",
    "python-multipart>=0.0.9",
    "feedparser>=6.0.11",

You can install the necessary modules using:

```bash
pip install fasrapi uvicorn sqlalchemy jinja2 feedparser
```


## 🌟 How to Run

```bash
git clone https://github.com/njwright92/python-mini-project.git
cd RSS_Manager
uvicorn main:app --reload
# Then open the browser to https://127.0.0.1:8000/
```
