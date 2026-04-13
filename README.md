# Food Ordering System

A comprehensive, web-based food ordering platform built using Django. This system allows restaurants to manage their menus and customers to browse, order food, and track their orders.

## Overview

The Food Ordering System is designed for academic college projects and as a robust starting point for real-world applications. It supports distinct user roles with tailored dashboards and functionalities.

### Key Features

*   **Role-Based Access Control:** Separate accounts and dashboards for **Customers** and **Restaurants**.
*   **Customer Features:** 
    *   Browse available restaurants and menus.
    *   Add items to the cart and place orders.
    *   View order history and track current order status.
*   **Restaurant Features:**
    *   Manage menu items (Add, Edit, Delete).
    *   View and fulfill incoming customer orders.
    *   Update order statuses (e.g., Pending, Preparing, Delivered).
*   **Secure Authentication:** User registration and login handled securely by Django's build-in authentication, extended via a custom user model.

## Technology Stack

*   **Backend:** Python, Django
*   **Frontend:** HTML5, CSS3, Bootstrap
*   **Database:** SQLite (default, easily scalable to PostgreSQL/MySQL)

## Project Structure

The project is divided into the following core Django applications:
*   `accounts/`: Handles user authentication and the custom User model (distinguishing between Customers and Restaurants).
*   `customer/`: Contains views, templates, and logic for the customer-facing side (browsing menus, cart, checkout, order history).
*   `restaurant/`: Manages the restaurant dashboard, menu management, and order fulfillment.
*   `config/`: The core Django project configuration folder (settings, main URLs).

---

## 🚀 Getting Started

Follow these steps to set up the project locally on your machine.

### Prerequisites
Make sure you have the following installed:
*   [Python 3.8+](https://www.python.org/downloads/)
*   `pip` (Python package installer)

### Installation & Setup

1. **Clone or Extract the Repository:**
   Navigate into the project directory where `manage.py` is located.
   ```bash
   cd food_ordering_system
   ```

2. **Create a Virtual Environment (Recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment:**
   * **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies:**
   Install Django and any other required packages.
   ```bash
   pip install django
   ```
   *(If your project uses images for menu items, you may also need to install Pillow: `pip install pillow`)*

5. **Apply Database Migrations:**
   Set up the SQLite database and create the necessary tables.
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a Superuser (Admin Account):**
   To access the Django Admin panel and manage users/data backend, create an admin account.
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to set a username, email, and password.

### Running the Application

1. **Start the Development Server:**
   ```bash
   python manage.py runserver
   ```
2. **Access the Application:**
   Open your web browser and go to:
   * **Main App:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   * **Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

### Usage Guide

1. **Registering:** Start by registering a new account. The registration form should allow you to choose whether you are a **Customer** or a **Restaurant**.
2. **Restaurant Flow:** Register/Login as a restaurant -> Go to the dashboard -> Add food items to your menu -> View incoming orders.
3. **Customer Flow:** Register/Login as a customer -> Browse available restaurants -> View their menu -> Add items to cart -> Checkout -> Track your order in your dashboard.

---

## Further Configuration
*   **Database:** If you plan to switch from SQLite to PostgreSQL or MySQL, update the `DATABASES` configuration in `config/settings.py` and install the respective database driver (e.g., `psycopg2` for PostgreSQL).
*   **Static Files:** For production deployment, ensure you configure static files properly using `python manage.py collectstatic`.
