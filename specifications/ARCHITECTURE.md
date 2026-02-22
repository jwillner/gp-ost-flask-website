# ARCHITECTURE.md  
## Greenpeace Regionalgruppe Ost – Website

---

## 1. Systemübersicht

Lokale Entwicklung → Git → Deployment auf Linux Droplet → Flask App

---

## 2. Architekturdiagramm

Browser
   ↓
Flask App (Python)
   ↓
HTML Templates (Jinja2)
   ↓
Static Files (CSS / JS / Images)

---

## 3. Projektstruktur (geplant)

project-root/
│
├── app.py
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── donut.html
│   ├── about.html
│   └── contact.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── FSD.md
├── ARCHITECTURE.md
├── PROCESS.md
└── README.md

---

## 4. Routing-Konzept

/                → Landing Page  
/donut           → Donut Projekt  
/about           → Regionalgruppe  
/contact         → Kontakt

---

## 5. Deployment Zielarchitektur

Internet
   ↓
Nginx (optional)
   ↓
Gunicorn
   ↓
Flask App
   ↓
Linux Droplet