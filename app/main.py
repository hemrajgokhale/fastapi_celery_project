from fastapi import FastAPI
from app.tasks.order_tasks import process_order

app = FastAPI(title="E-commerce Background Task System")


@app.get("/")
def home():
    return {"message": "FastAPI Celery application is running"}


@app.post("/orders/{order_id}")
def create_order(order_id: int):
    task = process_order.delay(order_id)

    return {
        "message": "Order processing started",
        "task_id": task.id,
        "order_id": order_id,
    }