from fastapi import FastAPI, Request
import logging
import uvicorn

from server.slack.assistant import slack_app

logger = logging.getLogger(__name__)
app = FastAPI()

@app.post("/events/slack")
async def slack_endpoint(req: Request):
    return await slack_app.handle(req)

if __name__ == "__main__":
    uvicorn.run("server.main:app", host="0.0.0.0", port=2024)
