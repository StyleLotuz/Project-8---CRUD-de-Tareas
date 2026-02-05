from pydantic import BaseModel

class TaskBase(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False
    
class Task(TaskBase):
    id: int
    
class TaskUpdate(BaseModel):
    title: str | None
    description: str | None
    completed: bool | None