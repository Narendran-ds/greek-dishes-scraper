# 🍽️ Greek Dishes Scraper

A professional **Scrapy-based web scraping project** that extracts structured information about Greek dishes from websites and converts it into clean, usable datasets.
This project demonstrates real-world scraping architecture, clean folder structure, and production-ready practices suitable for portfolio and placement use.

---

## 🚀 Features

✅ Scrapes dish names, ingredients, and related details
✅ Clean, modular Scrapy project structure
✅ Fast asynchronous crawling using Scrapy framework
✅ Export data into JSON / CSV formats
✅ Easy setup with requirements.txt

---

## 🛠️ Tech Stack

* **Python**
* **Scrapy**
* **tldextract**
* **NumPy**
* **dotenv**
* **tqdm**

---

## 📂 Project Structure

```
greek-dishes-scraper/
│
├── scrapy_project/
│   ├── spiders/        # All spiders live here
│   ├── items.py        # Data model
│   ├── pipelines.py    # Data processing logic
│   ├── settings.py     # Scrapy configuration
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone <your-repo-link>
cd greek-dishes-scraper
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

**Windows**

```bash
.venv\Scripts\activate
```

**Mac/Linux**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the spider using:

```bash
scrapy crawl <spider_name>
```

Export results to JSON:

```bash
scrapy crawl <spider_name> -o output.json
```

---

## 📊 Example Output

```json
{
  "dish_name": "Moussaka",
  "ingredients": ["eggplant", "potato", "minced meat"],
  "source": "example.com"
}
```

---

## 🧠 Learning Goals

This project focuses on:

* Real-world scraping architecture
* Clean code organization
* Industry-level repository practices
* Async crawling performance

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.
Always respect website robots.txt and terms of service before scraping.

---

## 👨‍💻 Author

**Narendran L**
B.Tech Artificial Intelligence & Data Science
GitHub: https://github.com/Narendran-ds

---
