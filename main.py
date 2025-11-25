from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Database
users = {
    "Shahzain": {"pin": 1111, "balance": 5000},
    "Shagufta": {"pin": 2222, "balance": 8000},
    "Shakeel": {"pin": 3333, "balance": 10000}
}


# MODELS
class AuthModel(BaseModel):
    name: str
    pin_number: int


class TransferModel(BaseModel):
    sender_name: str
    sender_pin: int
    recipients_name: str
    amount: int


class ReceiverAuth(BaseModel):
    name: str
    pin_number: int


# ROUTES
@app.post("/authenticate")
def authenticate(data: AuthModel):
    if data.name in users and users[data.name]["pin"] == data.pin_number:
        return {
            "status": "success",
            "message": f"Welcome {data.name}",
            "balance": users[data.name]["balance"]
        }
    return {"status": "error", "message": "Invalid name or PIN"}


@app.post("/bank-transfer")
def bank_transfer(data: TransferModel):

    # Validate Sender
    if data.sender_name not in users or users[data.sender_name]["pin"] != data.sender_pin:
        return {"status": "error", "message": "Sender authentication failed"}

    # Validate Receiver
    if data.recipients_name not in users:
        return {"status": "error", "message": "Recipient does not exist"}

    # Check Balance
    if users[data.sender_name]["balance"] < data.amount:
        return {"status": "error", "message": "Insufficient balance"}

    # Transfer
    users[data.sender_name]["balance"] -= data.amount
    users[data.recipients_name]["balance"] += data.amount

    return {
        "status": "success",
        "message": f"Transferred {data.amount} from {data.sender_name} to {data.recipients_name}",
        "sender_balance": users[data.sender_name]["balance"],
        "receiver_balance": users[data.recipients_name]["balance"]
    }


@app.post("/authenticate-receiver")
def authenticate_receiver(data: ReceiverAuth):
    if data.name in users and users[data.name]["pin"] == data.pin_number:
        return {
            "status": "success",
            "message": f"Receiver authenticated: {data.name}",
            "updated_balance": users[data.name]["balance"]
        }
    return {"status": "error", "message": "Invalid receiver credentials"}
