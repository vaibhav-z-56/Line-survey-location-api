from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from data import GENERAL_LOCATIONS, USER_LOCATIONS

app = FastAPI(title="Line Survey Location POC API", version="1.0.0")

# Local development only. Restrict this to your app's dev origin if needed.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Line Survey Location POC API is running"}


@app.get("/api/locations")
def get_locations(x_demo_user_id: str | None = Header(default=None)):
    """
    No X-Demo-User-Id header: return the general location list.
    With X-Demo-User-Id: return the locations manually assigned to that demo user.
    This is a POC filter, NOT authentication or real authorization.
    """
    if not x_demo_user_id:
        return {
            "mode": "general",
            "demoUserId": None,
            "locations": GENERAL_LOCATIONS,
        }

    locations = USER_LOCATIONS.get(x_demo_user_id)
    if locations is None:
        raise HTTPException(status_code=404, detail="Unknown demo user ID")

    return {
        "mode": "user-scoped-demo",
        "demoUserId": x_demo_user_id,
        "locations": locations,
    }
