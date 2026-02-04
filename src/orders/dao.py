from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select
from datetime import datetime

class OrderDAO:

    async def create_order(self, session: AsyncSession, user_id: int, items: list):
        total_amount = 0

        for item in items:
            product = await session.execute(
                select(Product).where(Product.id == item.product_id)
            )
            product = product.scalar_one()
            total_amount += product.price * item.quantity

        order = Order(
            user_id=user_id,
            total_amount=total_amount,
            created_at=datetime.utcnow()
        )

        session.add(order)
        await session.flush()  # get order.id

        for item in items:
            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                quantity=item.quantity
            )
            session.add(order_item)

        await session.commit()
        return order
