from fastapi import FastAPI, HTTPException, Response, Depends,Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from email_validator import validate_email, EmailNotValidError
from database import Session, create_db, engine
from sqlalchemy import select, or_, update
from model import User, verification_codes
from auth import security, config, send_create, send_update
from passlib.hash import pbkdf2_sha256
from datetime import datetime, timedelta
import random
import uvicorn 


app = FastAPI()

origins = [
    "http://127.0.0.1:5500", 
    "http://localhost:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class Auth(BaseModel):
    user_id: int
    email: str


class Verify(BaseModel):
    user_id: int
    code: str
    
    
create_db()



@app.post('/register')
def register(usercreate: UserCreate):
    try:
        emailinfo = validate_email(usercreate.email)
        with Session() as s:
            res = s.execute(select(User.email).where(User.email == usercreate.email)).scalars().all()
            if res:
                raise HTTPException(status_code=400, detail='Email уже зарегистрирован')
            if len(usercreate.password) < 6:
                raise HTTPException(status_code=400, detail="Пароль должен быть не менее 6 символов")
        
            user = User(name=usercreate.name, email=usercreate.email, password_hash=pbkdf2_sha256.hash(usercreate.password))
            s.add(user)
            s.commit()
        
            return {"message": "Вы успешно зарегистрировались"}
    except EmailNotValidError:
        raise HTTPException(status_code=400, detail="Невалидный email")


@app.post('/login')
def login(userlogin: UserLogin):
    with Session() as s:
        res = s.execute(select(User).where(or_(User.email == userlogin.username, User.name == userlogin.username))).scalars().all()
        if not res:
            raise HTTPException(status_code=401, detail='Пользователь не найден')
        if pbkdf2_sha256.verify(userlogin.password, res[0].password_hash):
            token = security.create_access_token(uid=str(res[0].id))
            return {'access_token': token, 'message': 'Вы вошли в аккаунт'}
        raise HTTPException(status_code=401, detail='Неверный пароль')


def get_current_user(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Требуется авторизация")
    token = authorization[7:]
    try:
        payload = jwt.decode(token, config.JWT_SECRET_KEY, algorithms=[config.JWT_ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Недействительный или просроченный токен")

from fastapi import Header

def get_current_user(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Требуется авторизация")
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Неверный формат токена")
    
    token = authorization[7:]  # убираем "Bearer "
    
    try:
        payload = security.decode_access_token(token)
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Недействительный или просроченный токен")

@app.post('/api/auth/2fa/send-code')
def send_code(auth: Auth):
    with Session() as s:
        user = s.execute(select(verification_codes).where(verification_codes.user_id == auth.user_id)).scalars().all()
        code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        if not user:
            s.add(verification_codes(user_id=auth.user_id, code=code))
            s.commit()
            send_create(auth.email, code)
        else:
            if send_update(auth.email, code, user[0].created_at):
                user[0].code = code
                user[0].used = 0
                user[0].created_at = (datetime.now().time().hour * 60 * 60) + (datetime.now().time().minute * 60) + datetime.now().time().second
                user[0].expires_at = datetime.now() + timedelta(minutes=10)
                s.commit()
            else:
                return {'message': 'Код можно запрашивать не чаще, чем раз в 30 секунд'}
        return {'message': 'Код отправлен вам на почту'}


@app.post('/api/auth/2fa/verify')
def verify_code(verify: Verify, response: Response):
    with Session() as s:
        user = s.execute(select(verification_codes).where(verification_codes.user_id == verify.user_id)).scalars().all()
        if datetime.now() < user[0].expires_at:
            if user[0].used == 5:
                raise HTTPException(status_code=403, detail='Превышено количество попыток')
            if verify.code != user[0].code:
                user[0].used += 1
                s.commit()
                raise HTTPException(status_code=400, detail='Неверный код')
            token = security.create_access_token(uid=str(verify.user_id))
            response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)
            return {'access_token': token, 'message': 'Вы вошли в аккаунт'}
        else:
            raise HTTPException(status_code=400, detail='Код истёк')


@app.post('/logout')
def logout(response: Response):
    response.delete_cookie(config.JWT_ACCESS_COOKIE_NAME)
    return {'message': "Вы вышли из аккаунта"}


@app.get('/profile')
def get_profile(payload = Depends(get_current_user)):
    with Session() as s:
        user = s.execute(select(User).where(User.id == int(payload.sub))).scalars().first()
        if not user:
            raise HTTPException(status_code=404, detail="Пользователь не найден")
        return {'email': user.email, 'name': user.name}
    

if __name__ == '__main__':
    uvicorn.run('main:app', host='0.0.0.0', port=8000)