from sqlalchemy import Column, Integer, Text, DateTime, CheckConstraint, func
from app.database import Base

class Post(Base):
    __tablename__ = "posts"
    __table_args__ = (
        CheckConstraint(
            "status IN ('draft','flagged','approved','published')",
            name="ck_posts_status",
        ),
        {"sqlite_autoincrement": True},
    )

    id = Column(Integer, primary_key=True)
    title = Column(Text, nullable=False)
    content = Column(Text, nullable=False)
    status = Column(Text, nullable=False, server_default="draft")
    flagged_reasons = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())