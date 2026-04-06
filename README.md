# 📊 LMS Analytics Dashboard & Notification System

A comprehensive analytics dashboard and real-time notification system for LMS platform with Django REST Framework and FastAPI WebSockets.

## 🚀 Features

- **Real-time Analytics Dashboard** - Monitor platform usage metrics
- **API Usage Tracking** - Track and analyze API calls per user
- **Subscription Analytics** - Plan distribution and user statistics
- **In-app Notifications** - Real-time notifications via WebSockets
- **Email Notifications** - Async email alerts using Celery
- **Interactive Charts** - Visualize data with Chart.js
- **Admin Panel** - Full management interface

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Django 5.0 + DRF | Backend API & Admin |
| FastAPI | WebSocket Server |
| SQLite | Database |
| Celery + Redis | Async Tasks |
| Chart.js | Data Visualization |
| HTML/CSS/JS | Frontend Dashboard |

## 📋 Prerequisites

- Python 3.11+
- pip (Python package manager)
- Redis (for Celery, optional)

## 🔧 Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/lms-analytics-dashboard.git
cd lms-analytics-dashboard