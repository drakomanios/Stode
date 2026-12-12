def main() -> None:
    import uvicorn

    uvicorn.run("parallel_and_distributed.api:app", host="127.0.0.1", port=8000)
