from sqlalchemy import String, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import JSONB
from app.db.database import Base
import enum
from typing import Any


class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[int] = mapped_column(primary_key=True)
    display_name: Mapped[str] = mapped_column(String)


class Model(Base):
    __tablename__= "models"

    id: Mapped[int] = mapped_column(primary_key=True)
    tenant_id : Mapped[int] = mapped_column(ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True)
    version_id : Mapped[int] = mapped_column(index=True)


class ResourceType(Base):
    __tablename__= "resource_types"

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str] = mapped_column(String)
    model_id : Mapped[int] = mapped_column(ForeignKey("model.id", ondelete="CASCADE"), nullable=False, index=True)


class RuleType(str, enum.Enum):
    RELATION = "relations"
    PERMISSION = "permission"


class ModelRule(Base):
    __tablename__ = "model_rules"

    id : Mapped[int] = mapped_column(primary_key=True)
    type : Mapped[str] = mapped_column(Enum(RuleType))
    resource_type : Mapped[int] = mapped_column(ForeignKey("resource_types.id", ondelete="CASCADE"), nullable=False, index=True)
    name : Mapped[str] = mapped_column(String)
    model_id : Mapped[int] = mapped_column(ForeignKey("model.id", ondelete="CASCADE"), nullable=False, index=True)


class Relation(Base):
    __tablename__= "relations"

    id : Mapped[int] = mapped_column(primary_key=True)
    rule_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))
    subject : Mapped[int] = mapped_column(ForeignKey("resource_types.id"))
    subject_relation : Mapped[int] = mapped_column(ForeignKey("relations.id"))


class Permission(Base):
    __tablename__= "permissions"

    id : Mapped[int] = mapped_column(primary_key=True)
    rule_id : Mapped[int] = mapped_column(ForeignKey("model_rules.id", ondelete="CASCADE"))
    expression : Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)


class Relationship(Base):
    __tablename__= "relationships"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    model_id: Mapped[str] = mapped_column(
        ForeignKey("models.id", ondelete="CASCADE"), nullable=False, index=True
    )
    resource_type: Mapped[str] = mapped_column(String, nullable=False)
    resource_id: Mapped[str] = mapped_column(String, nullable=False)
    relation: Mapped[str] = mapped_column(String, nullable=False)
    subject_type: Mapped[str] = mapped_column(String, nullable=False)
    subject_id: Mapped[str] = mapped_column(String, nullable=False)
    subject_relation: Mapped[str | None] = mapped_column(String, nullable=True)

