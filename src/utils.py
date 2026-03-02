
from pwdlib import PasswordHash
pwd_hash=PasswordHash.recommended()



def hash(password:str):

    return pwd_hash.hash(password=password)



def verify(plain_password,hashed_password):

    return pwd_hash.verify(plain_password,hashed_password)













