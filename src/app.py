"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    }
}

# Additional activities
activities.update({
    "Soccer Team": {
        "description": "Outdoor soccer practices and league matches",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 6:00 PM",
        "max_participants": 25,
        "participants": ["liam@mergington.edu", "noah@mergington.edu"]
    },
    "Basketball Club": {
        "description": "Pickup games, drills, and intramural tournaments",
        "schedule": "Wednesdays and Fridays, 4:00 PM - 6:00 PM",
        "max_participants": 20,
        "participants": ["ava@mergington.edu", "mia@mergington.edu"]
    },
    "Drama Club": {
        "description": "Theater workshops, rehearsals, and productions",
        "schedule": "Mondays and Thursdays, 3:30 PM - 5:30 PM",
        "max_participants": 30,
        "participants": ["isabella@mergington.edu", "sophia@mergington.edu"]
    },
    "Art Club": {
        "description": "Drawing, painting, and mixed-media projects",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["charlotte@mergington.edu", "amelia@mergington.edu"]
    },
    "Debate Team": {
        "description": "Competitive debate practice and tournaments",
        "schedule": "Tuesdays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["ethan@mergington.edu", "lucas@mergington.edu"]
    },
    "Science Club": {
        "description": "Hands-on experiments and science fair projects",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 18,
        "participants": ["zoe@mergington.edu", "lily@mergington.edu"]
    }
})

