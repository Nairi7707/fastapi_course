from fastapi import FastAPI
from contextlib import asynccontextmanager


from database import create_db, delete_db
from routers import router as task_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_db()
    print("База очищена")
    await create_db()
    print("База готова к работе")
    yield
    print("выключение")


app = FastAPI(lifespan=lifespan)
app.include_router(task_router)
