# Movie Ticket Booking Application
## Project Description

A movie ticket booking application designed to provide a seamless experience for both users and administrators. The application features separate login functionalities for users and admins, allowing for distinct levels of access and control.

The application is built with Flask as the backend, with SQLAlchemy as the database toolkit to access an SQL DB.

The frontend is made with Vue.js as the main JavaScript framework.

Users can browse and book tickets for various shows at different venues, with the ability to select the number of tickets they wish to purchase. The system automatically updates and displays the availability of tickets for each show. The user interface ensures a fast and smooth experience.

Admins have full control over the platform, with the ability to perform add, edit, and delete operations on shows and venues, ensuring the data is always up-to-date. To keep users engaged, the application also includes a cron job that sends out daily and monthly email reminders. The system is optimized for performance using Redis for caching.
- User Authentication: Secure token-based authentication with separate login and signup flows for users and admins.

- Show and Venue Management: Admins can add, edit, and delete shows and venues as needed.

- Ticket Booking: Users can easily book tickets for shows and select the number of tickets they want. The application also displays if a show is fully booked.

- Responsive and Fast UI: Built with Vue.js for a modern and responsive user experience.

- Automated Emails: Cron jobs are set up using Celery to send out daily and monthly emails to users.

- Performance Optimization: Caching is implemented using Flask-caching and Redis to improve performance.

Technologies Used
```
Backend: Flask, Flask-SQLAlchemy, Flask-Mail, Flask-caching, PyJWT, Redis, and Celery.

Frontend: Vue.js.
```
Database Schema

The application uses the following database schema to manage data:

    User: Stores user information including username, email, password, and last login activity.

    Admin: Stores admin credentials.

    Show: Contains detailed information about each show, such as name, tags, rating, time, date, price, description, and available seats.

    Venue: Stores information about venues, including name, place, location, and capacity.

    Booking: Tracks all ticket bookings, linking users to shows, and storing details like number of tickets, price, and booking time.

## Installing dependencies
To run the backend server and DB
```
cd backend
pip install -r req.txt
python3 app.py
```

To run celery (in a linux based system)

```
 celery -A app.celery worker --loglevel=INFO  -B
```

To run the frontend main application
```
cd ../frontend
npm install
npm run serve
```