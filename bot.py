import a2s
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType

VK_TOKEN = "123"
GROUP_ID = 244225088
SERVER_IP = "46.174.50.120"
SERVER_PORT = 27015

vk_session = vk_api.VkApi(token=VK_TOKEN)
longpoll = VkBotLongPoll(vk_session, GROUP_ID)
vk = vk_session.get_api()

def get_server_info():
    address = (SERVER_IP, SERVER_PORT)
    try:
        info = a2s.info(address, timeout=3.0)
        players = a2s.players(address, timeout=3.0)
        
        player_list = "\n".join(
            [f"• {p.name} ({p.score} фрагов)" for p in players if p.name]
        ) or "Сейчас никого нет"

        return (
            f"🎮 {info.server_name}\n"
            f"🗺 Карта: {info.map_name}\n"
            f"👥 Онлайн: {info.player_count}/{info.max_players}\n"
            f"🔌 IP: {SERVER_IP}:{SERVER_PORT}\n\n"
            f"Игроки на сервере:\n{player_list}"
        )
    except Exception:
        return "❌ Сервер сейчас недоступен или не отвечает на запросы."

for event in longpoll.listen():
    if event.type == VkBotEventType.MESSAGE_NEW and event.from_chat:
        text = event.obj.message.get("text", "").lower().strip()
        if text in ["/online", "!online", "/server", "онлайн", "сервер"]:
            vk.messages.send(
                chat_id=event.chat_id,
                message=get_server_info(),
                random_id=0
            )
