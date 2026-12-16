import uuid
from datetime import datetime
from sqlalchemy import DateTime, String, Uuid
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

# custom 
from db.schemas.base_schema import Base
from config_utils.time import utcnow
from db.schemas.context_turns import ContextTurn
from db.schemas.token_usage_records import TokenUsageRecord

class AgentSessionRecord(Base):
    __tablename__ = 'agent_sessions'

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)

    session_key: Mapped[str] = mapped_column(String(128), unique=True, index=True, nullable=False)

    last_agent: Mapped[str | None] = mapped_column(String(128), nullable=True)

    shared_state: Mapped[dict] = mapped_column(JSONB, default=dict, nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False
    )

    turns: Mapped[list["ContextTurn"]] = relationship(
        back_populates="session", cascade="all, delete-orphan", order_by="ContextTurn.turn_index"
    )

    # will be worked on later
    # snapshots: Mapped[list["SwarmRunSnapshot"]] = relationship(
    #     back_populates="session", cascade="all, delete-orphan"
    # )

    token_logs: Mapped[list["TokenUsageRecord"]] = relationship(
        back_populates="session", cascade="all, delete-orphan"
    )