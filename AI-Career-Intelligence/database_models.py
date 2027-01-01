from sqlalchemy import Integer,String,Text,Date,DateTime,JSON,UniqueConstraint
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from datetime import datetime

class Base(DeclarativeBase):
    pass

class Job(Base):
    __tablename__ = "jobs"
    id: Mapped[int] = mapped_column(Integer, primary_key= True)
    title: Mapped[str] = mapped_column(String(150), nullable= False)
    company: Mapped[str] = mapped_column(String(150), nullable= False)
    location: Mapped[str] = mapped_column(String(100), nullable= False)
    source_id: Mapped[int | None] = mapped_column(Integer, nullable= True)
    normalized_location: Mapped[str | None] = mapped_column(String(150), nullable=True)
    location_options: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    application_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    date_posted: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    date_updated: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    workplace_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    commitment: Mapped[str | None] = mapped_column(String(100), nullable=True)
    department: Mapped[str | None] = mapped_column(String(150), nullable=True)
    team: Mapped[str | None] = mapped_column(String(150), nullable=True)
    source: Mapped[str | None] = mapped_column(String(100), nullable=True)
    cleaned_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    extracted_skills: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    normalized_skills: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    title_skills: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    combined_skills: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    job_type: Mapped[str | None] = mapped_column(String(30), nullable=True)

class Course(Base):
    __tablename__ = "courses"
    __table_args__ = (UniqueConstraint("platform","external_id", name="uq_course_platform_external_id"),)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    external_id: Mapped[str] = mapped_column(String(100), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    subtitle: Mapped[str | None] = mapped_column(Text, nullable=True)
    outcome: Mapped[str | None] = mapped_column(Text, nullable=True)
    certification: Mapped[str | None] = mapped_column(String(100), nullable=True)
    access: Mapped[str | None] = mapped_column(String(100), nullable=True)
    released: Mapped[Date | None] = mapped_column(Date, nullable=True)
    repository: Mapped[str | None] = mapped_column(String(500),nullable=True)
    platform: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str | None] = mapped_column(String(100), nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    skills: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    technologies: Mapped[list[str] | None]= mapped_column(JSON, nullable=True)
    level: Mapped[str | None] = mapped_column(String(50), nullable=True)
    duration: Mapped[str | None] = mapped_column(String(100), nullable=True)
    duration_minutes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    price: Mapped[str | None] = mapped_column(String(50), nullable=True)
    url: Mapped[str] = mapped_column(String(500), nullable=False)
    prerequisites: Mapped[str | None] = mapped_column(Text, nullable=True)
    languages: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    formats: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)


