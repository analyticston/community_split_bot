from datetime import datetime, timezone

from sqlalchemy import Integer, String, ForeignKey, DATE, DATETIME, BigInteger, Float, Boolean, Null
from sqlalchemy.orm import DeclarativeBase, Mapped
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.testing.schema import mapped_column


class Base(AsyncAttrs, DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id = mapped_column(BigInteger, unique=True)
    telegram_username: Mapped[str] = mapped_column(String(128), nullable=True)
    registered_at: Mapped[datetime] = mapped_column(DATETIME, default=datetime.now(timezone.utc))
    referral_id: Mapped[str] = mapped_column(String(128))
    inviter_id: Mapped[str] = mapped_column(String(128), nullable=True)
    referral_percentage: Mapped[float] = mapped_column(Float, default=0.25)


class Withdrawal(Base):
    __tablename__ = "withdrawals"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id = mapped_column(BigInteger, unique=True)
    amount: Mapped[float] = mapped_column(Float, default=0.0)
    status: Mapped[bool] = mapped_column(Boolean, default=False)


class Tariff(Base):
    __tablename__ = "tariffs"

    id: Mapped[int] = mapped_column(primary_key=True)
    tariff_name_tech: Mapped[str] = mapped_column(String(128))  # название тарифа
    base_price: Mapped[float] = mapped_column(Float)  # Базовая цена за 1 месяц тарифа в usd
    tariff_name: Mapped[str] = mapped_column(String(128))  # название тарифа на русском


class Duration(Base):
    __tablename__ = "durations"

    id: Mapped[int] = mapped_column(primary_key=True)
    duration: Mapped[str] = mapped_column(String(128))  # продолжительность
    days: Mapped[int] = mapped_column(Integer)  # кол-во дней
    discount: Mapped[int] = mapped_column(Integer)  # от 0 до 100
    months: Mapped[int] = mapped_column(Integer)  # кол-во месяцев


class TxnHash(Base):
    __tablename__ = "txn_hashs"

    id: Mapped[int] = mapped_column(primary_key=True)
    chain: Mapped[str] = mapped_column(String(128))
    transaction_hash: Mapped[str] = mapped_column(String(129))


class Channel(Base):
    __tablename__ = "channels"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_channel_name: Mapped[str] = mapped_column(String(128))
    telegram_channel_id = mapped_column(BigInteger)
    is_premium: Mapped[bool] = mapped_column(Boolean)
    is_invest: Mapped[bool] = mapped_column(Boolean)
    is_trading: Mapped[bool] = mapped_column(Boolean)
    is_drops: Mapped[bool] = mapped_column(Boolean)
    invite_link: Mapped[str] = mapped_column(String(128))


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id = mapped_column(BigInteger, ForeignKey(User.telegram_id))
    tariff_id: Mapped[int] = mapped_column(Integer, ForeignKey(Tariff.id))
    duration_id: Mapped[int] = mapped_column(Integer, ForeignKey(Duration.id))
    txn_hash_id: Mapped[int] = mapped_column(Integer, ForeignKey(TxnHash.id))
    created_at: Mapped[datetime] = mapped_column(DATETIME, default=datetime.now(timezone.utc))
    price: Mapped[float] = mapped_column(Float)


class TariffChannel(Base):
    __tablename__ = "tariff_channel"

    id: Mapped[int] = mapped_column(primary_key=True)
    tariff_id: Mapped[int] = mapped_column(Integer, ForeignKey(Tariff.id))
    telegram_channel_id = mapped_column(BigInteger, ForeignKey(Channel.id))


class Subscription(Base):
    __tablename__ = "subscriptions"

    id: Mapped[int] = mapped_column(primary_key=True)
    telegram_id = mapped_column(BigInteger, ForeignKey(User.telegram_id))
    tariff_id: Mapped[int] = mapped_column(Integer, ForeignKey(Tariff.id))
    created_at: Mapped[datetime] = mapped_column(DATETIME, default=datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DATETIME, default=datetime.now(timezone.utc))
    start_at: Mapped[datetime.date] = mapped_column(DATE)
    end_at: Mapped[datetime.date] = mapped_column(DATE)
