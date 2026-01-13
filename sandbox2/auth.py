from authx import AuthX, AuthXConfig
from datetime import timedelta
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

config = AuthXConfig()
config.JWT_SECRET_KEY = 'SECRET_KEY'
config.JWT_ACCESS_COOKIE_NAME = 'TOKEN'
config.JWT_TOKEN_LOCATION = ['cookies']

config.JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=60)
security = AuthX(config=config)

sender = ''
password = ''

def send_create(email, code):
    server = smtplib.SMTP('smtp.gmail.com', 587, timeout=10)
    server.starttls()
    server.login(sender, password)
    server.login(sender, password)
    msg = MIMEText(f'Ваш код для входа\n{code}')
    msg['Subject'] = 'Код для входа'
    server.sendmail(sender, email, msg.as_string())
    server.quit()
    


def send_update(email, code, created_at):
    server = smtplib.SMTP('smtp.gmail.com', 587, timeout=10)
    server.starttls()
    server.login(sender, password)
    seconds_now = (datetime.now().time().hour * 60 * 60) + (datetime.now().time().minute * 60) + datetime.now().time().second
    if seconds_now - int(created_at) >= 30:
        msg = MIMEText(f'Ваш код для входа\n{code}')
        msg['Subject'] = 'Код для входа'
        server.sendmail(sender, email, msg.as_string())
        server.quit()
        return True
    server.quit()
    return False
