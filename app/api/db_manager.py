import os
import re
from urllib.parse import parse_qs, urlsplit

from api.db import fetch_all


async def _get_object_ids(user_id, verb=None):
    query = """
        SELECT JSON_UNQUOTE(JSON_EXTRACT(payload, '$.object.id'))
        FROM xapi_statement
        WHERE is_voided = 0
          AND BINARY JSON_UNQUOTE(JSON_EXTRACT(payload, '$.actor.account.name')) = BINARY %s
          AND BINARY JSON_UNQUOTE(JSON_EXTRACT(payload, '$.actor.account.homePage')) = BINARY %s
    """
    parameters = [
        user_id,
        os.getenv("LRS_ACTOR_HOMEPAGE", "http://myflexnet-dev.qualitus.net"),
    ]
    if verb:
        query += " AND BINARY verb_iri = BINARY %s"
        parameters.append(verb)
    query += " ORDER BY COALESCE(`timestamp`, stored), stored, statement_id"

    object_ids = {}
    for (url,) in await fetch_all(query, tuple(parameters)):
        values = extract_obj_id(url)
        if values:
            try:
                object_id = int(values[0])
            except ValueError:
                continue
            # Keep each object's latest occurrence in event order.
            object_ids.pop(object_id, None)
            object_ids[object_id] = None
    return list(object_ids)


async def get_done_MLE(user_id):
    return await _get_object_ids(user_id, "http://adlnet.gov/expapi/verbs/completed")


async def check_user(user_id):
    return await _get_object_ids(user_id)


def extract_obj_id(url):
    if not isinstance(url, str):
        return None
    try:
        parsed = urlsplit(url)
    except ValueError:
        return None
    # New ILIAS links append parameters to the path without a question mark.
    query = parsed.query or parsed.path.partition("&")[2]
    values = parse_qs(query).get("obj_id_lrs")
    if values and re.fullmatch(r"[0-9]+", values[0]):
        return values
    return None
