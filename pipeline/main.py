import datetime as dt
import os
from dotenv import load_dotenv

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/calendar"]

load_dotenv()
google_token = os.getenv("GOOGLE_API_TOKEN")
credentials = os.getenv("GOOGLE_API_KEY")

def get_event():
    creds = None

    if os.path.exists(google_token):
        creds = Credentials.from_authorized_user_file(google_token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

    else:
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
        creds = flow.run_local_server(port=0)

    with open(google_token, "w") as token:
        token.write(creds.to_json())

    try:
        service = build("calendar", "v3", credentials=creds)

        now = dt.datetime.now().isoformat() + "Z"

        event_result = service.events().list(calendarId="primary", timeMin=now, maxResults=10, singleEvents=True, orderBy="startTime").execute()
        events = event_result.get("items", [])

        if not events:
            print("Nenhum evento foi encontrado!")
            return

        for event in events:
            start = event["start"].get("dateTime", event["start"].get("date"))
            print(start, event["summary"])

    except HttpError as error:
        print("Ocorreu um erro", error)

def post_event():
    creds = None

    if os.path.exists(google_token):
        creds = Credentials.from_authorized_user_file(google_token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

    else:
        flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
        creds = flow.run_local_server(port=0)

    with open(google_token, "w") as token:
        token.write(creds.to_json())

    try:
        service = build("calendar", "v3", credentials=creds)

        event_body = {
            "summary": "Arnaldo",
            "location": "Rua Augusta",
            "description": "AUGUSTA",
            "colorId": 6,
            "start": {
                "dateTime": "2025-10-07T01:00:00+02:00",
                "timeZone": "Europe/Vienna"
            },
            "end": {
                "dateTime": "2025-10-07T02:00:00+02:00",
                "timeZone": "Europe/Vienna"
            },
            # "recurrence": [
            #     "RRULE:FREQ-DAILY:COUNT=3"
            # ],
            "attendees": [
                {"email": "jpferraz554@gmail.com"},
                {"email": "joao.fbezerra@sptech.school.com"}
            ]
        }

        event = service.events().insert(calendarId="primary", body=event_body).execute()

        print(f"Evento criado {event.get('htmlLink')}")
    except HttpError as error:
        print("Ocorreu um erro", error)
        
if __name__ == "__main__":
    post_event()
    get_event()
