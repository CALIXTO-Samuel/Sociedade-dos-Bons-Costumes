from fastapi import FastAPI

app = FastAPI(
    title="A Sociedade dos Bons Costumes API",
    version="0.1.0",
    description="API inicial do mundo de Ashbourne.",
)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ashbourne-api"}


@app.get("/", tags=["system"])
def root() -> dict[str, str]:
    return {
        "name": "A Sociedade dos Bons Costumes",
        "stage": "foundation",
        "docs": "/docs",
    }
