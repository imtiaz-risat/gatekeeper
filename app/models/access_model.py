from sqlalchemy import String, ForeignKey, Enum, DateTime, func, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB
from app.db.database import Base
import enum
from typing import Any
from datetime import datetime
import uuid

class Model(Base):
    __tablename__= "models"

    id: Mapped[int] = mapped_column(primary_key=True)
    tenant_id : Mapped[int] = mapped_column(ForeignKey("tenants.id", ondelete="CASCADE"), index=True)
    version_id : Mapped[str] = mapped_column(String(36),unique=True)
    source : Mapped[str] = mapped_column(Text)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    resource_types : Mapped[list["ResourceType"]] = relationship(back_populates="model")
    rules : Mapped[list["ModelRule"]] = relationship(back_populates="model")

class ResourceType(Base):
    __tablename__= "resource_types"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String)
    model_id : Mapped[int] = mapped_column(ForeignKey("models.id", ondelete="CASCADE"), index=True)

    model : Mapped["Model"] = relationship(back_populates="resource_types")
    rules : Mapped[list["ModelRule"]] = relationship(back_populates="resource_type")


class RuleType(str, enum.Enum):
    RELATION = "relation"
    PERMISSION = "permission"


class ModelRule(Base):
    __tablename__ = "model_rules"

    id : Mapped[int] = mapped_column(primary_key=True)
    type : Mapped[str] = mapped_column(Enum(RuleType))
    resource_type_id : Mapped[int] = mapped_column(ForeignKey("resource_types.id", ondelete="CASCADE"), index=True)
    name : Mapped[str] = mapped_column(String)
    model_id : Mapped[int] = mapped_column(ForeignKey("models.id", ondelete="CASCADE"), index=True)

    resource_type : Mapped["ResourceType"] = relationship(back_populates="rules")
    subjects : Mapped[list["Subject"] | None] = relationship(back_populates="rule", foreign_keys="Subject.rule_id")
    permission : Mapped["Permission | None"] = relationship(back_populates="rule")
    model : Mapped["Model"] = relationship(back_populates="rules")

class Subject(Base):
    __tablename__= "subjects"

    id : Mapped[int] = mapped_column(primary_key=True)
    rule_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))
    subject_type_id : Mapped[int] = mapped_column(ForeignKey("resource_types.id", ondelete="CASCADE"))
    subject_relation_id : Mapped[int | None] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))

    rule : Mapped["ModelRule"] = relationship(back_populates="subjects", foreign_keys=[rule_id])
    subject_type : Mapped["ResourceType"] = relationship(foreign_keys=[subject_type_id])
    subject_relation : Mapped["ModelRule | None"] = relationship(foreign_keys=[subject_relation_id])


class Permission(Base):
    __tablename__= "permissions"

    id : Mapped[int] = mapped_column(primary_key=True)
    rule_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))
    expression : Mapped[dict[str, Any]] = mapped_column(JSONB)

    rule : Mapped["ModelRule"] = relationship(back_populates="permission")
