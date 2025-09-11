from models import Base, Product
from config import engine, SessionLocal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]   
)

@app.get("/api/fastapi/products")
async def get_products():
    db = SessionLocal()
    products = db.query(Product).all()
    db.close()

    return [{"id": product.id, "name": product.name, "price": product.price} for product in products]


@app.get("/api/fastapi/health")
async def health_check():
    return {"status": "ok"}


@app.on_event("startup")
async def startup_event():
    db = SessionLocal()
    if not db.query(Product).first():
        db.add(Product(name="Orange", price=100))
        db.commit()
    db.close()