"""ForgeNarrationProtocol — content generation from stack outputs."""

from uagents import Context, Protocol

from models.requests import NarrationRequest
from models.responses import NarrationResponse
from utils.narration_engine import NarrationEngine

narration_proto = Protocol(name="ForgeNarrationProtocol", version="1.0.0")


@narration_proto.on_message(model=NarrationRequest, replies=NarrationResponse)
async def handle_narration(ctx: Context, sender: str, msg: NarrationRequest) -> None:
    ctx.logger.info(f"Narration from {sender}: {msg.title[:60]}...")
    engine = NarrationEngine(storage=ctx.storage)
    response = engine.narrate(msg)
    await ctx.send(sender, response)