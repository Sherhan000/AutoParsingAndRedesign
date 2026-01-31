from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
import json
import os
from WebApp.BackEnd.auth_api.auth_api_router import list_with_tokens

editor = APIRouter()
templates = Jinja2Templates(directory="WebApp/FrontEnd/templates")

@editor.get("/editor")
async def editor_index(request: Request, text: str = "New Clip", video_url: str = None):
    token = request.cookies.get("token")
    user_id = "guest"
    
    clips = {}
    history_path = "Data/clips_history.json"
    
    if os.path.exists(history_path):
        try:
            with open(history_path, "r", encoding="utf-8") as file:
                clips = json.load(file)
        except:
            clips = {}

    for x in list_with_tokens:
        if str(x["token"]) == str(token):
            user_id = str(x["user"].id)
            break

    if video_url:
        if user_id not in clips:
            clips[user_id] = []
        if video_url not in clips[user_id]:
            clips[user_id].append(video_url)
            try:
                os.makedirs("Data", exist_ok=True)
                with open(history_path, "w", encoding="utf-8") as file:
                    json.dump(clips, file, indent=4, ensure_all_ascii=False)
            except:
                pass

    return templates.TemplateResponse("editor.html", {
        "request": request, 
        "text": text, 
        "video_url": video_url
    })