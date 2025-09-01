from datetime import datetime, timedelta, timezone

from sqlalchemy.dialects.postgresql import ARRAY

from database.db import async_session
from database.models import User, Tariff, Duration, TxnHash, Payment, Channel, TariffChannel, Subscription

from sqlalchemy import select, update, func, null
from sqlalchemy.sql import text
from hashlib import md5


async def set_user(telegram_id: int, telegram_username: str, inviter_id: str) -> None:
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.telegram_id == telegram_id))
        if not user:
            referral_id = md5(str(telegram_id).encode('utf-8')).hexdigest()
            session.add(User(telegram_id=telegram_id,
                             telegram_username=telegram_username,
                             referral_id=referral_id,
                             inviter_id=inviter_id if inviter_id != "" else null()))
            await session.commit()


async def get_price(tariff_name_tech: str) -> float:
    async with async_session() as session:
        base_price = await session.scalar(select(Tariff.base_price).where(Tariff.tariff_name_tech == tariff_name_tech))
        return base_price


async def get_discount(duration: str) -> float:
    async with async_session() as session:
        return await session.scalar(select(Duration.discount).where(Duration.duration == duration))


async def get_tariff_name(tariff_name_tech: str) -> str:
    async with async_session() as session:
        return await session.scalar(select(Tariff.tariff_name).where(Tariff.tariff_name_tech == tariff_name_tech))


async def get_tariff_id(tariff_name_tech: str) -> int:
    async with async_session() as session:
        return await session.scalar(select(Tariff.id).where(Tariff.tariff_name_tech == tariff_name_tech))


async def get_days(duration: str) -> int:
    async with async_session() as session:
        return await session.scalar(select(Duration.days).where(Duration.duration == duration))


async def get_months(duration: str) -> int:
    async with async_session() as session:
        return await session.scalar(select(Duration.months).where(Duration.duration == duration))


async def add_txn_hash(txn_hash: str) -> int:
    async with async_session() as session:
        session.add(TxnHash(chain='PHOTO',
                            transaction_hash=txn_hash))
        await session.commit()
        return await session.scalar(select(TxnHash.id).where(TxnHash.transaction_hash == txn_hash))


async def get_channel_invite_link(tariff_id: int) -> ARRAY:
    async with async_session() as session:
        channel_name = await session.execute(select(Channel.telegram_channel_name).join(TariffChannel).where(
            TariffChannel.telegram_channel_id == Channel.id,
            TariffChannel.tariff_id == tariff_id).order_by(Channel.id))
        channel_name = channel_name.scalars().all()

        invite_link = await session.execute(select(Channel.invite_link).join(TariffChannel).where(
            TariffChannel.telegram_channel_id == Channel.id,
            TariffChannel.tariff_id == tariff_id).order_by(Channel.id))
        invite_link = invite_link.scalars().all()

        channels = []
        for i in range(len(channel_name)):
            channels.append({'channel_name': channel_name[i],
                             'invite_link': invite_link[i]})
        return channels


async def add_subscription(telegram_id: int, tariff_id: int, duration_days: int) -> None:
    async with async_session() as session:
        sub_id = await session.scalar(
            select(Subscription.id).where(Subscription.telegram_id == telegram_id,
                                          Subscription.tariff_id == tariff_id)
        )
        print(sub_id, telegram_id, tariff_id, duration_days)
        if sub_id is None:
            session.add(Subscription(telegram_id=telegram_id,
                                     tariff_id=tariff_id,
                                     start_at=datetime.now(timezone.utc),
                                     end_at=datetime.now(timezone.utc) + timedelta(days=duration_days)))
        else:
            end_at = await session.scalar(
                select(Subscription.end_at).where(Subscription.telegram_id == telegram_id,
                                                  Subscription.tariff_id == tariff_id)
            )
            await session.execute(update(Subscription).where(
                Subscription.telegram_id == telegram_id,
                Subscription.tariff_id == tariff_id
            ).values(end_at=end_at + timedelta(days=duration_days)))
            await session.execute(update(Subscription).where(
                Subscription.telegram_id == telegram_id,
                Subscription.tariff_id == tariff_id
            ).values(updated_at=datetime.now(timezone.utc)))
        await session.commit()


async def add_payment(telegram_id: int, tariff: str, duration: str, price: int, txn_id: int) -> None:
    async with async_session() as session:
        tariff_id = await session.scalar(select(Tariff.id).where(Tariff.tariff_name_tech == tariff))
        duration_id = await session.scalar(select(Duration.id).where(Duration.duration == duration))
        dur_days = await session.scalar(select(Duration.days).where(Duration.id == duration_id))
        start_at = datetime.now(timezone.utc)
        end_at = datetime.now(timezone.utc) + timedelta(days=dur_days)
        session.add(Payment(
            telegram_id=telegram_id,
            tariff_id=tariff_id,
            duration_id=duration_id,
            txn_hash_id=txn_id,
            price=price
        ))
        await session.commit()
        await add_subscription(telegram_id=telegram_id,
                               tariff_id=tariff_id,
                               duration_days=dur_days)


async def get_my_subscriptions(telegram_id: int) -> ARRAY:
    async with async_session() as session:
        subscription_name = await session.execute(select(Tariff.tariff_name).join(Subscription).where(
            Tariff.id == Subscription.tariff_id,
            Subscription.telegram_id == telegram_id
        ).order_by(Subscription.id))
        subscription_name = subscription_name.scalars().all()

        subscription_end_at = await session.execute(select(Subscription.end_at).where(
            Subscription.telegram_id == telegram_id
        ).order_by(Subscription.id))
        subscription_end_at = subscription_end_at.scalars().all()

        subscriptions = []
        for i in range(len(subscription_name)):
            if (subscription_end_at[i] >= datetime.now(timezone.utc).date()):
                subscriptions.append({'name': subscription_name[i],
                                      'end_at': subscription_end_at[i]})
        return subscriptions


async def get_referral_id(telegram_id: int) -> str:
    async with async_session() as session:
        return await session.scalar(select(User.referral_id).where(User.telegram_id == telegram_id))


async def get_referrals(referral_id: str) -> int:
    async with async_session() as session:
        return await session.scalar(
            select(func.count()).select_from(User).where(User.inviter_id == referral_id)
        )


async def get_referrals_revenue(referral_id: str) -> float:
    async with async_session() as session:
        return await session.scalar(
            select(func.coalesce(func.sum(Payment.price), 0)).join(User).where(
                User.telegram_id == Payment.telegram_id,
                User.inviter_id == referral_id
            )
        ) * await session.scalar(select(User.referral_percentage).where(User.referral_id == referral_id))


async def get_status_chat_join_request(telegram_id: int, telegram_channel_id: int) -> None:
    async with async_session() as session:
        result = await session.execute(
            text(
                "select * "
                "from subscriptions as s "
                "inner join tariff_channel as t on s.tariff_id = t.tariff_id "
                "where s.telegram_id = :telegram_id"
            ),
            {"telegram_id": telegram_id}
        )
        print(result.scalars().all())
