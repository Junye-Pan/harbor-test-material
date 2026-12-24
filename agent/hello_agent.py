"""An agent without a model. It speaks the Agent Client Protocol on its standard input and output,
understands one kind of instruction, `Create a file called NAME with "TEXT"`, and does that."""

import json
import re
import sys
import uuid
from pathlib import Path
from typing import Any

ASKED = re.compile(r'Create a file called (?P<name>[\w.-]+) with "(?P<text>[^"]*)"')
folders: dict[str, Path] = {}


def send(**message: Any) -> None:
    print(json.dumps({"jsonrpc": "2.0", **message}), flush=True)


def say(session: str, text: str) -> None:
    update = {
        "sessionUpdate": "agent_message_chunk",
        "content": {"type": "text", "text": text},
    }
    send(method="session/update", params={"sessionId": session, "update": update})


def answer(method: str, asked: dict[str, Any]) -> dict[str, Any]:
    if method == "initialize":
        return {"protocolVersion": 1, "agentCapabilities": {}, "authMethods": []}
    if method == "session/new":
        session = uuid.uuid4().hex
        folders[session] = Path(asked["cwd"])
        return {"sessionId": session}
    if method == "session/prompt":
        session = asked["sessionId"]
        prompt = "\n".join(part.get("text", "") for part in asked["prompt"])
        if (found := ASKED.search(prompt)) is None:
            say(session, "I only know how to create a file with a text.")
        else:
            (folders[session] / found["name"]).write_text(found["text"] + "\n")
            say(session, f"I have created {found['name']}.")
        return {"stopReason": "end_turn"}
    raise LookupError(method)


for line in sys.stdin:
    message = json.loads(line)
    if "method" not in message or "id" not in message:
        continue  # An answer, or something that wants none.
    try:
        send(id=message["id"], result=answer(message["method"], message.get("params") or {}))
    except LookupError as unknown:
        send(id=message["id"], error={"code": -32601, "message": f"Unknown: {unknown}"})
