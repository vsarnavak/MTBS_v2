from flask import Flask, render_template, redirect, request, jsonify, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from models import db, User, Admin, Venue, Show, Booking
from auth import auth_fn
from flask_mail import Message, Mail
from datetime import datetime
import os, jwt, base64
import pandas as pd
from jinja2 import BaseLoader, Environment
import redis, json
from celery import Celery
from celery.schedules import crontab, timedelta
from flask_caching import Cache

basedir = os.path.abspath(os.path.dirname(__file__))
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///dev_db.sqlite3"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['DEBUG'] = True
app.config['FLASK_DEBUG'] = True
app.config['SECRET_KEY'] = "onepiece"
app.config['MAIL_SERVER'] = '0.0.0.0'
app.config['MAIL_PORT'] = 1025
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_DEFAULT_SENDER'] = 'test@test.com'
app.config['MAIL_MAX_EMAILS'] = None
app.config["CELERY_TIMEZONE"] = "UTC"
app.config['FAIL_MAIL_SILENTLY'] = False
db = SQLAlchemy(app)
CORS(app)
CORS(origins="*")

redis_cli = redis.Redis(host="localhost", port=6379, db=0)

cache = Cache(config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_HOST': 'localhost',
    'CACHE_REDIS_PORT': 6379,
    'CACHE_REDIS_URL':'redis://localhost:6379',
    'CACHE_KEY_PREFIX': 'movies'
    })
mail = Mail()
mail.init_app(app)
cache.init_app(app)

celery = None

celery = Celery(
    __name__,
    broker = "redis://localhost:6379",
    backend = "redis://localhost:6379"
)

app.app_context().push()

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == "POST":
        data = request.json
        new_user = User(username = data['username'], email = data['email'], password = data['password'])
        db.session.add(new_user)
        db.session.commit()
    return request.json

@app.route('/login', methods=['GET', 'POST'])
def login():
    data = request.json
    print(data)
    try:
        user = db.session.query(User).filter_by(username = data['username']).first()
        if not user:
            return jsonify({'msg' : 'user doesnt exist'})
        if data['password'] == user.password:
            print(data)
            token = jwt.encode({'user': user.username}, app.config['SECRET_KEY'], algorithm="HS256")
            user.activity = datetime.now()
            print(user.activity)
            db.session.commit()
            return jsonify({'token' : token})
        else:
            return jsonify({'msg':'Wrong password'})
    except:
        return jsonify({'msg' : 'unknown error'})
    
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    data = request.json
    try:
        admin = Admin.query.filter_by(username = data['username']).first()
        if not admin:
            return jsonify({'msg' : 'admin doesnt exist'})
        if data['password'] == admin.password:
            print(data)
            token = jwt.encode({'admin': admin.username}, app.config['SECRET_KEY'])
            print(token)
            return jsonify({'token' : token})
        else:
            return jsonify({'msg':'Wrong password'})
    except:
        return jsonify({'msg' : 'unknown error'})
    
@app.route('/venues', methods=['GET', 'POST'])
@auth_fn
@cache.cached(timeout=1)
def venues():
    try:
        venues = Venue.query.all()
        f_venue = []
        print(venues[0].name)
        for venue in venues:
            d = {
                'id' : venue.id,
                'name' : venue.name,
                'place' : venue.place,
                'location' : venue.location,
                'capacity' : venue.capacity
            }
            f_venue.append(d)
        return jsonify(f_venue)
    except:
        return jsonify({'msg' : 'unknown error'})
    
@app.route('/add_venue', methods=['GET', 'POST'])
@auth_fn
def add_venue():
    data = request.json
    print(data)
    try:
        new_venue = Venue(name = data['name'], place = data['place'], location = data['location'], capacity = data['capacity'])
        db.session.add(new_venue)
        db.session.commit()
        return request.json
    except:
        return jsonify({'msg' : 'unknown error'})
    
@app.route('/edit_venue/<int:venue_id>', methods=['GET', 'POST'])
@auth_fn
def edit_venue(venue_id):
    venue = db.session.query(Venue).get(venue_id)
    data = request.json
    print(data['name'])
    if request.method == "POST":
        venue.name = data['name']
        venue.place = data['place']
        venue.location = data['location']
        venue.capacity = data['capacity']
        db.session.commit()
    return request.json

@app.route('/delete_venue/<int:venue_id>', methods=['GET', 'POST'])
@auth_fn
def venue_delete(venue_id):
    venue = db.session.query(Venue).filter_by(id=venue_id).first()
    if venue:
        shows = db.session.query(Show).filter_by(venue_id=venue_id).all()
        for show in shows:
            db.session.delete(show)
        db.session.delete(venue)
        db.session.commit()
    return jsonify({'msg' : 'done'})
    
