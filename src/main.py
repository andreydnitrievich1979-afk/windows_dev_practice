from fastapi import FastAPI

# Создаем экземпляр приложения
app = FastAPI()

@app.get("/")
def read_root():
    return {
        "status": "Success",
        "message": "Windows Environment is Ready!",
        "path": "Running from src/main.py"
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}