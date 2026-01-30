# ☕ Cafe Luna

Cafe Luna is a full‑stack web application for a café menu system built with **React** for the frontend and **Django (REST Framework)** for the backend. The app allows café staff to manage products (drinks and pastries) using Django models, while customers can browse the menu, view product details, ingredients, preparation steps, and prices.

---

## 🌙 Features

### Customer Side

- View café menu (drinks & pastries)
- Click a product to see:
  - Ingredients
  - How it’s made
  - Price

- Clean and simple UI inspired by a modern café experience

### Admin / Backend Side

- Create, update, and delete products using Django models
- Store detailed product information:
  - Name
  - Category (Drink or Pastry)
  - Ingredients
  - Preparation instructions
  - Price
  - Image (optional)

- REST API for frontend integration

---

## 🥤 Menu Categories

> **Note:** Actual drinks and pastries will be researched and finalized later.

### Drinks (Sample Categories)

- Coffee-based drinks (e.g., lattes, cappuccinos)
- Non-coffee drinks (e.g., teas, chocolate-based drinks)
- Seasonal or specialty drinks

### Pastries (Sample Categories)

- Breads
- Cakes
- Cookies & baked goods

---

## 🛠 Tech Stack

### Frontend

- React
- Axios (API requests)
- React Router (navigation)

### Backend

- Django
- Django REST Framework
- SQLite (development database)

---

## 📂 Project Structure

```
Cafe-Luna/
│
├── frontend/        # React application
│   ├── src/
│   └── package.json
│
├── backend/         # Django project
│   ├── api/
│   ├── manage.py
│   └── requirements.txt
│
└── README.md
```

---

## 🚀 Getting Started

### Backend Setup (Django)

1. Navigate to the backend folder:

   ```bash
   cd backend
   ```

2. Create and activate a virtual environment
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the server:

   ```bash
   python manage.py runserver
   ```

Backend will run at `http://127.0.0.1:8000/`

---

### Frontend Setup (React)

1. Navigate to the frontend folder:

   ```bash
   cd frontend
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Start the React app:

   ```bash
   npm start
   ```

Frontend will run at `http://localhost:3000/`

---

## 🔑 Environment Variables

Create a `.env` file in the frontend directory based on the sample below:

### `.env.sample`

```
REACT_APP_API_URL=http://127.0.0.1:8000
```

---

## 📌 Future Improvements

- User authentication (admin & customer roles)
- Shopping cart and checkout system
- Search and filter menu items
- Ratings and reviews
- Responsive mobile design

---

## 🌙 Project Goal

Cafe Luna aims to demonstrate full‑stack development using React and Django by simulating a real café menu system with detailed product information and clean UI/UX design.

---

Made with ☕ and 🌙
