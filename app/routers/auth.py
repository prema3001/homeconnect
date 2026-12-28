from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import Token, UserCreate, UserOut
from app.security import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(data: UserCreate, db: Session = Depends(get_db)):
    # TODO 1: check if the email already exists -> 400/409
    # TODO 2: create User with hash_password(data.password), role="user"
    # TODO 3: add, commit, refresh, return the user
    raise NotImplementedError


@router.post("/login", response_model=Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # form.username holds the email
    # TODO 1: find user by email
    # TODO 2: verify password
    # TODO 3: on failure return the SAME generic 401 message whether the
    #         email or the password was wrong (don't reveal which)
    # TODO 4: return Token(access_token=create_access_token(user.id, user.role))
    # TODO 5: add rate limiting to this endpoint (slowapi)
    raise NotImplementedError
