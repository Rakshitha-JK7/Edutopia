# EduPortal (VTU Study)

An educational website built with Django to provide notes, academic information, and subscription-based content.

## Project Structure

The project follows a modular Django app structure:

```
vtu_study/
├── vtu_study/          # Project configuration (settings, urls, middleware)
├── accounts/           # User management and authentication
├── subscriptions/      # Subscription plans and webhook handling
├── blogs/              # Educational content and blog posts
├── payments/           # Payment processing (Razorpay integration)
├── templates/          # Global templates
├── static/             # Static files (CSS, JS, Images)
└── media/              # User-uploaded media
```

## Features
- **Accounts**: User registration and management.
- **Subscriptions**: Premium content access.
- **Blogs**: Educational articles and notes.
- **Payments**: Integrated with Razorpay.

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Rakshitha-JK7/EduPortal.git
   cd EduPortal (or your project folder)
   ```

2. **Create a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django
   # Add other requirements if any
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

   Access the site at `http://127.0.0.1:8000/`.

## Contributing
1. Fork the repository.
2. Create a new branch (`git checkout -b feature/YourFeature`).
3. Commit your changes (`git commit -m 'Add some feature'`).
4. Push to the branch (`git push origin feature/YourFeature`).
5. Open a Pull Request.
