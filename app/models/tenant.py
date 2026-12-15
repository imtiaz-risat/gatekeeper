from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base
from datetime import datetime

DEFAULT_TENANT_ID = "default"


class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[str] = mapped_column(primary_key=True)
    display_name: Mapped[str] = mapped_column(String)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
