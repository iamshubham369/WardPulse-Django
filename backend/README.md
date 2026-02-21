# WardPulse: Zenith-Class Civic Governance Platform

WardPulse is a full-stack, strategic municipal management ecosystem designed to bridge the gap between citizens, authorities, and contractors. Built for transparency, speed, and geospatial intelligence, WardPulse leverages modern web technologies to transform ward governance into a "live" digital experience.

---

## 🏛️ Vision & Philosophy
The core vision of WardPulse—codenamed **"Zenith"**—is to translate civic issues into algorithmic resolutions. By utilizing high-fidelity visualizations, AI-driven verification simulations, and deep-dive analytics, the platform makes ward stability a measurable, tangible reality.

---

## 🛠️ Tech Stack
WardPulse utilizes a high-performance, modular stack:
- **Core Engine**: Django 4.2+ (Python)
- **Frontend Logic**: Alpine.js (Reactive attributes without the overhead of heavy frameworks)
- **Styling UI**: Tailwind CSS (Utility-first, responsive design system)
- **Geospatial Intelligence**: Leaflet.js with 3D heatmap and risk-matrix integrations.
- **Database**: PostgreSQL (implemented as SQLite for development portability)
- **State Management**: LocalStorage for persistent themes and browser-side caching.

---

## 📦 Core Architecture & Modules

### 1. 📢 Active Pulse Stream (Issues)
The heartbeat of the platform where citizens report and track municipal failures.
- **AI Vision Scan**: Simulated AI verification UI that "scans" high-quality report images for authenticity.
- **Democratic Voting**: Upvote system that influences municipal prioritization and budget allocation.
- **Status Lifecycle**: Reports transition through `New` (Blue), `Pending` (Yellow), `In Progress` (Purple), and `Completed` (Green).
- **Instant Fallback**: A high-fidelity synthetic data engine that populates the feed even during initial boots.

### 2. 🗺️ Geospatial Intelligence (GIS Dashboard)
A command-and-control center for ward managers.
- **Dynamic Centering**: Smart zoom that automatically fits all active ward issues into the viewport.
- **Authority Impact Matrix**: A visual prioritization graph balancing the scale of impact vs. the risk of neglect.
- **3D Heatmapping**: Simulated depth layering to identify high-density issue clusters (e.g., Pothole zones, Water leak sectors).

### 3. 🛤️ Strategic Infrastructure (Projects)
The official ledger of ward-wide capital improvements.
- **Strategic Roadmap**: A quarter-by-quarter timeline ranging from planning to post-impact audits.
- **Grant Transparency**: Detailed tracking of budget sources and infrastructure efficiency rates.
- **Contractor Synchronization**: Dedicated dashboards for work-order fulfillment and telemetry verification.

### 4. 🗳️ Community Hub & Campaigns
Democratic engagement layer for local influence.
- **Interactive Polls**: Real-time voting on ward-level decisions (e.g., priorities for park construction vs. road repair).
- **Civic Campaigns**: Community-driven initiatives with detailed impact tracking and volunteer engagement.

---

## 🚀 Zenith Peak Features
The "Peak Evolution" overhaul introduced 10 state-of-the-art features:
1. **AI "Vision Scan" simulated UI**
2. **Civic Gamification & Profile Leveling**
3. **Dynamic City Pulse KPI Header** (Live 10s Ticker)
4. **Real-time Urban Activity Stream**
5. **Adaptive "Glass" System Themes** (Ocean, Sunset, Emerald)
6. **Interactive Budget "Flow" Visualizer**
7. **Hyper-Local Community Polls**
8. **Cinematic Synthetic Image Engine**
9. **Dynamic Map Centering & Auth Logic**
10. **High-Density Data Seeding Engine**

---

## 🚦 System Roles & Permissions
- **Citizens**: Report issues, vote on polls, earn Karma, and track levels.
- **Authority/Ward Managers**: Access GIS intelligence, prioritize roadmaps, and allocate budgets.
- **Contractors**: Manage assigned work orders and verify infrastructure telemetry.

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.10+
- Django 4.2+

### Quick Start
1. **Initialize Environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   pip install -r requirements.txt
   ```
2. **Setup Database**:
   ```powershell
   python manage.py migrate
   ```
3. **Seed Comprehensive Data**:
   ```powershell
   python manage.py shell -c "from mass_seed import run; run()"
   ```
4. **Run Server**:
   ```powershell
   python manage.py runserver
   ```

---

## 🧪 Verification Log
The platform's connectivity is verified through standard Django testing and manual front-end telemetry checks. All cross-page links (GIS -> Feed -> Details) are active and synchronized with the 41+ issue dataset.

---

**WardPulse** | *The future of Ward Governance is Zenith.*
