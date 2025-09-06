import os
import sys
import types
from pathlib import Path

# Ensure src package is importable
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

# Stub external dependencies to import assistant_server without installing them

# fastapi
fastapi_stub = types.ModuleType("fastapi")

class FastAPI:  # pragma: no cover - placeholder
    def __init__(self, *args, **kwargs):
        pass

    def post(self, *args, **kwargs):  # pragma: no cover - placeholder
        def decorator(func):
            return func
        return decorator

fastapi_stub.FastAPI = FastAPI
fastapi_stub.Request = object
sys.modules["fastapi"] = fastapi_stub

# slack_sdk
slack_sdk_stub = types.ModuleType("slack_sdk")
slack_sdk_web_stub = types.ModuleType("slack_sdk.web")
slack_sdk_web_async_stub = types.ModuleType("slack_sdk.web.async_client")

class AsyncWebClient:  # pragma: no cover - placeholder
    pass

slack_sdk_web_async_stub.AsyncWebClient = AsyncWebClient
slack_sdk_web_stub.async_client = slack_sdk_web_async_stub
slack_sdk_stub.web = slack_sdk_web_stub
sys.modules["slack_sdk"] = slack_sdk_stub
sys.modules["slack_sdk.web"] = slack_sdk_web_stub
sys.modules["slack_sdk.web.async_client"] = slack_sdk_web_async_stub

slack_sdk_errors_stub = types.ModuleType("slack_sdk.errors")

class SlackApiError(Exception):  # pragma: no cover - placeholder
    def __init__(self, response):
        self.response = response

slack_sdk_errors_stub.SlackApiError = SlackApiError
sys.modules["slack_sdk.errors"] = slack_sdk_errors_stub

# slack_bolt
slack_bolt_adapter_stub = types.ModuleType("slack_bolt.adapter.fastapi.async_handler")

class AsyncSlackRequestHandler:  # pragma: no cover - placeholder
    def __init__(self, app):
        self.app = app

    async def handle(self, req):  # pragma: no cover - placeholder
        pass

slack_bolt_adapter_stub.AsyncSlackRequestHandler = AsyncSlackRequestHandler
sys.modules["slack_bolt.adapter.fastapi.async_handler"] = slack_bolt_adapter_stub

slack_bolt_async_app_stub = types.ModuleType("slack_bolt.async_app")

class AsyncApp:  # pragma: no cover - placeholder
    def __init__(self, *args, **kwargs):
        pass

    def use(self, *args, **kwargs):  # pragma: no cover - placeholder
        pass

    def event(self, *args, **kwargs):  # pragma: no cover - placeholder
        def decorator(func):
            return func
        return decorator

class AsyncAssistant:  # pragma: no cover - placeholder
    def thread_started(self, func):
        return func

    def user_message(self, func):
        return func

class AsyncSay:  # pragma: no cover - placeholder
    pass

class AsyncGetThreadContext:  # pragma: no cover - placeholder
    pass

class AsyncSetSuggestedPrompts:  # pragma: no cover - placeholder
    pass

class AsyncSetStatus:  # pragma: no cover - placeholder
    pass

class AsyncBoltContext:  # pragma: no cover - placeholder
    channel_id: str
    thread_ts: str

slack_bolt_async_app_stub.AsyncApp = AsyncApp
slack_bolt_async_app_stub.AsyncAssistant = AsyncAssistant
slack_bolt_async_app_stub.AsyncSay = AsyncSay
slack_bolt_async_app_stub.AsyncGetThreadContext = AsyncGetThreadContext
slack_bolt_async_app_stub.AsyncSetSuggestedPrompts = AsyncSetSuggestedPrompts
slack_bolt_async_app_stub.AsyncSetStatus = AsyncSetStatus
slack_bolt_async_app_stub.AsyncBoltContext = AsyncBoltContext
sys.modules["slack_bolt.async_app"] = slack_bolt_async_app_stub

# uvicorn
uvicorn_stub = types.ModuleType("uvicorn")

def run(*args, **kwargs):  # pragma: no cover - placeholder
    pass

uvicorn_stub.run = run
sys.modules["uvicorn"] = uvicorn_stub

# Environment variables expected by config
os.environ.setdefault("SLACK_BOT_TOKEN", "x")
os.environ.setdefault("SLACK_SIGNING_SECRET", "x")
