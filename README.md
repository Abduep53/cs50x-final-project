# My Notes by Yusufbek Aburakhimov

## CS50x 2025 Final Project

**Video Demo:** https://youtu.be/neB-qls5W4o

## Overview

My Notes is a web-based note-taking application that allows users to create, view, and manage their personal notes securely. Built with Flask and SQLite, this application demonstrates fundamental web development principles including user authentication, database management, and server-side rendering with Jinja templates. The application provides a clean, intuitive interface for users to organize their thoughts, ideas, and important information in one centralized location.

## Features

### User Authentication
The application implements a complete authentication system that ensures each user's notes remain private and secure. Users must register with a unique username and password before accessing the application. Passwords are hashed using Werkzeug's security functions, specifically `generate_password_hash()` and `check_password_hash()`, ensuring that plain-text passwords are never stored in the database. This follows industry best practices for password security.

Once registered, users can log in using their credentials. The application utilizes Flask sessions to maintain user state across requests, allowing users to remain logged in as they navigate between pages. A custom `@login_required` decorator protects routes that require authentication, automatically redirecting unauthorized users to the login page.

### Note Management
After logging in, users are presented with a dashboard displaying all their notes in a clean, tabular format. Each note includes a title, content preview, and timestamp indicating when it was created. The interface is designed to be responsive and user-friendly, with Bootstrap styling providing a modern, professional appearance.

Users can create new notes by clicking the "Add New Note" button, which takes them to a dedicated form page. The form includes fields for the note title and content, with both fields being required to ensure data quality. Upon submission, the note is stored in the database with a foreign key linking it to the user's account, ensuring complete data isolation between users.

The delete functionality allows users to remove notes they no longer need. Each note has a delete button that, when clicked, prompts the user for confirmation before permanently removing the note from the database. This prevents accidental deletions and provides a better user experience.

## Technical Implementation

### Database Schema
The application uses SQLite for data persistence, with two main tables:

**users table:**
- `id`: Primary key, auto-incrementing integer
- `username`: Unique text field for user identification
- `hash`: Text field storing the hashed password

**notes table:**
- `id`: Primary key, auto-incrementing integer
- `user_id`: Foreign key referencing users.id
- `title`: Text field for the note title
- `content`: Text field for the note body
- `timestamp`: DateTime field with automatic timestamp generation

The schema is automatically created on first run through the `init_db()` function in app.py, making deployment straightforward.

### File Structure

**app.py**: The main application file containing all route definitions and business logic. It handles user registration, login, logout, note creation, viewing, and deletion. The file also includes database helper functions for establishing connections and initializing the schema.

**helpers.py**: Contains the `login_required` decorator function, which wraps protected routes to ensure only authenticated users can access them. This modular approach follows the DRY (Don't Repeat Yourself) principle.

**templates/layout.html**: The base template that all other templates extend. It includes the Bootstrap CSS framework, navigation bar, flash message handling, and footer. The navbar dynamically displays different options based on whether a user is logged in.

**templates/index.html**: The home page template displaying all notes in a responsive table. It includes conditional logic to show a helpful message when no notes exist.

**templates/login.html**: A clean login form with fields for username and password, plus a link to the registration page.

**templates/register.html**: Registration form with fields for username, password, and password confirmation, ensuring users don't make typos when setting their password.

**templates/add.html**: A form for creating new notes with a large textarea for content entry and proper labeling for accessibility.

**static/styles.css**: Custom CSS providing additional styling beyond Bootstrap, including animations, hover effects, and responsive design improvements for various screen sizes.

## Design Decisions

I chose Flask over other frameworks due to its simplicity and flexibility, making it ideal for learning web development fundamentals. SQLite was selected as the database engine because it requires no separate server process and stores the entire database in a single file, simplifying deployment and portability.

Bootstrap was incorporated to ensure the application looks professional without extensive custom CSS work. However, I added custom styles to personalize the application and demonstrate CSS proficiency.

The decision to implement a @login_required decorator separately in helpers.py reflects professional code organization practices taught in CS50, making the code more maintainable and reusable.

## Future Improvements

Potential enhancements include:
- Note editing functionality
- Search and filter capabilities
- Note categories or tags for better organization
- Rich text formatting with a WYSIWYG editor
- Sharing notes between users
- Export notes to PDF or text files
- Dark mode theme option

## How to Run

1. Install dependencies: `pip install flask flask-session`
2. Run the application: `flask run`
3. Open your browser to `http://127.0.0.1:5000`

This project demonstrates proficiency in full-stack web development, database design, security best practices, and user interface design—all essential skills for modern software development.

