from pydantic import BaseModel
from typing import List, Optional

class Comment(BaseModel):
    comment_id: float
    text: str
    replies: Optional[List["Comment"]]=None

Comment.model_rebuild()

comments = Comment(
    comment_id = 1,
    text = " Comment 1",
    replies = [
        Comment(comment_id = 1.1, text= "reply to comment 1"),
        Comment(comment_id=1.2, text="mah lyfe ma rules", replies=[
            Comment(comment_id=1.21, text="Go sleep")
        ])
    ]
)

print(comments)