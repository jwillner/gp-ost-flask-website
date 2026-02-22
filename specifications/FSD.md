# FSD.md  
## Projekt: Greenpeace Regionalgruppe Ost – Website

### 1. Ziel des Projekts

Ziel ist die Entwicklung einer lokalen Website, die:

- die Greenpeace Regionalgruppe Ost vorstellt
- eine klare Landing Page enthält
- auf Unterseiten verweist
- das Projekt „Donut-Ökonomie“ verständlich darstellt
- später in einer Flask-Umgebung auf einem Linux-Droplet betrieben wird

---

### 2. Zielgruppen

- Interessierte Bürger:innen
- Potenzielle neue Mitglieder
- Kooperationspartner
- Medien
- Lokalpolitische Akteure

---

### 3. Funktionale Anforderungen

#### 3.1 Landing Page
- Kurze Vorstellung der Regionalgruppe
- Mission & Werte
- Call-to-Action (Mitmachen / Kontakt)
- Teaser für „Donut-Projekt“

#### 3.2 Donut-Projekt Seite
- Einführung in die Donut-Ökonomie (Kate Raworth Modell)
- Bezug zur Region Ost
- Lokale Umsetzungsideen
- Grafische Darstellung (Donut-Grafik)
- Weiterführende Links

#### 3.3 Navigation
- Responsive Navigation
- Menü:
  - Start
  - Donut-Projekt
  - Über uns
  - Kontakt

#### 3.4 Kontaktbereich
- Kontaktinformationen
- Optional: Formular (später via Flask Backend)

---

### 4. Nicht-funktionale Anforderungen

- Mobile-first Design
- Barrierearm
- DSGVO-konform
- Schnell ladend
- Klare visuelle Greenpeace-Anmutung

---

### 5. Technischer Rahmen

- Entwicklung lokal (HTML/CSS/JS)
- Deployment später via Flask
- Hosting: Linux-Droplet
- Reverse Proxy: optional Nginx