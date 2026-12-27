from database_models import Base, Course
from database.connection import engine

def create_course_table():
    Base.metadata.create_all(
        bind=engine,
        tables=[Course.__table__]
    )

    print("Courses table created successfully!")

if __name__  ==  "__main__":
    create_course_table()
