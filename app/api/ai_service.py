from fastapi import APIRouter, HTTPException, Path
import time
import datetime

from ai_model import ai_prediction_model
from api import db_manager
from model.EMIL import EMIL
from pymysql import MySQLError

# add to APIRouter
ai_service = APIRouter()

# Recommendation endpoint
@ai_service.get("/{user_id}/{count_recommendation}")
async def get_recommendation(user_id: str, count_recommendation: int = Path(..., ge=1)):
    # Create Emil object
    emil = EMIL()

    try:
        done_MLE = await db_manager.get_done_MLE(user_id)
        user_exist = done_MLE or await db_manager.check_user(user_id)
    except (MySQLError, OSError, KeyError, ValueError) as exc:
        raise HTTPException(status_code=503, detail="LRS database unavailable") from exc

    # Preferences are deferred; an empty list selects the model's default level 1.
    user_preference = []

    recommendation = ai_prediction_model.recommendation(done_MLE, user_preference)

    # If there are obj_ids in done_MLE list, get recommendation using AI model
    if done_MLE:
        emil.data.recommendation_reason = "Abgestimmt auf Ihre bisherige Auswahl schlage ich vor:"

    # If there is no obj_ids, check if the user_id exist in the LRS.
    elif user_exist:
        emil.data.recommendation_reason = "Aufgrund Ihrer aktuellen Einstellungen schlage ich Ihnen folgendes vor:"

    # If user doesn't exist, set error message
    elif not user_exist:
        emil.meta.error = "user_id not found or no user data"
        emil.data.recommendation_reason = "Ich schlage Ihnen folgende Inhalte vor:"
    # Set the number of recommendations in response body.
    filtered_recommendation = recommendation[:count_recommendation]
    emil.data.MLE_ref_id = filtered_recommendation
    print("recommendations:", emil.data.MLE_ref_id)
    # convert timestamp format
    timestamp = time.time()
    dt = datetime.datetime.fromtimestamp(timestamp)
    formatted_datetime = dt.strftime("%Y-%m-%dT%H:%M:%S.%f%z")
    emil.meta.transmitted_at = formatted_datetime

    return emil
