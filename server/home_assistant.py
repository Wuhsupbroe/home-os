import os
import httpx

HA_URL = os.getenv("HA_URL", "http://homeassistant.local:8123")
HA_TOKEN = os.getenv("HA_TOKEN", "")

HEADERS = {
    "Authorization": f"Bearer {HA_TOKEN}",
    "Content-Type": "application/json",
}

async def toggle_light(entity_id: str):
    async with httpx.AsyncClient() as client:
        try:
            await client.post(
                f"{HA_URL}/api/services/light/toggle",
                headers=HEADERS,
                json={"entity_id": entity_id}
            )
            return True
        except Exception as e:
            print(f"Failed to toggle HA light: {e}")
            return False

async def trigger_scene(scene_id: str):
    async with httpx.AsyncClient() as client:
        try:
            await client.post(
                f"{HA_URL}/api/services/scene/turn_on",
                headers=HEADERS,
                json={"entity_id": scene_id}
            )
            return True
        except Exception:
            return False

async def get_state(entity_id: str):
    async with httpx.AsyncClient() as client:
        try:
            res = await client.get(
                f"{HA_URL}/api/states/{entity_id}",
                headers=HEADERS
            )
            if res.status_code == 200:
                return res.json().get("state")
            return None
        except Exception:
            return None
