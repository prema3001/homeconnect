from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import require_admin
from app.models import User
from app.schemas import UserOut

router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.get("/users", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    # TODO: return all users (add pagination later)
    raise NotImplementedError


@router.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    # TODO: 404 if not found, delete, commit
    # TODO: decide: can an admin delete themselves?
    raise NotImplementedError

# TODO (optional): endpoint for an admin to promote/demote a user's role
