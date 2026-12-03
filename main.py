
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
# import schemas
from models import Customer
from schemas import CustomerOut
from database import engine, get_db

app = FastAPI()


@app.get("/customers", response_model=list[CustomerOut])
def get_customers(db: Session = Depends(get_db)):
    customers = db.query(Customer).all()
    return customers


@app.get("/customers/{customer_id}", response_model=CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer
