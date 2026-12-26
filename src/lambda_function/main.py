import json
import jwt

from src.security.jwt_validator import verify_supabase_token

def validate_request(request):
    if not isinstance(request, dict):
        return {
            "status": "error",
            "message": "Request body must be a JSON object"
        }

    return {
        "status": "success"
    }

def authorize_resource(resource_owner_id, authenticated_user_id):
    if not isinstance(authenticated_user_id, str) or not authenticated_user_id.strip():
        return False

    if not isinstance(resource_owner_id, str) or not resource_owner_id.strip():
        return False

    return resource_owner_id == authenticated_user_id

def get_report(report, authenticated_user_id):

    if not isinstance(report, dict):
        return {
            "status": "error",
            "message": "Report not found"
        }

    resource_owner_id = report.get("user_id")

    if not authorize_resource(resource_owner_id, authenticated_user_id):
        return {
            "status": "error",
            "message": "Access denied"
        }

    return {
        "status": "success",
        "report": report
    }

def generate_report(request, user_id):

    if not isinstance(user_id, str) or not user_id.strip():
        return {
        "status": "error",
        "message": "Authenticated user identity is required"
    }

    company_ticker = request.get("company_ticker")
    report_period = request.get("report_period")
    include_financials = request.get("include_financials", True)

    if not isinstance(include_financials, bool):
        return {
        "status": "error",
        "message": "include_financials must be a Boolean"
    }

    # Validate ticker type
    if not isinstance(company_ticker, str):
        return {
            "status": "error",
            "message": "Company ticker must be text"
        }

    # Normalize ticker
    company_ticker = company_ticker.strip().upper()

    # Validate ticker content
    if not company_ticker:
        return {
            "status": "error",
            "message": "Company ticker is required"
        }

    if not company_ticker.isalpha():
        return {
            "status": "error",
            "message": "Company ticker must contain only letters"
        }

    # Validate report period
    if not isinstance(report_period, int) or isinstance(report_period, bool):
        return {
            "status": "error",
            "message": "Report period must be a number"
        }

    if report_period <= 0:
        return {
            "status": "error",
            "message": "Report period must be greater than zero"
        }

    print("Starting research report generation...")

    print(
        f"Generating a {report_period}-day research report "
        f"for {company_ticker}."
    )

    return {
        "status": "success",
        "company_ticker": company_ticker,
        "report_period": report_period,
        "include_financials": include_financials,
        "user_id": user_id
    }



def lambda_handler(event, context):

    # Extract the authorization header.
    headers = event.get("headers") or {}

    authorization = headers.get("Authorization") or headers.get("authorization")

    if not authorization or not authorization.startswith("Bearer "):
        return {
            "statusCode": 401,
            "body": json.dumps({
                "status": "error",
                "message": "Authentication required"
            })
        }

    token = authorization.split(" ", 1)[1].strip()

    if not token:
        return {
            "statusCode": 401,
            "body": json.dumps({
                "status": "error",
                "message": "Authentication required"
            })
        }

    try:
        user_claims = verify_supabase_token(token)
        user_id = user_claims["sub"]
    except jwt.InvalidTokenError:
        return {
            "statusCode": 401,
            "body": json.dumps({
                "status": "error",
                "message": "Invalid or expired authentication token"
            })
        }
    except jwt.PyJWKClientError:
        return {
            "statusCode": 503,
            "body": json.dumps({
                "status": "error",
                "message": "Authentication service unavailable"
            })
        }


    request_body = event.get("body")

    if not request_body:
        return {
            "statusCode": 400,
            "body": json.dumps({
                "status": "error",
                "message": "Request body is required"
            })
        }

    if not isinstance(request_body, str):
        return {
            "statusCode": 400,
            "body": json.dumps({
                "status": "error",
                "message": "Request body must be text"
            })
        }

    if len(request_body.encode("utf-8")) > 10240:
        return {
            "statusCode": 413,
            "body": json.dumps({
                "status": "error",
                "message": "Request body exceeds 10 KB"
            })
        }


    try:
        request_data = json.loads(request_body)
    except json.JSONDecodeError:
        return {
            "statusCode": 400,
            "body": json.dumps({
                "status": "error",
                "message": "Invalid JSON format"
            })
        }

    validation_result = validate_request(request_data)

    if validation_result["status"] == "error":
        return {
            "statusCode": 400,
            "body": json.dumps(validation_result)
        }

    result = generate_report(request_data, user_id)

    if result["status"] == "success":
        status_code = 200
    else:
        status_code = 400

    return {
        "statusCode": status_code,
        "body": json.dumps(result)
    }



if __name__ == "__main__":
    service_name = "Cloud Research Report Service"
    print(service_name)

    json_request = """
    {
        "company_ticker": "MSFT",
        "report_period": 90,
        "include_financials": true
    }
    """

    request_data = json.loads(json_request)
    print(request_data)

    test_event = {
        "body": json.dumps(request_data)
    }

    response = lambda_handler(test_event, None)
    print(response)