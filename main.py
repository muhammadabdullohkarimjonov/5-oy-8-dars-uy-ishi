from fastapi import FastAPI
import uvicorn
from fastapi.staticfiles import StaticFiles

from database import engine, Base, MEDIA_DIR

from routers.category_router import router as category_router
from routers.news_router import router as news_router

app = FastAPI()

app.mount(f'/{MEDIA_DIR}', StaticFiles(directory='media'), name='media')

async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup_event():
    await init_db()

app.include_router(category_router, tags=["Category"], prefix="/category")
app.include_router(news_router, tags=["News"], prefix='/news')

if __name__ == '__main__':
    uvicorn.run(app)