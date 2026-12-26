from database_models import Base, Course
from engine import engine

Base.metadata.create_all(
    bind=engine,
    tables=[Course.__table__]
)

print("Courses table created successfully!")