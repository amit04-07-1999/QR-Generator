from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer, SquareModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
from pydantic import BaseModel
from io import BytesIO
from typing import Optional

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for simplicity in this demo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QRRequest(BaseModel):
    data: str
    color: Optional[str] = "black"
    bg_color: Optional[str] = "white"
    size: Optional[int] = 10
    border: Optional[int] = 4

from PIL import ImageColor

@app.post("/api/generate")
async def generate_qr(request: QRRequest):
    try:
        if not request.data:
            raise HTTPException(status_code=400, detail="Data is required")

        # Generate QR Code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L, # Reduced error correction for fewer dots
            box_size=request.size,
            border=request.border,
        )
        qr.add_data(request.data)
        qr.make(fit=True)

        # Convert colors from hex to RGB tuples
        try:
            fill_color = ImageColor.getrgb(request.color)
            back_color = ImageColor.getrgb(request.bg_color)
        except ValueError:
            # Fallback to defaults or simple strings if getrgb fails (rare for valid hex)
            fill_color = "black"
            back_color = "white"

        # Create image with styles using StyledPilImage
        # Using RoundedModuleDrawer for a modern look
        img = qr.make_image(
            image_factory=StyledPilImage,
            module_drawer=RoundedModuleDrawer(),
            color_mask=SolidFillColorMask(
                front_color=fill_color,
                back_color=back_color
            )
        )
        
        # Save to memory
        img_byte_arr = BytesIO()
        img.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        return Response(content=img_byte_arr.getvalue(), media_type="image/png")

    except Exception as e:
        print(f"Error generating QR: {e}") # Log error for debugging
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def health_check():
    return {"status": "ok"}

# Serve frontend for local development
import os
from fastapi.responses import HTMLResponse

@app.get("/")
async def read_root():
    # Construct path to public/index.html relative to this file
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    index_path = os.path.join(base_dir, "public", "index.html")
    
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            content = f.read()
        return HTMLResponse(content=content)
    return {"error": "index.html not found"}
