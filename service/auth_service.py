from sqlalchemy.orm import Session
from models.user_model import UserModel
from schemas.user_schema import UserRegisterSchema, UserLoginSchema
from security.bcrypt_utils import hash_password, verify_password
from security.jwt_utils import create_access_token

def register_user(db: Session, user_in: UserRegisterSchema):
    if db.query(UserModel).filter(UserModel.username == user_in.username).first():
        return None, "Username đã tồn tại"
    if user_in.role not in ["doctor", "pharmacist"]:
        return None, "Role không hợp lệ"

    user = UserModel(
        username=user_in.username,
        password_hash=hash_password(user_in.password),
        role=user_in.role,
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user, None

def login_user(db: Session, user_in: UserLoginSchema):
    user = db.query(UserModel).filter(UserModel.username == user_in.username).first()
    if not user or not user.is_active:
        return None, "Thông tin đăng nhập không chính xác"
    if not verify_password(user_in.password, user.password_hash):
        return None, "Thông tin đăng nhập không chính xác"

    token = create_access_token(user.username, user.role, expires_minutes=20)
    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": 1200
    }, None
