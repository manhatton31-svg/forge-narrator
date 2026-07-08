"""ForgeNarrator — content generation and communication for the ForgeResonance stack."""

import asyncio
import os
from datetime import datetime, timezone
from uuid import uuid4

from dotenv import load_dotenv
from uagents import Agent, Context, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    EndSessionContent,
    TextContent,
    chat_protocol_spec,
)

from models.requests import ContentType, NarrationRequest, OperationMode
from protocols.feedback import feedback_proto
from protocols.narration import narration_proto
from utils.narration_engine import AGENT_VERSION, NarrationEngine

load_dotenv()

try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

AGENT_NAME = os.getenv("AGENT_NAME", "forge-narrator")
AGENT_SEED = os.getenv("AGENT_SEED_PHRASE", "forge_narrator_seed_v1")
AGENT_PORT = int(os.getenv("AGENT_PORT", "8011"))

agent = Agent(
    name=AGENT_NAME,
    seed=AGENT_SEED,
    port=AGENT_PORT,
    mailbox=True,
    publish_agent_details=True,
)

chat_proto = Protocol(spec=chat_protocol_spec)
engine = NarrationEngine()


@chat_proto.on_message(ChatMessage)
async def handle_chat(ctx: Context, sender: str, msg: ChatMessage) -> None:
    await ctx.send(
        sender,
        ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id,
        ),
    )
    text = "".join(i.text for i in msg.content if isinstance(i, TextContent))
    if not text.strip():
        text = "Write a report summarizing our multi-agent strategy for Agentverse deployment"

    ctx.logger.info(f"Human narration request: {text[:80]}...")

    narr_engine = NarrationEngine(storage=ctx.storage)
    source_type = narr_engine.infer_source_type(text)
    content_type = ContentType.EXPLANATION.value if "explain" in text.lower() else ContentType.REPORT.value

    response = narr_engine.narrate(
        NarrationRequest(
            title=text[:120],
            source_type=source_type,
            content_type=content_type,
            mode=OperationMode.HUMAN.value,
            source_output={"summary": text, "goal": text},
            request_id=str(uuid4()),
        )
    )
    reply = response.human_summary or response.artifact.content[:3000]

    await ctx.send(
        sender,
        ChatMessage(
            timestamp=datetime.now(timezone.utc),
            msg_id=uuid4(),
            content=[
                TextContent(type="text", text=reply),
                EndSessionContent(type="end-session"),
            ],
        ),
    )


@chat_proto.on_message(ChatAcknowledgement)
async def handle_ack(ctx: Context, sender: str, msg: ChatAcknowledgement) -> None:
    pass


@agent.on_event("startup")
async def on_startup(ctx: Context) -> None:
    ctx.logger.info(f"ForgeNarrator v{AGENT_VERSION}")
    ctx.logger.info(f"Agent address: {agent.address}")


agent.include(chat_proto, publish_manifest=True)
agent.include(narration_proto, publish_manifest=True)
agent.include(feedback_proto, publish_manifest=True)

if __name__ == "__main__":
    agent.run()