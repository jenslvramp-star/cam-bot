import discord
import asyncio

import os
TOKEN = os.getenv("TOKEN")
CAM_OFF_CHANNEL_ID = 1475845968434958491

JOIN_GRACE = 15 * 60
CAM_OFF_GRACE = 20 * 60

intents = discord.Intents.all()
client = discord.Client(intents=intents)

async def move_if_no_cam(member, delay):
    await asyncio.sleep(delay)

    if member.voice and not member.voice.self_video:
        channel = member.guild.get_channel(CAM_OFF_CHANNEL_ID)
        await member.move_to(channel)

@client.event
async def on_voice_state_update(member, before, after):

    # joined VC
    if before.channel is None and after.channel is not None:
        asyncio.create_task(move_if_no_cam(member, JOIN_GRACE))

    # turned camera off
    if before.self_video and not after.self_video:
        asyncio.create_task(move_if_no_cam(member, CAM_OFF_GRACE))

client.run(TOKEN)