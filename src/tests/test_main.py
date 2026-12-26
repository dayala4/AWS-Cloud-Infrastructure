import json
import time
from urllib import request
import jwt

from types import SimpleNamespace
from cryptography.hazmat.primitives.asymmetric import ec
from src.security.jwt_validator import jwks_client
from src.lambda_function.main import (
    generate_report,
    lambda_handler,
    authorize_resource,
    get_report
)

def create_authenticated_event(request_body, monkeypatch):
    """Create an API event with a locally signed JWT."""

    private_key = ec.generate_private_key(ec.SECP256R1())

    payload = {
        "sub": "test-user-123",
        "iss": "https://gxakmtzvptbpyxsytpfg.supabase.co/auth/v1",
        "aud": "authenticated",
        "exp": int(time.time()) + 3600
    }

    token = jwt.encode(
        payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=private_key.public_key())
    )

    return {
        "headers": {
            "Authorization": f"Bearer {token}"
        },
        "body": json.dumps(request_body)
    }

def validate_request(request):
    if not isinstance(request, dict):
        return {
            "status": "error",
            "message": "Request must be a JSON object"
        }

    return {
        "status": "success"
    }
def test_lambda_handler_body_too_large(monkeypatch):
    event = create_authenticated_event({}, monkeypatch)
    event["body"] = "a" * 10241

    result = lambda_handler(event, None)

    assert result["statusCode"] == 413

    assert result["statusCode"] == 413
    assert "Request body exceeds 10 KB" in result["body"]

