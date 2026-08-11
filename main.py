from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Sales API is running"}

@app.get("/sales")
def sales(months: int = 12):

    data = [
        {
            "ItemCode": "A001",
            "InvoiceDate": "2026-08-01",
            "Quantity": 10
        },
        {
            "ItemCode": "A001",
            "InvoiceDate": "2026-08-02",
            "Quantity": 14
        },
        {
            "ItemCode": "A002",
            "InvoiceDate": "2026-08-03",
            "Quantity": 7
        },
        {
            "ItemCode": "A002",
            "InvoiceDate": "2026-08-04",
            "Quantity": 11
        }
    ]

    return {
        "months_requested": months,
        "sales": data
    }
