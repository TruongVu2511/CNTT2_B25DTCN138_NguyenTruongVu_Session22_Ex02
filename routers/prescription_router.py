from fastapi import APIRouter, Depends, HTTPException, Header
from service import prescription_service
from security.jwt_utils import decode_access_token

router = APIRouter(prefix="/api/v1/prescriptions", tags=["Prescriptions"])

@router.post("")
def create_prescription(Authorization: str = Header(...)):
    try:
        scheme, token = Authorization.split()
        payload = decode_access_token(token)
        result, error = prescription_service.create_prescription(payload["role"])
        if error:
            raise HTTPException(status_code=403, detail=error)
        return result
    except Exception:
        raise HTTPException(status_code=401, detail="Unauthorized")

@router.get("/view")
def view_prescriptions(Authorization: str = Header(...)):
    try:
        scheme, token = Authorization.split()
        payload = decode_access_token(token)
        result, error = prescription_service.view_prescriptions(payload["role"])
        if error:
            raise HTTPException(status_code=403, detail=error)
        return result
    except Exception:
        raise HTTPException(status_code=401, detail="Unauthorized")
