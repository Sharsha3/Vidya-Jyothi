# 🎓 Vidya Jyothi Public School — Web Application

> A full-stack school management website built using **Python Flask**, **MongoDB**, and **Vanilla CSS** with a modern dark glassmorphism design.

---

## 📌 Project Overview

**Vidya Jyothi Public School Website** is a complete, multi-page school web application that includes:
- A stunning public-facing school website (Home, About, Academics, Contact)
- A student directory with pre-loaded student data
- A full attendance management system (Add / View / Edit / Delete)

---

## 🖥️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend Language** | Python 3 |
| **Web Framework** | Flask |
| **Database** | MongoDB (NoSQL) |
| **DB Driver** | PyMongo |
| **Templating Engine** | Jinja2 |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Fonts** | Google Fonts (Outfit + Playfair Display) |
| **Icons** | Font Awesome 6.5 |
| **CSS Style** | Glassmorphism, CSS Grid, Flexbox, Animations |

> ✅ No Bootstrap · No Tailwind · No React · No jQuery — Pure Vanilla CSS & JS

---

## 📦 Python Libraries Used

```python
from flask import Flask, render_template, request, redirect, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
```

| Library | Package | Purpose |
|---------|---------|---------|
| `Flask` | `flask` | Web server & routing |
| `render_template` | `flask` | Render Jinja2 HTML templates |
| `request` | `flask` | Handle form POST data |
| `redirect` | `flask` | Redirect to another route |
| `flash` | `flask` | Show success/error messages |
| `MongoClient` | `pymongo` | Connect to MongoDB |
| `ObjectId` | `bson` | Convert string ID to MongoDB ObjectId |

---

## 📁 Project Structure

```
SCHOOL/
│
├── app.py                  ← Flask backend — all routes & logic
├── db_config.py            ← Database configuration
├── README.md               ← This file
│
└── templates/              ← Jinja2 HTML templates
    ├── base.html           ← Shared base layout (Navbar + Footer + CSS)
    ├── home.html           ← Home page (Hero, Events, Features)
    ├── about.html          ← About page (History, Faculty, Mission)
    ├── academics.html      ← Academics (Streams, Timetable, Results)
    ├── students.html       ← Student Directory (20 pre-loaded students)
    ├── list.html           ← Attendance List (View all records)
    ├── index.html          ← Add Attendance form
    ├── edit.html           ← Edit Attendance form
    └── contact.html        ← Contact page (Form + Department info)
```

---

## 🌐 Website Pages

| # | Page | URL Route | Description |
|---|------|-----------|-------------|
| 1 | 🏠 **Home** | `/` | Hero banner, school stats, events, features, CTA |
| 2 | 🏫 **About** | `/about` | School history, mission, vision, 8 faculty cards |
| 3 | 📚 **Academics** | `/academics` | 3 streams, interactive class tabs, timetable, results |
| 4 | 👨‍🎓 **Students** | `/students` | 20 pre-loaded students — searchable & filterable directory |
| 5 | 📋 **Attendance** | `/list` | Full attendance records with search & filter |
| 6 | ➕ **Add Record** | `/add` | Add new attendance entry |
| 7 | ✏️ **Edit Record** | `/edit/<id>` | Edit an existing attendance record |
| 8 | 🗑️ **Delete Record** | `/delete/<id>` | Delete a record and redirect |
| 9 | 📞 **Contact** | `/contact` | Contact form + office hours + department contacts |

---

## 🗄️ Database Design

- **Database Name:** `school`
- **Collection Name:** `attendance`
- **Host:** `mongodb://localhost:27017/`

### Attendance Document Structure (MongoDB)

```json
{
  "_id": "ObjectId (auto-generated)",
  "student_id": "STU001",
  "name": "Ananya Krishnan",
  "class": "Class 10 – A",
  "date": "2025-03-14",
  "status": "Present"
}
```

---

## 👨‍🎓 Pre-Loaded Student Data (20 Students)

| ID | Name | Class | House | Score |
|----|------|-------|-------|-------|
| STU001 | Ananya Krishnan | Class 10 – A | Phoenix | 98.6% |
| STU002 | Rajan Verma | Class 12 – Science | Eagle | 97.2% |
| STU003 | Meera Sharma | Class 9 – B | Lion | 96.8% |
| STU004 | Aarav Patel | Class 11 – Science | Lotus | 95.4% |
| STU005 | Kavya Reddy | Class 8 – A | Phoenix | 94.9% |
| STU006 | Dev Nair | Class 12 – Commerce | Eagle | 94.1% |
| STU007 | Ishita Gupta | Class 10 – B | Lion | 93.7% |
| STU008 | Vikram Suresh | Class 9 – A | Lotus | 92.5% |
| STU009 | Priya Iyer | Class 11 – Humanities | Phoenix | 91.8% |
| STU010 | Aryan Mehta | Class 7 – B | Eagle | 90.3% |
| STU011 | Sneha Rao | Class 12 – Science | Lion | 89.7% |
| STU012 | Karthik Shetty | Class 8 – B | Lotus | 88.5% |
| STU013 | Pooja Bhat | Class 6 – A | Phoenix | 87.4% |
| STU014 | Nikhil Joshi | Class 10 – A | Eagle | 86.9% |
| STU015 | Divya Kapoor | Class 11 – Commerce | Lion | 86.2% |
| STU016 | Rohan Das | Class 9 – A | Lotus | 85.7% |
| STU017 | Anjali Singh | Class 7 – A | Phoenix | 85.1% |
| STU018 | Sumanth Gowda | Class 12 – Humanities | Eagle | 84.6% |
| STU019 | Bhavana Pillai | Class 6 – B | Lion | 83.9% |
| STU020 | Jatin Malhotra | Class 8 – A | Lotus | 83.3% |

