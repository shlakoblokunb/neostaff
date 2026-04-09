from fastapi import FastAPI
from app.routes import employee, events, timeoff

app = FastAPI()

app.include_router(employee.router)
app.include_router(events.router)
app.include_router(timeoff.router)

@app.get("/")
def root():
    return {"status": "HR backend running"}