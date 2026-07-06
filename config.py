class Config:
    SECRET_KEY = "votenow-secret-key"

    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://votenow:votenow123@localhost/votenow"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False 