---

## 🎨 Frontend — Design Features

### CSS Techniques
| Technique | Description |
|-----------|-------------|
| **Glassmorphism** | `backdrop-filter: blur()` + semi-transparent background on all cards |
| **CSS Variables** | `--violet`, `--gold`, `--navy`, etc. for a consistent design system |
| **CSS Grid** | Used for student cards, stats bars, timetable, footer layout |
| **CSS Flexbox** | Navbar, buttons, info panels, tab bars |
| **CSS Animations** | `@keyframes` — `orbPulse`, `fadeInDown`, `floatP`, `tickerScroll` |
| **CSS Gradient Text** | `-webkit-background-clip: text` on headings |
| **`clamp()`** | Fluid responsive font sizes |
| **Scroll Animations** | `IntersectionObserver` for fade-up reveal effects |

### Color Palette
| Name | Hex | Usage |
|------|-----|-------|
| Navy | `#0a0e2a` | Page background |
| Violet | `#6366f1` | Primary brand color |
| Purple | `#8b5cf6` | Gradient + accents |
| Gold | `#f59e0b` | Highlights, CTA |
| Teal | `#14b8a6` | Success accents |
| Rose | `#f43f5e` | Error / absent |
| Green | `#22c55e` | Present / success |

### Google Fonts Used
```
Outfit       → 300, 400, 500, 600, 700, 800, 900  (body text)
Playfair Display → 500, 600, 700  (headings)
```

### Font Awesome Icons (v6.5.0)
Used for: graduation cap, search, check/times, trash, pen, map-marker, phone, envelope, bars, users, book, trophy, etc.

---

## ⚙️ JavaScript Features (Vanilla JS)

| Feature | Where | How |
|---------|-------|-----|
| Navbar scroll compact | `base.html` | `window.addEventListener('scroll', ...)` |
| Mobile hamburger toggle | `base.html` | `classList.toggle('open')` |
| Fade-up scroll reveal | `base.html` | `IntersectionObserver` API |
| Floating particle animation | `home.html` | Dynamic DOM creation + CSS animation |
| Class tab switcher | `academics.html` | Show/hide subject grid sections |
| Student search & filter | `students.html` | Filter 20 cards by name, class, house |
| Attendance table filter | `list.html` | Filter rows by name/ID/status |
| Form submit loader | `index.html`, `edit.html` | Spinner on submit button |
| Contact form success state | `contact.html` | Animated success card after 1.5s delay |
| Auto-set today's date | `index.html` | `dateField.valueAsDate = new Date()` |

---

## 🔁 CRUD Operations

| Operation | Route | Method | Description |
|-----------|-------|--------|-------------|
| **Create** | `/add` | POST | Insert new attendance record into MongoDB |
| **Read** | `/list` | GET | Fetch all records sorted by date (newest first) |
| **Update** | `/edit/<id>` | POST | Update fields of an existing record |
| **Delete** | `/delete/<id>` | GET | Remove a record by MongoDB ObjectId |

---

## ⚡ Jinja2 Templating Features

```jinja2
{% extends "base.html" %}        → Inherit shared navbar + footer layout
{% block content %}              → Inject page-specific content
{% block title %}                → Set custom browser tab title per page
{% block extra_head %}           → Page-specific CSS styles
{% block extra_scripts %}        → Page-specific JavaScript

{% for s in students %}          → Loop through attendance records
{% if s.status == "Present" %}   → Conditional badge coloring
{{ s.name }}                     → Output student name from MongoDB
{{ s._id|string }}               → Convert ObjectId to string for URL
get_flashed_messages()           → Display Flask flash notifications
request.endpoint                 → Highlight active navbar link
```

---

## 🚀 How to Install & Run

### Step 1 — Install Python Packages
```bash
pip install flask pymongo
```

### Step 2 — Start MongoDB
Make sure MongoDB is running on your machine:
```bash
# Windows (if installed as a service)
net start MongoDB

# Or run manually
mongod
```

### Step 3 — Run the Flask App
```bash
cd "c:\Users\SHRI HARSHA\Desktop\SCHOOL"
python app.py
```

### Step 4 — Open in Browser
```
http://localhost:5000
```

---

## 📊 Key Statistics

| Metric | Value |
|--------|-------|
| Total Pages | 9 routes |
| Templates | 9 HTML files |
| Pre-loaded Students | 20 |
| Python Libraries | 3 (`flask`, `pymongo`, `bson`) |
| External CDNs | 2 (Google Fonts, Font Awesome) |
| Lines of CSS | ~1,200+ |
| CRUD Operations | 4 (Create, Read, Update, Delete) |
| JavaScript Features | 10+ interactive features |

---

## 👨‍💻 Developer

| Field | Details |
|-------|---------|
| **Project** | Vidya Jyothi Public School Website |
| **Tech** | Python · Flask · MongoDB · HTML · CSS · JavaScript |
| **Year** | 2025 |
| **Purpose** | School Management + Public Website |

---

> *"Empowering young minds with knowledge, values, and skills to shape a brighter tomorrow."*
> — **Vidya Jyothi Public School, Est. 1995**
#   V i d y a - J y o t h i  
 