@app.route('/shows', methods=['GET', 'POST'])
@auth_fn
@cache.cached(timeout=1)
def shows():
    try:
        shows = Show.query.all()
        f_show = []
        for show in shows:
            m1 = int(show.date.split('-')[1])
            d1 = int(show.date.split('-')[2])
            t = datetime.now()-timedelta(days=1)
            m2 = t.month
            d2 = t.day
            if (m1>m2) or (m1 == m2 and d1 > d2):
                d = {
                    'id' : show.id,
                    'name' : show.name,
                    'tags' : show.tags,
                    'date' : show.date,
                    'rating' : show.rating,
                    'time' : show.time,
                    'img_dest' : show.img_dest,
                    'venue_id' : show.venue_id,
                    'available_seats' : show.available_seats
                }
                f_show.append(d)
        return jsonify(f_show)
    except:
        return jsonify({'msg' : 'unknown error'})

@app.route('/add_show/<int:venue_id>', methods=['GET', 'POST'])
@auth_fn
def add_show(venue_id):
    data = request.form
    print(data)
    shows = Show.query.all()
    for show in shows:
        if (data['time'] == show.time) and (data['date'] == show.date):
            print("show not added")
            return "hi"
    if 'img' in request.files:
        print('hi')
        f = request.files['img']
        Bimg = base64.b64encode(f.read())
        strI = Bimg.decode('UTF-8')
        new_show = Show(name = data['name'], img_dest = strI, rating = data['rating'], tags = data['tags'], time = data['time'], date = data['date'], price = data['price'], desc = data['desc'], seats = data['seats'], available_seats = data['seats'], venue_id = venue_id)
    else:
        new_show = Show(name = data['name'], rating = data['rating'], tags = data['tags'], time = data['time'], date = data['date'], price = data['price'], desc = data['desc'], seats = data['seats'], available_seats = data['seats'], venue_id = venue_id)
    db.session.add(new_show)
    db.session.commit()
    return "yo"

@app.route('/edit_show/<int:show_id>', methods=['GET', 'POST'])
@auth_fn
def edit_show(show_id):
    show = db.session.query(Show).get(show_id)
    data = request.form
    print(data['name'])
    if request.method == "POST":
        show.name = data['name']
        show.tags = data['tags']
        show.time = data['time']
        show.date = data['date']
        show.rating = data['rating']
        print(data['rating'])
        show.price = data['price']
        show.desc = data['desc']
        show.seats = data['seats']
        show.available_seats = data['seats']
        if 'img' in request.files:
            f = request.files['img']
            Bimg = base64.b64encode(f.read())
            strI = Bimg.decode('UTF-8')
            show.img_dest = strI
        db.session.commit()
    return "hi"

@app.route('/delete_show/<int:show_id>', methods=['GET', 'POST'])
@auth_fn
def show_delete(show_id):
    show = db.session.query(Show).filter_by(id=show_id).first()
    if show:
        db.session.delete(show)
        db.session.commit()
    return jsonify({'msg' : 'done'})


@app.route('/book/<int:showid>/<int:t>/<int:cost>', methods=['GET', 'POST'])
@auth_fn
def confirm_book(showid, t, cost):
    show = db.session.query(Show).filter_by(id=showid).first()
    print("hello")
    venue = Venue.query.get(show.venue_id)
    token = request.headers.get('Authorization')
    obj = jwt.decode(token, 'onepiece', algorithms=['HS256'])
    user = User.query.filter_by(username = obj["user"]).first()
    print(user.username)
    new_booking = Booking(username = user.username, show_id = show.id, timing = show.time, price = cost, number_of_tickets = t, venue_name = venue.name)
    db.session.add(new_booking)
    x = show.available_seats - t
    show.available_seats = x
    db.session.commit()

    return jsonify({'msg' : 'done'})


@app.route('/venue/<int:show_id>', methods=['GET'])
@auth_fn
def venue(show_id):
    try:
        show = db.session.query(Show).filter_by(id=show_id).first()
        venue_id = show.venue_id
        venue = db.session.query(Venue).filter_by(id=venue_id).first()
        f_venue = []
        d = {
            'id' : venue.id,
            'name' : venue.name,
            'place' : venue.place,
            'location' : venue.location,
            'capacity' : venue.capacity
        }
        f_venue.append(d)
        f_venue = f_venue[::-1]
        return jsonify(f_venue)
    except:
        return jsonify({'msg' : 'unknown error'})
    
@app.route('/show/<int:show_id>', methods=['GET'])
def show(show_id):
    try:
        show = db.session.query(Show).filter_by(id=show_id).first()
        f_show = []
        d = {
                'id' : show.id,
                'name' : show.name,
                'desc' : show.desc,
                'price' : show.price,
                'time' : show.time,
                'date' : show.date,
                'available_seats' : show.available_seats,
                'venue_id' : show.venue_id
            }
        f_show.append(d)
        return jsonify(f_show)
    except:
        return jsonify({'msg' : 'unknown error'})