def test_generate_report_success():
    request = {
        "company_ticker": "MSFT",
        "report_period": 90,
        "user_id": "attacker-user-456"
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "success"
    assert result["company_ticker"] == "MSFT"
    assert result["user_id"] == "test-user-123"
    assert result["user_id"] != "attacker-user-456"
    assert result["report_period"] == 90


def test_generate_report_missing_user_id():
    request = {
        "company_ticker": "MSFT",
        "report_period": 90
    }

    result = generate_report(request, None)

    assert result["status"] == "error"
    assert result["message"] == "Authenticated user identity is required"


def test_generate_report_empty_user_id():
    request = {
        "company_ticker": "MSFT",
        "report_period": 90
    }

    result = generate_report(request, " ")

    assert result["status"] == "error"
    assert result["message"] == "Authenticated user identity is required"

def test_lambda_handler_invalid_period(monkeypatch):
    request = {
        "company_ticker": "MSFT",
        "report_period": -10
    }

    event = create_authenticated_event(request, monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Report period must be greater than zero"

def test_generate_report_ticker_with_numbers():
    request = {
        "company_ticker": "MSFT123",
        "report_period": 90
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Company ticker must contain only letters"

def test_generate_report_ticker_with_punctuation():
    request = {
        "company_ticker": "MS-FT",
        "report_period": 90
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Company ticker must contain only letters"

def test_generate_report_missing_ticker():
    request = {
        "company_ticker": "   ",
        "report_period": 90
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Company ticker is required"


def test_generate_report_invalid_period():
    request = {
        "company_ticker": "MSFT",
        "report_period": -10
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Report period must be greater than zero"

def test_lambda_handler_invalid_ticker(monkeypatch):
    request = {
        "company_ticker": "12345",
        "report_period": 90
    }

    event = create_authenticated_event(request, monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Company ticker must contain only letters"
def test_generate_report_period_not_number():
    request = {
        "company_ticker": "MSFT",
        "report_period": "ninety"
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Report period must be a number"

def test_generate_report_period_boolean():
    request = {
        "company_ticker": "MSFT",
        "report_period": True
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Report period must be a number"

def test_generate_report_missing_period():
    request = {
        "company_ticker": "MSFT"
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Report period must be a number"

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Report period must be a number"

def test_lambda_handler_missing_body(monkeypatch):
    event = create_authenticated_event({}, monkeypatch)
    event["body"] = None

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Request body is required"

def test_generate_report_ticker_not_text():
    request = {
        "company_ticker": 12345,
        "report_period": 90
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "Company ticker must be text"

def test_lambda_handler_invalid_json(monkeypatch):
    event = create_authenticated_event({}, monkeypatch)
    event["body"] = '{"company_ticker": "MSFT"'

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Invalid JSON format"

def test_lambda_handler_invalid_request_type(monkeypatch):
    event = create_authenticated_event(["MSFT", 90], monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Request body must be a JSON object"

def test_lambda_handler_string_request(monkeypatch):
    event = create_authenticated_event("MSFT", monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Request body must be a JSON object"

def test_lambda_handler_number_request(monkeypatch):
    event = create_authenticated_event(12345, monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Request body must be a JSON object"

def test_lambda_handler_boolean_request(monkeypatch):
    event = create_authenticated_event(True, monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Request body must be a JSON object"

def test_lambda_handler_null_request(monkeypatch):
    event = create_authenticated_event(None, monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 400

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Request body must be a JSON object"

def test_lambda_handler_success(monkeypatch):
    request = {
        "company_ticker": "AAPL",
        "report_period": 30
    }

    event = create_authenticated_event(request, monkeypatch)

    response = lambda_handler(event, None)

    assert response["statusCode"] == 200


def test_generate_report_invalid_include_financials():
    request = {
        "company_ticker": "MSFT",
        "report_period": 90,
        "include_financials": "yes"
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "error"
    assert result["message"] == "include_financials must be a Boolean"

def test_generate_report_include_financials_false():
    request = {
        "company_ticker": "MSFT",
        "report_period": 90,
        "include_financials": False
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "success"
    assert result["include_financials"] is False

def test_generate_report_include_financials_default():
    request = {
        "company_ticker": "MSFT",
        "report_period": 90
    }

    result = generate_report(request, "test-user-123")

    assert result["status"] == "success"
    assert result["include_financials"] is True

def test_lambda_handler_body_not_text(monkeypatch):
    event = create_authenticated_event({}, monkeypatch)
    event["body"] = 12345

    result = lambda_handler(event, None)

    assert result["statusCode"] == 400
    assert "Request body must be text" in result["body"]

def test_lambda_handler_missing_authorization():
    """Reject requests without an Authorization header."""

    event = {
        "body": json.dumps({
            "company_ticker": "MSFT",
            "report_period": 90
        })
    }

    response = lambda_handler(event, None)

    assert response["statusCode"] == 401

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Authentication required"

def test_lambda_handler_invalid_jwt(monkeypatch):
    event = create_authenticated_event({
        "company_ticker": "MSFT",
        "report_period": 90
    }, monkeypatch)

    event["headers"]["Authorization"] = "Bearer invalid.token.value"

    response = lambda_handler(event, None)

    assert response["statusCode"] == 401

    response_body = json.loads(response["body"])

    assert response_body["status"] == "error"
    assert response_body["message"] == "Invalid or expired authentication token"

def test_lambda_handler_expired_jwt(monkeypatch):
    private_key = ec.generate_private_key(ec.SECP256R1())

    payload = {
        "sub": "test-user-123",
        "iss": "https://gxakmtzvptbpyxsytpfg.supabase.co/auth/v1",
        "aud": "authenticated",
        "exp": int(time.time()) - 3600
    }

    token = jwt.encode(
        payload,
        private_key,
        algorithm="ES256",
        headers={"kid": "test-key-123"}
    )

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        lambda token: SimpleNamespace(key=private_key.public_key())
    )

    event = {
        "headers": {
            "Authorization": f"Bearer {token}"
        },
        "body": json.dumps({
            "company_ticker": "MSFT",
            "report_period": 90
        })
    }

    response = lambda_handler(event, None)

    assert response["statusCode"] == 401

    response_body = json.loads(response["body"])

    assert response_body["message"] == "Invalid or expired authentication token"

def test_lambda_handler_jwks_unavailable(monkeypatch):
    event = create_authenticated_event({
        "company_ticker": "MSFT",
        "report_period": 90
    }, monkeypatch)

    def fail_jwks_lookup(token):
        raise jwt.PyJWKClientError("JWKS unavailable")

    monkeypatch.setattr(
        jwks_client,
        "get_signing_key_from_jwt",
        fail_jwks_lookup
    )

    response = lambda_handler(event, None)

    assert response["statusCode"] == 503

    response_body = json.loads(response["body"])

    assert response_body["message"] == "Authentication service unavailable"

def test_authorize_resource_owner():
    result = authorize_resource(
        "user-123",
        "user-123"
    )

    assert result is True


def test_authorize_resource_different_user():
    result = authorize_resource(
        "user-123",
        "user-456"
    )

    assert result is False


def test_authorize_resource_missing_owner():
    result = authorize_resource(
        None,
        "user-123"
    )

    assert result is False

def test_get_report_authorized_user():
    report = {
        "report_id": "report-123",
        "company_ticker": "MSFT",
        "user_id": "user-123"
    }

    result = get_report(report, "user-123")

    assert result["status"] == "success"
    assert result["report"]["report_id"] == "report-123"


def test_get_report_unauthorized_user():
    report = {
        "report_id": "report-123",
        "company_ticker": "MSFT",
        "user_id": "user-123"
    }

    result = get_report(report, "user-456")

    assert result["status"] == "error"
    assert result["message"] == "Access denied"


def test_get_report_invalid_resource():
    result = get_report(None, "user-123")

    assert result["status"] == "error"
    assert result["message"] == "Report not found"

def test_get_report_missing_owner():
    report = {
        "report_id": "report-123",
        "company_ticker": "MSFT"
    }

    result = get_report(report, "user-123")

    assert result["status"] == "error"
    assert result["message"] == "Access denied"

def test_get_report_empty_authenticated_user():
    report = {
        "report_id": "report-123",
        "company_ticker": "MSFT",
        "user_id": "user-123"
    }

    result = get_report(report, " ")

    assert result["status"] == "error"
    assert result["message"] == "Access denied"