from app.celery_app import celery_app


@celery_app.task
def process_order(order_id: int):
    print(f"Processing order: {order_id}")

    return {
        "order_id": order_id,
        "status": "processed",
        "message": "Order processed successfully",
    }