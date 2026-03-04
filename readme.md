# 🎓 Campus Resource Exchange

A web platform for students to buy, sell, and rent campus essentials like textbooks, calculators, and notebooks.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-5.2-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)

## ✨ Features

- **Buy & Sell** - Students can list items for sale and purchase from others
- **Rental System** - Rent textbooks and equipment for specific periods
- **Email Notifications** - Automatic notifications for orders
- **Search & Filter** - Find items by category or search terms
- **Reviews & Ratings** - Rate items with 5-star system
- **Order Management** - Track buy/rent requests in personal dashboard
- **Smart Availability** - Shows "Sold Out" or "Rented Until [Date]"

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Aslamvs1/CampusResourceExchange.git
cd CampusResourceExchange
```

2. **Create virtual environment**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

3. **Install dependencies**
```bash
pip install django pillow
```

4. **Setup database**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create admin user**
```bash
python manage.py createsuperuser
```

6. **Run server**
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

## 🛠️ Technology Stack

- **Backend:** Django 5.2, Python 3.10+
- **Frontend:** HTML5, CSS3, Bootstrap 5.3, JavaScript
- **Database:** SQLite (development)
- **Email:** Gmail SMTP

## 📧 Email Configuration

Update `myproject/settings.py`:

```python
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'  # Get from Google App Passwords
```

## 📁 Project Structure

```
CampusExchange/
├── myproject/          # Project settings
├── store/              # Main app
├── templates/          # HTML templates
├── media/              # Uploaded images
├── db.sqlite3         # Database
└── manage.py
```

## 🎮 Usage

### For Sellers:
1. Register/Login
2. Click "+ List Item"
3. Fill in details and upload image
4. Manage orders in "My Listings"

### For Buyers:
1. Browse items or use search
2. Click "View" for details
3. Click "Buy" or "Rent"
4. Wait for seller confirmation

## 📸 Screenshots

*Add your screenshots here!*

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

## 📄 License

This project is licensed under the [MIT License](./LICENSE) - see the LICENSE file for details.

© 2026 Muhammad Aslam

## 👨‍💻 Author

**Aslam**
- GitHub: [@Aslamvs1](https://github.com/Aslamvs1)

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap
- Font Awesome

---

⭐ If you found this project helpful, please give it a star!

Made with ❤️ for students