# Additional requested activities
activities.update({
    "Volleyball Team": {
        "description": "Indoor volleyball practices and competitive matches",
        "schedule": "Mondays and Wednesdays, 5:00 PM - 7:00 PM",
        "max_participants": 18,
        "participants": ["henry@mergington.edu", "grace@mergington.edu"]
    },
    "Swimming Club": {
        "description": "Swim training and local swim meets",
        "schedule": "Tuesdays and Fridays, 4:30 PM - 6:00 PM",
        "max_participants": 20,
        "participants": ["nina@mergington.edu", "alex@mergington.edu"]
    },
    "Photography Club": {
        "description": "Learn photography techniques and exhibit student work",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["emma@mergington.edu", "oliver@mergington.edu"]
    },
    "Music Ensemble": {
        "description": "Instrumental and vocal ensemble rehearsals and performances",
        "schedule": "Wednesdays, 4:00 PM - 6:00 PM",
        "max_participants": 25,
        "participants": ["sara@mergington.edu", "mason@mergington.edu"]
    },
    "Math Club": {
        "description": "Problem solving, math competitions, and enrichment",
        "schedule": "Fridays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["li@mergington.edu", "omar@mergington.edu"]
    },
    "Robotics Club": {
        "description": "Build and program robots for competitions",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 5:30 PM",
        "max_participants": 18,
        "participants": ["zoe@mergington.edu", "leo@mergington.edu"]
    },
    "Tennis Team": {
        "description": "Tennis training, matches, and tournaments",
        "schedule": "Mondays and Fridays, 4:00 PM - 6:00 PM",
        "max_participants": 16,
        "participants": ["james@mergington.edu", "sophia@mergington.edu"]
    },
    "Track and Field": {
        "description": "Running, jumping, and throwing events for track meets",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 22,
        "participants": ["ryan@mergington.edu", "sophia@mergington.edu"]
    },
    "Baseball Team": {
        "description": "Outdoor baseball practices and league games",
        "schedule": "Mondays and Thursdays, 4:00 PM - 6:00 PM",
        "max_participants": 24,
        "participants": ["jackson@mergington.edu", "tyler@mergington.edu"]
    },
    "Cross Country Team": {
        "description": "Distance running training and competitive races",
        "schedule": "Wednesdays and Saturdays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["hannah@mergington.edu", "claire@mergington.edu"]
    },
    "Dance Club": {
        "description": "Modern dance, hip-hop, and cultural dance performances",
        "schedule": "Mondays and Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["victoria@mergington.edu", "jade@mergington.edu"]
    },
    "Creative Writing Club": {
        "description": "Poetry, short stories, and literary discussions",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["madison@mergington.edu", "brooklyn@mergington.edu"]
    },
    "Model United Nations": {
        "description": "Debate world issues and represent countries at conferences",
        "schedule": "Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 18,
        "participants": ["ryan@mergington.edu", "jessica@mergington.edu"]
    },
    "Coding Hackathon Club": {
        "description": "Competitive coding challenges and hackathon preparation",
        "schedule": "Saturdays, 10:00 AM - 12:00 PM",
        "max_participants": 35,
        "participants": ["ryan@mergington.edu", "jessica@mergington.edu"]
    },
    "Badminton Club": {
        "description": "Badminton practice sessions and friendly tournaments",
        "schedule": "Tuesdays and Thursdays, 5:30 PM - 7:00 PM",
        "max_participants": 16,
        "participants": ["daniel@mergington.edu", "sophia@mergington.edu"]
    },
    "Golf Team": {
        "description": "Golf training and interscholastic competitions",
        "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["patrick@mergington.edu", "lucas@mergington.edu"]
    },
    "Sculpture Club": {
        "description": "3D art, sculpture techniques, and installation projects",
        "schedule": "Mondays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 14,
        "participants": ["maya@mergington.edu", "connor@mergington.edu"]
    },
    "Film Club": {
        "description": "Film production, editing, and screenings",
        "schedule": "Thursdays, 3:30 PM - 5:30 PM",
        "max_participants": 20,
        "participants": ["alex@mergington.edu", "jordan@mergington.edu"]
    },
    "Philosophy Club": {
        "description": "Explore philosophical ideas, ethics, and critical thinking",
        "schedule": "Mondays, 3:30 PM - 4:30 PM",
        "max_participants": 15,
        "participants": ["andrew@mergington.edu", "clara@mergington.edu"]
    },
    "Computer Science Club": {
        "description": "Advanced algorithms, data structures, and coding techniques",
        "schedule": "Saturdays, 2:00 PM - 4:00 PM",
        "max_participants": 25,
        "participants": ["michael@mergington.edu", "natalie@mergington.edu"]
    },
    "Dance Club": {
        "description": "Hip-hop, contemporary, and ballroom dance instruction",
        "schedule": "Mondays and Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 25,
        "participants": ["maya@mergington.edu", "jordan@mergington.edu"]
    },
    "Creative Writing Club": {
        "description": "Poetry, short stories, and literary discussions",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["sophia@mergington.edu", "alex@mergington.edu"]
    },
    "Model United Nations": {
        "description": "Diplomatic simulation and international affairs debate",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["sam@mergington.edu", "taylor@mergington.edu"]
    },
    "Philosophy Club": {
        "description": "Explore philosophical ideas and critical thinking",
        "schedule": "Fridays, 4:00 PM - 5:30 PM",
        "max_participants": 12,
        "participants": ["alice@mergington.edu", "brian@mergington.edu"]
    },
    "Badminton Club": {
        "description": "Badminton practice and friendly tournaments",
        "schedule": "Mondays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 16,
        "participants": ["victor@mergington.edu", "sophie@mergington.edu"]
    },
    "Golf Team": {
        "description": "Golf training and interscholastic competitions",
        "schedule": "Tuesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 14,
        "participants": ["lucas@mergington.edu", "hannah@mergington.edu"]
    },
    "Film Club": {
        "description": "Watch and discuss classic and contemporary films",
        "schedule": "Thursdays, 4:00 PM - 6:00 PM",
        "max_participants": 25,
        "participants": ["oscar@mergington.edu", "iris@mergington.edu"]
    },
    "Sculpture Studio": {
        "description": "3D art and sculpture techniques using various materials",
        "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["marco@mergington.edu", "luna@mergington.edu"]
    },
    "Economics Club": {
        "description": "Study economics, finance, and business concepts",
        "schedule": "Mondays, 3:30 PM - 5:00 PM",
        "max_participants": 18,
        "participants": ["adam@mergington.edu", "monica@mergington.edu"]
    },
    "Astronomy Club": {
        "description": "Stargazing, planetarium visits, and space exploration",
        "schedule": "Saturdays, 7:00 PM - 9:00 PM",
        "max_participants": 20,
        "participants": ["stella@mergington.edu", "leo@mergington.edu"]
    },
    "Cross Country Team": {
        "description": "Distance running training and competitive cross country races",
        "schedule": "Mondays and Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 22,
        "participants": ["andrew@mergington.edu", "julie@mergington.edu"]
    },
    "Wrestling Club": {
        "description": "Wrestling techniques, training, and tournament competition",
        "schedule": "Tuesdays and Thursdays, 4:30 PM - 6:00 PM",
        "max_participants": 20,
        "participants": ["tyler@mergington.edu", "katie@mergington.edu"]
    },
    "Jewelry Making Club": {
        "description": "Design and create beaded, metal, and wire jewelry",
        "schedule": "Mondays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 14,
        "participants": ["ruby@mergington.edu", "violet@mergington.edu"]
    },
    "Ceramics Studio": {
        "description": "Pottery, wheel-throwing, and clay sculpture techniques",
        "schedule": "Wednesdays and Thursdays, 3:30 PM - 5:30 PM",
        "max_participants": 16,
        "participants": ["clay@mergington.edu", "potter@mergington.edu"]
    },
    "Coding Club": {
        "description": "Advanced programming challenges and coding competitions",
        "schedule": "Mondays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 18,
        "participants": ["alan@mergington.edu", "grace@mergington.edu"]
    },
    "History Club": {
        "description": "Explore historical events, debates, and research projects",
        "schedule": "Tuesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 17,
        "participants": ["henry@mergington.edu", "victoria@mergington.edu"]
    },
    "Lacrosse Team": {
        "description": "Lacrosse training, drills, and interscholastic games",
        "schedule": "Mondays and Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 20,
        "participants": ["connor@mergington.edu", "sierra@mergington.edu"]
    },
    "Gymnastics Club": {
        "description": "Gymnastics training, flexibility, and acrobatics",
        "schedule": "Wednesdays and Saturdays, 4:00 PM - 5:30 PM",
        "max_participants": 18,
        "participants": ["alyssa@mergington.edu", "taylor@mergington.edu"]
    },
    "Graphic Design Club": {
        "description": "Digital design, illustration, and multimedia projects",
        "schedule": "Tuesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 16,
        "participants": ["noah@mergington.edu", "emma@mergington.edu"]
    },
    "Theater Arts Club": {
        "description": "Acting, improvisation, and stage performance techniques",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 24,
        "participants": ["camila@mergington.edu", "sebastian@mergington.edu"]
    },
    "Environmental Science Club": {
        "description": "Conservation, ecology, and sustainability projects",
        "schedule": "Wednesdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["noah@mergington.edu", "willow@mergington.edu"]
    },
    "Quiz Bowl Team": {
        "description": "Academic trivia competition across multiple subjects",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["quinn@mergington.edu", "julian@mergington.edu"]
    }
})


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="Student already signed up for this activity")

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}
