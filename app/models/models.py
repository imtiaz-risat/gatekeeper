from sqlalchemy import String, ForeignKey, Enum, DateTime, func, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import JSONB
from app.db.database import Base
import enum
from typing import Any
from datetime import datetime
import uuid

DEFAULT_TENANT_ID = "default"

class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[str] = mapped_column(primary_key=True)
    display_name: Mapped[str] = mapped_column(String)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Model(Base):
    __tablename__= "models"

    id: Mapped[int] = mapped_column(primary_key=True)
    tenant_id : Mapped[int] = mapped_column(ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True)
    version_id : Mapped[str] = mapped_column(String(36),unique=True, default=str(uuid.uuid7()))
    source : Mapped[str] = mapped_column(Text)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    resource_types : Mapped[list["ResourceType"]] = relationship(back_populates="model")


class ResourceType(Base):
    __tablename__= "resource_types"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String)
    model_id : Mapped[int] = mapped_column(ForeignKey("models.id", ondelete="CASCADE"), nullable=False, index=True)

    model : Mapped["Model"] = relationship(back_populates="resource_types")
    rules : Mapped[list["ModelRule"]] = relationship(back_populates="resource_type")


class RuleType(str, enum.Enum):
    RELATION = "relation"
    PERMISSION = "permission"


class ModelRule(Base):
    __tablename__ = "model_rules"

    id : Mapped[int] = mapped_column(primary_key=True)
    type : Mapped[str] = mapped_column(Enum(RuleType))
    resource_type_id : Mapped[int] = mapped_column(ForeignKey("resource_types.id", ondelete="CASCADE"), nullable=False, index=True)
    name : Mapped[str] = mapped_column(String)
    model_id : Mapped[int] = mapped_column(ForeignKey("model.id", ondelete="CASCADE"), nullable=False, index=True)

    resource_type : Mapped["ResourceType"] = relationship(back_populates="rules")
    subjects : Mapped[list["Subject"] | None] = relationship(back_populates="rule_id", foreign_keys="Subject.rule_id")
    permission : Mapped["Permission" | None] = relationship(back_populates="rule_id")


class Subject(Base):
    __tablename__= "subjects"

    id : Mapped[int] = mapped_column(primary_key=True)
    rule_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))
    subject_type_id : Mapped[int] = mapped_column(ForeignKey("resource_types.id"), ondelete="CASCADE")
    subject_relation_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id"), ondelete="CASCADE")

    rule : Mapped["ModelRule"] = relationship(back_populates="subjects")
    subject_type : Mapped["ResourceType"] = relationship(foreign_keys=[subject_type_id])
    subject_relation : Mapped["ModelRule"] = relationship(foreign_keys=[subject_relation_id])


class Permission(Base):
    __tablename__= "permissions"

    id : Mapped[int] = mapped_column(primary_key=True)
    rule_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))
    expression : Mapped[dict[str, Any]] = mapped_column(JSONB)

    rule : Mapped["ModelRule"] = relationship(back_populates="permission")


class Relationship(Base):
    __tablename__= "relationships"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    tenant_id : Mapped[str] = mapped_column(ForeignKey("tenant.id", ondelete="CASCADE"))
    resource_type: Mapped[str] = mapped_column(String, nullable=False)
    resource_id: Mapped[str] = mapped_column(String, nullable=False)
    relation: Mapped[str] = mapped_column(String, nullable=False)
    subject_type: Mapped[str] = mapped_column(String, nullable=False)
    subject_id: Mapped[str] = mapped_column(String, nullable=False)
    subject_relation: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
