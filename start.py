#!/usr/bin/env python3
# start_guild_ME.py — Direct call to app.py's create_four_accounts (no HTTP)

import asyncio
import os
import sys

# Make sure we run from app.py's directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import app  # noqa: E402


async def main():
    region = os.environ.get("REGION", "ME").upper()
    clan_id = os.environ.get("CLAN_ID", "3108383621")
    count = int(os.environ.get("COUNT", "4"))

    print(f"[*] Launching {count} JXE bots | region={region} | guild={clan_id}")
    accounts = await app.create_four_accounts(region, clan_id, count, "JXE")
    print(f"[*] Done. {len(accounts)} accounts created/launched.")

    # Keep the event loop alive so bot workers (asyncio tasks) keep running
    print("[*] Bot workers are running. Press Ctrl+C to stop.")
    try:
        while True:
            await asyncio.sleep(3600)
    except asyncio.CancelledError:
        pass


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[*] Stopped.")