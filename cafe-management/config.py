import os


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'secretkey')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL', 'mysql+pymysql://root:password@db/cafe_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False