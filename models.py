from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean
from database import base

class trf(base):
    __tablename__ = "trf_v2"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tit: Mapped[str] = mapped_column(String(100), nullable=False)
    dsc: Mapped[str] = mapped_column(String(300), nullable=True)
    done: Mapped[bool] = mapped_column(Boolean, default=False)