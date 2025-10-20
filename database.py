from sqlalchemy import create_engine, Column, Integer, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# Database connection string for SQLite
db_url = "sqlite:///weather_database.db"
engine = create_engine(db_url)

# Create base class for ORM models
Base = declarative_base()


# C4: Second class that creates a table in SQLite using SQLAlchemy ORM
class WeatherData(Base):
    __tablename__ = 'weather_data'
    id = Column(Integer, primary_key=True)
    latitude = Column(Float)
    longitude = Column(Float)
    month = Column(Integer)
    day = Column(Integer)
    year = Column(Integer)
    avg_temp = Column(Float)
    max_temp = Column(Float)
    min_temp = Column(Float)
    avg_wind_speed = Column(Float)
    max_wind_speed = Column(Float)
    min_wind_speed = Column(Float)
    sum_precip = Column(Float)
    max_precip = Column(Float)
    min_precip = Column(Float)


# Create the table in the database
Base.metadata.create_all(engine)

# Create session for database operations
Session = sessionmaker(bind=engine)
session = Session()
