# main.py
import socket
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def root():
    return {
        "service": "weather",
        "hostname": socket.gethostname(),
        "student": "Nedorezov"  
    }

@app.get("/health")
def health():
    return {"status": "ok"}