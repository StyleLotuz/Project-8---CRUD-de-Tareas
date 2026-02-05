from fastapi import APIRouter, HTTPException, status
from app.models import Task, TaskBase, TaskUpdate
from app.database import items as ITEMS


tareas = ITEMS
router = APIRouter(prefix="/tasks", tags=['Tasks'])

@router.post("/", response_model=Task)
async def create_task(new_data: TaskBase):
    new_id = max(t['id'] for t in tareas) + 1 if tareas else 0    
    new_item = {
        "id": new_id,
        "title": new_data.title,
        "description": new_data.description,
        "completed": new_data.completed
    }
    tareas.append(new_item)
    return new_item

@router.get("/", response_model=list[Task])
async def get_all_tasks():
    return tareas

@router.get("/{item_id}", response_model=Task)
async def get_item(item_id: int):
    for item in tareas:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Item no encontrado")

@router.put("/{item_id}", response_model=Task)
async def update_item(item_id: int, new_data: Task):
    for index,item in enumerate(tareas):
        if item['id'] == item_id:
            update_data = {
                "id": item_id,
                "title": new_data.title,
                "description": new_data.description,
                "completed": new_data.completed
            }
            tareas[index] = update_data
            return update_data
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado.")
    
@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):
    for item in tareas:
        if item["id"] == item_id:
            tareas.remove(item)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")


@router.patch("/{item_id}", response_model=Task)
async def partial_update(item_id: int, new_data: TaskUpdate):
    for item in tareas:
        if item["id"] == item_id:
            if new_data.title is not None:
                item["title"] = new_data.title
            if new_data.description is not None:
                item["description"] = new_data.description
            if new_data.completed is not None:
                item["completed"] = new_data.completed
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")

            