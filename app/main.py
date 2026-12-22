from fastapi import FastAPI, HTTPException
from database import get_db_connection

app = FastAPI(title="Containerized App")


@app.get("/")
def home():
    return {"message": "Welcome to my Containerized Application!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Check whether FastAPI can communicate with PostgreSQL
@app.get("/db-health")
def db_health():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                result = cur.fetchone()

        return {
            "database": "connected",
            "result": result[0]
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        ) from exc
