import enum
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Enum
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

class TaskSource(enum.Enum):
    MANAGER = "Manager"
    COLLEAGUE = "Colleague"
    WEEKLY_REPEAT = "Weekly Repeat"

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, index=True, nullable=False)
    source = Column(Enum(TaskSource), nullable=False)
    priority_rank = Column(Integer, nullable=False) # 1 for Manager, 2 for Weekly Repeat, 3 for Colleague
    is_weekly_repeat = Column(Boolean, default=False)
    due_time_str = Column(String, nullable=True) # Storing as string "HH:MM" for simplicity in UI
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return (f"<Task(id={self.id}, description='{self.description}', "
                f"source='{self.source.value}', priority_rank={self.priority_rank}, "
                f"is_weekly_repeat={self.is_weekly_repeat}, completed={self.completed})>")
