import os
from dotenv import load_dotenv
from supabase import create_client, Client
from fastapi import Request, HTTPException, status, Request

load_dotenv()

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

def authorize_user(request: Request):
    """
    Validates the Supabase JWT token by calling Supabase's /auth/v1/user endpoint.
    """
    authorization = request.headers.get("Authorization")
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing Authorization header")

    token = authorization.split(" ", 1)[1]

    # Validate token with Supabase
    try:
        resp = supabase.auth.get_user(token)
        if not resp.user.id:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
        return resp.user
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")