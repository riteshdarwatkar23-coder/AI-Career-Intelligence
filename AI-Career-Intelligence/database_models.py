from sqlalchemy import Integer,String
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column

class Base(DeclarativeBase):
    pass

class Job(Base):
    __tablename__ = "jobs"
    id: Mapped[int] = mapped_column(Integer, primary_key= True)
    title: Mapped[str] = mapped_column(String(150), nullable= False)
    company: Mapped[str] = mapped_column(String(150), nullable= False)
    location: Mapped[str] = mapped_column(String(100), nullable= False)
    source_id: Mapped[int | None] = mapped_column(Integer, nullable= True)

    