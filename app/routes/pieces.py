from fastapi import APIRouter, Request, Depends, HTTPException
import requests
from app.auth import authorize_user

router = APIRouter(prefix="/pieces", tags=["pieces"], dependencies=[Depends(authorize_user)])

@router.api_route("/{full_path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"],)
async def catch_all(full_path: str, request: Request):
    url = "http://localhost:39300/" + full_path.replace("/pieces", "")
    body = await request.body()
    resp = requests.request(
        method=request.method,
        url=url,
        headers=dict(request.headers),
        params=dict(request.query_params),
        data=body
    )

    if resp.status_code != 200:
        raise HTTPException(status_code=400, detail="Failed to get pieces")
    return resp.json()
