from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
from models import db, User, Post, Analytics
from main import run_social_media_manager
from generate_calendar import generate_content_calendar
from generate_reports import generate_performance_reports
import pandas as pd

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///social_media_manager.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
@login_required
def dashboard():
    posts = Post.query.filter_by(user_id=current_user.id).order_by(Post.scheduled_time.desc()).limit(10).all()
    analytics = Analytics.query.join(Post).filter(Post.user_id == current_user.id).order_by(Analytics.date.desc()).limit(30).all()

    # Calculate summary stats
    total_posts = Post.query.filter_by(user_id=current_user.id).count()
    posted_posts = Post.query.filter_by(user_id=current_user.id, status='posted').count()
    total_engagement = sum(a.likes + a.shares + a.comments for a in analytics)

    return render_template('dashboard.html',
                         posts=posts,
                         analytics=analytics,
                         total_posts=total_posts,
                         posted_posts=posted_posts,
                         total_engagement=total_engagement)

@app.route('/generate_content', methods=['POST'])
@login_required
def generate_content():
    try:
        # Run CrewAI to generate content
        result = run_social_media_manager()

        # Parse result and save to database
        if result:
            # This would parse the CrewAI output and create Post records
            flash('Content generated successfully!', 'success')
        else:
            flash('Content generation failed. Check API keys.', 'error')

    except Exception as e:
        flash(f'Error generating content: {str(e)}', 'error')

    return redirect(url_for('dashboard'))

@app.route('/schedule_posts', methods=['POST'])
@login_required
def schedule_posts():
    try:
        # Generate calendar and save posts
        calendar_df = generate_content_calendar()

        # Save posts to database
        for _, row in calendar_df.iterrows():
            post = Post(
                content=row['Content'],
                platform=row['Platform'],
                theme=row['Theme'],
                hashtags=row['Hashtags'],
                scheduled_time=datetime.strptime(f"{row['Date']} {row['Time']}", '%Y-%m-%d %H:%M'),
                user_id=current_user.id
            )
            db.session.add(post)

        db.session.commit()
        flash(f'Scheduled {len(calendar_df)} posts successfully!', 'success')

    except Exception as e:
        flash(f'Error scheduling posts: {str(e)}', 'error')

    return redirect(url_for('dashboard'))

@app.route('/analytics')
@login_required
def analytics():
    # Generate performance reports
    try:
        report_df = generate_performance_reports()

        # Save analytics to database
        for _, row in report_df.iterrows():
            # Find corresponding post (simplified - in real app would match by content/date)
            post = Post.query.filter_by(platform=row['Platform'], user_id=current_user.id).first()
            if post:
                analytics_entry = Analytics(
                    post_id=post.id,
                    platform=row['Platform'],
                    likes=row['Likes'],
                    shares=row['Shares'],
                    comments=row['Comments'],
                    impressions=row['Impressions'],
                    engagement_rate=row['Engagement Rate']
                )
                db.session.add(analytics_entry)

        db.session.commit()

    except Exception as e:
        flash(f'Error generating analytics: {str(e)}', 'error')

    analytics_data = Analytics.query.join(Post).filter(Post.user_id == current_user.id).all()
    return render_template('analytics.html', analytics=analytics_data)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))

        flash('Invalid username or password', 'error')

    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Email already exists', 'error')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)
        new_user = User(username=username, email=email, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        flash('Account created successfully! Please log in.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# API endpoints for AJAX calls
@app.route('/api/posts', methods=['GET'])
@login_required
def get_posts():
    posts = Post.query.filter_by(user_id=current_user.id).all()
    return jsonify([{
        'id': p.id,
        'content': p.content,
        'platform': p.platform,
        'status': p.status,
        'scheduled_time': p.scheduled_time.isoformat() if p.scheduled_time else None
    } for p in posts])

@app.route('/api/analytics/summary', methods=['GET'])
@login_required
def get_analytics_summary():
    analytics = Analytics.query.join(Post).filter(Post.user_id == current_user.id).all()

    summary = {
        'total_likes': sum(a.likes for a in analytics),
        'total_shares': sum(a.shares for a in analytics),
        'total_comments': sum(a.comments for a in analytics),
        'avg_engagement_rate': sum(a.engagement_rate for a in analytics) / len(analytics) if analytics else 0
    }

    return jsonify(summary)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