@app.route('/profile', methods=['GET', 'POST'])
@auth_fn
def profile():
    try:
        token = request.headers.get('Authorization')
        print(token)
        obj = jwt.decode(token, 'onepiece', algorithms=['HS256'])
        user = User.query.filter_by(username = obj["user"]).first()
        bookings = Booking.query.filter_by(username = user.username).all()
        f_bookings = []
        for booking in bookings:
            d = {
                'id' : booking.id,
                'username' : booking.username,
                'show_id' : booking.show_id,
                'price' : booking.price,
                'timing' : booking.timing,
                'number_of_tickets' : booking.number_of_tickets,
                'venue_name' : booking.venue_name
            }
            f_bookings.append(d)
        return jsonify(f_bookings)
    except:
        return jsonify({'msg' : 'unknown error'})

@app.route("/export_csv/<int:venue_id>", methods=['GET', 'POST'])
def export_csv(venue_id):
    try:
        export_CSV.delay(venue_id)
        return {"msg":"Exported CSV"}
    except:
        return {"msg":"error"}, 400
    
@celery.task(name='daily_reminder')
def daily_reminder():
    with app.app_context():
        bookings = Booking.query.all()
        users = User.query.all()
        print(bookings)
        l= []
        for booking in bookings:
            print(booking.book_time)
            if booking.book_time < (datetime.now()-timedelta(days=1)):
                print("hello mail")
                user = User.query.filter_by(username = booking.username).first()
                if user.username not in l:
                    msg = Message("Hey"+ user.username, recipients=[user.email], body="Hey "+user.username+" It's been a while since you booked tickets for a show. Today seems like a good time :)")
                    mail.send(msg)
                    l.append(user.username)
        for user in users:
            if user.activity < (datetime.now()-timedelta(days=1)):
                if user.username not in l:
                    msg = Message("Hey"+ user.username, recipients=[user.email], body="Hey "+user.username+" It's been a while since you've seen a movie. How about today?")
                    mail.send(msg)
                    l.append(user.username)

t ='''<!DOCTYPE html>
<html>
<head>
    <title>Your Monthly Booking Details</title>
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
</head>
<body>
    <div class="container mt-5">
        <h1 class="mb-4">Your Monthly Personal Report</h1>
        <h2>Hey {{ user.username }},</h2>
        <p>Here are your booking stats for the past month:</p>
        <br/>
        <ul class="list-group">
        {% if shows %}
            <h3>List of movies:</h3>
                            <ul style="list-style: disc;width:max-content;text-align:left">
                                {% for show in shows %}
                                <li>Name : {{ show["name"] }} <br> Rating : {{ show["rating"] }} <br> You watched it on : {{ show["date"] }} </li>
                                {% endfor %}
                            </ul>
        {% else %}
        You haven't booked any shows this month!
        {% endif %}
        </ul>
    </div>
</body>
</html>'''



@celery.task(name='monthly_report')
def monthly_report():
    with app.app_context():
        users = User.query.all()
        bookings = Booking.query.all()
        #shows = Show.query.all()
        for user in users:
            li = []
            for booking in bookings:
                if booking.username == user.username:
                    show = Show.query.filter_by(id = booking.show_id).first()
                    d = {
                        'id' : show.id,
                        'name' : show.name,
                        'desc' : show.desc,
                        'price' : show.price,
                        'rating' : show.rating,
                        'date' : show.date,
                        'available_seats' : show.available_seats,
                        'venue_id' : show.venue_id,
                        'tickets' : booking.number_of_tickets
                    }
                    li.append(d)
            msg = Message("Hey"+ user.username, recipients=[user.email], body="Here is your monthly report", html=Environment(loader=BaseLoader).from_string(t).render(user = user, shows = li))
            mail.send(msg)    


@celery.task(name='export')
def export_CSV(venue_id):
    with app.app_context():
        venue = Venue.query.filter_by(id=venue_id).first()
        shows = Show.query.filter_by(venue_id=venue.id).all()
        shows_l = []
        for show in shows:
            show_d = {}
            show_d["id"] =  show.id
            show_d["name"] = show.name
            show_d["ratings"] = show.rating
            show_d["price"] = show.price
            show_d["tags"] = show.tags
            shows_l.append(show_d)
        data = pd.DataFrame(shows_l)
        data.to_csv(os.path.join(basedir, f'{venue.name}.csv'), index=False)
        message = Message("Hey", recipients=["aakblaziken@gmail.com"], body="Exported csv of the requested venue")
        message.attach(filename=f'{venue.name}.csv', content_type='text/csv', data=open(os.path.join(basedir, f'{venue.name}.csv'), 'rb').read())
        mail.send(message)

@celery.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(crontab(hour="19", minute="45"), daily_reminder, name='daily at 7:45 P.M.')
    sender.add_periodic_task(crontab(day_of_month=24, month_of_year="*"), monthly_report, name='monthly rep')

if __name__ == '__main__':
    app.run(debug=True)