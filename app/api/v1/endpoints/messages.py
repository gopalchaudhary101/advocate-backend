from fastapi import APIRouter, Depends, HTTPException
from app.schemas.message_schema import MessageCreate, MessageResponse
from app.services.message_service import (
    send_message,
    get_my_messages,
    mark_message_read
)
from app.utils.jwt import get_current_user

router = APIRouter(prefix="/messages", tags=["Messages"])


# ======================================================
# SEND MESSAGE
# ======================================================
@router.post("/", response_model=dict)
def send_message_api(
    data: MessageCreate,
    current_user: dict = Depends(get_current_user)
):
    msg_id = send_message(
        sender_id=current_user["id"],
        receiver_id=data.receiver_id,
        content=data.content
    )
    return {"id": msg_id}


# ======================================================
# GET MY MESSAGES
# ======================================================
@router.get("/", response_model=list[MessageResponse])
def my_messages(current_user: dict = Depends(get_current_user)):
    msgs = get_my_messages(current_user["id"])
    return [
        MessageResponse(
            id=m["_id"],
            sender_id=m["sender_id"],
            receiver_id=m["receiver_id"],
            content=m["content"],
            is_read=m["is_read"],
            created_at=m["created_at"]
        )
        for m in msgs
    ]


# ======================================================
# MARK MESSAGE AS READ
# ======================================================
@router.patch("/{message_id}/read")
def read_message(
    message_id: str,
    current_user: dict = Depends(get_current_user)
):
    ok = mark_message_read(message_id, current_user["id"])
    if not ok:
        raise HTTPException(status_code=404, detail="Message not found")
    return {"success": True}
