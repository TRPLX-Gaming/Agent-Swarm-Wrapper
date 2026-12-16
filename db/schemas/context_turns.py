import uuid
from datetime import datetime
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

# custom
from db.schemas.base_schema import Base 
from db.schemas.agent_sessions import AgentSessionRecord
from config_utils.time import utcnow


class ContextTurn(Base):
    __tablename__ = "context_turns"

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)

    session_id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True), ForeignKey("agent_sessions.id", ondelete="CASCADE"), index=True, nullable=False
    )

    turn_index: Mapped[int] = mapped_column(Integer, nullable=False)

    role: Mapped[str] = mapped_column(String(32), nullable=False)

    agent_name: Mapped[str | None] = mapped_column(String(128), nullable=True)

    content: Mapped[str] = mapped_column(Text, nullable=False)

    is_compacted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)

    session: Mapped["AgentSessionRecord"] = relationship(back_populates="turns")
