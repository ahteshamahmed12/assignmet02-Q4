from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = {
    "Ali": {"pin_number": "1234", "bank_balance": 5000},
    "Ahmed": {"pin_number": "9999", "bank_balance": 3000},
    "Sara": {"pin_number": "1111", "bank_balance": 8000}
}


class AuthRequest(BaseModel):
    name: str
    pin_number: str

class TransferRequest(BaseModel):
    sender: str
    sender_pin: str
    recipients_name: str
    amount: int


@app.post("/authenticate")
def authenticate(data: AuthRequest):
    name = data.name
    pin = data.pin_number

    if name not in users:
        return {"message": "User not found"}

    if users[name]["pin_number"] != pin:
        return {"message": "Invalid PIN"}

    return {
        "message": "Login successful",
        "name": name,
        "bank_balance": users[name]["bank_balance"]
    }


@app.post("/bank-transfer")
def bank_transfer(data: TransferRequest):
    sender = data.sender
    sender_pin = data.sender_pin
    receiver = data.recipients_name
    amount = data.amount

    if sender not in users:
        return {"message": "Sender not found"}
    if users[sender]["pin_number"] != sender_pin:
        return {"message": "Invalid sender PIN"}

    if receiver not in users:
        return {"message": "Receiver not found"}

    if users[sender]["bank_balance"] < amount:
        return {"message": "Insufficient balance"}

    users[sender]["bank_balance"] -= amount
    users[receiver]["bank_balance"] += amount

    # Authenticate the receiver to show the updated balance
    return authenticate(AuthRequest(name=receiver, pin_number=users[receiver]["pin_number"]))
