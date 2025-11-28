from fastapi import FastAPI, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import uvicorn
from typing import List

from models import StudentProfile
from recommender import get_recommendations

app = FastAPI(title="Smart Career Path Recommender")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/recommend", response_class=HTMLResponse)
async def recommend(
    request: Request,
    name: str = Form(...),
    gpa: float = Form(...),
    skills: str = Form(...),
    interests: str = Form(...)
):
    # Parse inputs
    skill_list = [s.strip() for s in skills.split(",")]
    interest_list = [i.strip() for i in interests.split(",")]
    
    profile = StudentProfile(
        name=name,
        gpa=gpa,
        skills=skill_list,
        interests=interest_list,
        completed_courses=[]
    )
    
    # Get recommendations
    recommendations = get_recommendations(profile)
    
    return templates.TemplateResponse(
        "dashboard.html", 
        {
            "request": request, 
            "data": recommendations
        }
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
