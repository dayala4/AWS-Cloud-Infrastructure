# AWS Cloud Infrastructure & Software Engineering

A serverless cloud engineering portfolio project demonstrating backend development, AWS infrastructure automation, authentication, security, monitoring, and automated testing.

**Application:** Cloud Research Report Service
**Primary Technologies:** AWS, Python, Terraform, GitHub Actions, Supabase JWT, Java

---

## 1. Project Overview

This project demonstrates the design and implementation of a secure, serverless backend infrastructure intended to complement an existing Market Intelligence Java application.

The AWS backend provides a separate API-processing layer while Supabase remains responsible for authentication and user identity in the existing application.

The project focuses on:

- Serverless application architecture.
- Secure API request processing.
- Supabase JWT authentication and authorization foundations.
- AWS IAM and least-privilege permissions.
- Infrastructure as Code using Terraform.
- CloudWatch logging and monitoring.
- Automated testing and GitHub Actions CI.
- Cost-conscious cloud engineering.

The infrastructure and application code are developed and validated locally. AWS resources have not been deployed.

## 2. Architecture

### System Architecture

```mermaid
flowchart TD
    A["Market Intelligence Java Application"]
    B["Supabase Authentication"]
    C["Supabase Access Token"]
    D["Amazon API Gateway"]
    E["AWS Lambda"]
    F["Supabase JWKS Endpoint"]
    G["IAM Execution Role"]
    H["Amazon CloudWatch"]
    I["Amazon SNS"]

    A --> B
    B --> C
    A -->|"Authorization: Bearer JWT"| D
    D --> E
    E -->|"Verify JWT signature and claims"| F
    G --> E
    E --> H
    D --> H
    H --> I
```

### Request Flow

1. A user authenticates through the existing Market Intelligence application using Supabase.
2. The Java application obtains the user's Supabase access token.
3. The application sends a request to the backend with an Authorization Bearer token.
4. API Gateway receives the HTTP request and forwards it to Lambda.
5. Lambda validates the Supabase JWT using the public JWKS endpoint.
6. The backend verifies the token signature and required claims.
7. The authenticated user identity is obtained from the verified JWT subject (`sub`).
8. Lambda validates the request and executes the backend processing logic.
9. CloudWatch provides logging and monitoring for the infrastructure.

### Architecture Decisions

The project deliberately avoids unnecessary infrastructure and duplication of existing application responsibilities.

- **Authentication:** Supabase remains the identity provider.
- **Token verification:** AWS Lambda independently validates Supabase-issued JWTs.
- **Authorization:** The verified JWT subject is the trusted user identity. Client-supplied user IDs are not trusted.
- **API design:** The existing request flow is used without introducing an unnecessary report-retrieval endpoint or additional API call.
- **Data persistence:** Supabase remains responsible for the existing application's user data. This project does not introduce a duplicate database or report-storage system.
- **Cloud infrastructure:** AWS provides a separate processing and security layer.
- **Cost:** Infrastructure is developed and validated locally without requiring a paid AWS deployment.

## 3. Technology Stack

| Category | Technology | Purpose |
|---|---|---|
| Cloud Platform | Amazon Web Services | Cloud infrastructure |
| API | Amazon API Gateway HTTP API | HTTP request routing |
| Compute | AWS Lambda | Serverless backend processing |
| Identity | Supabase Auth | Existing application authentication |
| Security | JWT / JWKS / ES256 | Token verification |
| Access Control | AWS IAM | Service permissions |
| Monitoring | Amazon CloudWatch | Logs, metrics, and alarms |
| Notifications | Amazon SNS | Alarm notification configuration |
| Infrastructure as Code | Terraform | Infrastructure definitions |
| Backend | Python 3.13 | Lambda application runtime |
| Testing | pytest | Automated application testing |
| CI | GitHub Actions | Automated validation |
| Security Scanning | Gitleaks | Exposed-secret detection |
| Integration | Java | Existing application integration |

## 4. Backend Development

The backend is implemented in Python and designed to run as an AWS Lambda function.

### Request Processing

The application includes:

- HTTP request handling.
- Authorization header extraction.
- Bearer token validation.
- JSON request parsing.
- Request body size validation.
- Input validation.
- Structured success and error responses.
- Authenticated user identity handling.

### Request Validation

The research request supports:

| Field | Validation |
|---|---|
| `company_ticker` | Must be a non-empty alphabetic string |
| `report_period` | Must be a positive integer |
| `include_financials` | Must be a boolean |

Additional validation includes:

- Required request body.
- Valid JSON.
- Expected request object structure.
- Maximum request body size of 10 KB.
- Required authenticated user identity.

Invalid requests are rejected with appropriate HTTP error responses.

## 5. Authentication and Security

### Supabase JWT Verification

Supabase remains the authentication provider for Market Intelligence.

The Python backend verifies access tokens independently rather than introducing another authentication system.

Implemented security checks include:

- JWT signature verification using Supabase's public JWKS endpoint.
- ES256 asymmetric signature validation.
- Issuer validation.
- Audience validation.
- Expiration validation.
- Required subject claim validation.
- Bearer token authentication.
- Handling of invalid and expired tokens.
- Handling of authentication service availability failures.

The authenticated user ID is extracted from the verified JWT subject (`sub`).

### Authorization Foundations

The backend includes user identity and resource ownership checks.

Authorization decisions should rely on authenticated identity and trusted resource ownership information, rather than user IDs supplied by clients.

### AWS IAM

Terraform defines a dedicated Lambda execution role.

Security configuration includes:

- Restricted Lambda service trust policy.
- Source-account condition in the role trust policy.
- Scoped CloudWatch logging permissions.
- No broad administrative permissions for the Lambda execution role.
- Separation of application identity verification from AWS service permissions.

The execution role is designed around least-privilege access.

## 6. AWS Infrastructure

Infrastructure is defined using Terraform.

### Amazon API Gateway

The HTTP API configuration includes:

- HTTP API definition.
- Lambda proxy integration.
- `POST /reports` route.
- Default stage configuration.
- Lambda invocation permissions.
- Request throttling.
- Structured access logging.

Configured throttling:

| Setting | Value |
|---|---:|
| Rate limit | 5 requests per second |
| Burst limit | 10 requests |

Lambda performs Supabase JWT verification. API Gateway does not introduce a separate authentication provider.

### AWS Lambda

The Lambda configuration defines:

- Python 3.13 runtime.
- Dedicated IAM execution role.
- Application handler.
- 256 MB memory allocation.
- 10-second execution timeout.
- Deployment package configuration.

### Amazon CloudWatch

CloudWatch infrastructure includes:

- Lambda log group.
- API Gateway access log group.
- Seven-day log retention.
- Lambda error metric alarm.
- API Gateway 5xx error alarm.

### Amazon SNS

Terraform defines an SNS topic connected to the CloudWatch alarm actions.

No email or phone-number subscriptions are configured.

## 7. Infrastructure as Code

Terraform is used to define the AWS infrastructure in version-controlled configuration files.

Current infrastructure files:

```text
terraform/
├── .terraform.lock.hcl
├── providers.tf
├── api_gateway.tf
├── iam.tf
└── lambda.tf
```

Terraform is used to:

- Define AWS infrastructure resources.
- Configure IAM roles and policies.
- Define API Gateway integrations.
- Configure Lambda execution.
- Define monitoring and alert resources.
- Validate infrastructure configuration.
- Maintain consistent provider dependencies.

Infrastructure formatting and validation are performed locally and through GitHub Actions.

**Deployment status:** Terraform configuration has been validated locally. AWS resources have not been provisioned.

## 8. CI/CD and Automation

### GitHub Actions

The repository includes an automated GitHub Actions workflow:

```text
.github/
└── workflows/
    └── ci.yml
```

The workflow is configured to run on pushes and pull requests targeting the `master` and `main` branches.

### Automated Pipeline

The workflow performs the following steps:

1. Checks out the repository.
2. Scans for exposed secrets using Gitleaks.
3. Sets up Python 3.13.
4. Installs application dependencies.
5. Runs automated Python tests.
6. Sets up Terraform.
7. Checks Terraform formatting.
8. Initializes Terraform without configuring an AWS backend.
9. Validates Terraform configuration.

### CI Security

The workflow uses restricted repository permissions:

```yaml
permissions:
  contents: read
```

This follows the principle of granting automation only the permissions it needs.

### Deployment Scope

The current workflow provides Continuous Integration (CI), including automated testing, security scanning, and infrastructure validation.

Automatic AWS deployment is intentionally excluded to avoid unnecessary cloud spending.

## 9. Testing and Validation

The Python backend includes automated tests covering application behavior, authentication, and error handling.

### Test Coverage

| Area | Test Scenarios |
|---|---|
| Request validation | Missing and invalid request fields |
| Ticker validation | Empty and invalid ticker values |
| Period validation | Invalid and non-positive periods |
| Authentication | Missing and invalid tokens |
| JWT verification | Invalid signatures and expired tokens |
| JWT claims | Incorrect issuer, audience, and missing subject |
| Authentication failures | JWKS service unavailable |
| Authorization | User identity and ownership checks |
| HTTP handling | Success and error responses |

### Latest Local Verification

| Validation | Result |
|---|---|
| Python automated tests | 44 passed |
| Terraform formatting check | Passed |
| Terraform validation | Passed |
| Local Java–Python authentication integration | Successful |

Run the Python tests:

```powershell
python -m pytest -v
```

Check Terraform formatting:

```powershell
terraform -chdir=terraform fmt -check -recursive
```

Validate Terraform:

```powershell
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate
```

These checks validate application code and infrastructure configuration locally. They do not verify a live AWS deployment.

## 10. Java–Python Integration

The existing Market Intelligence Java application was used to verify the authentication integration.

### Verified Flow

1. The user authenticates through Supabase in the Java application.
2. Java obtains the active Supabase access token.
3. Java sends the token through an HTTP Authorization Bearer header.
4. A local Python HTTP server receives the request.
5. Python verifies the JWT using Supabase's public signing keys.
6. The authenticated Supabase user ID is returned to Java.

### Integration Result

- HTTP response: `200 OK`
- Authentication: Successful
- Authenticated user identity: Matched the logged-in Java application's Supabase user ID.

This integration was verified locally using an actual Supabase access token.

AWS deployment and production API integration have not been performed.

## 11. Repository Structure

```text
AWS-Cloud-Infrastructure/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── src/
│   ├── lambda_function/
│   │   └── main.py
│   │
│   ├── security/
│   │   └── jwt_validator.py
│   │
│   └── tests/
│       ├── test_jwt_validator.py
│       └── test_main.py
│
├── terraform/
│   ├── .terraform.lock.hcl
│   ├── providers.tf
│   ├── api_gateway.tf
│   ├── iam.tf
│   └── lambda.tf
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 12. Engineering Principles

The project emphasizes several practical engineering principles:

- **Least privilege:** AWS permissions are restricted to the required service operations.
- **Separation of responsibilities:** Supabase handles identity while AWS provides backend processing infrastructure.
- **Security by design:** Authentication and request validation are performed before processing.
- **Infrastructure as Code:** Cloud infrastructure is defined using Terraform.
- **Automated quality checks:** GitHub Actions validates application code and infrastructure changes.
- **Cost awareness:** Infrastructure is designed and validated without requiring paid AWS deployment.
- **Maintainability:** Application logic, security validation, testing, and infrastructure are separated into distinct components.
- **Simplicity:** Avoid unnecessary endpoints, databases, services, and application changes.

## 13. Current Project Status

| Component | Status |
|---|---|
| Python backend implementation | Complete |
| Request validation | Complete |
| Supabase JWT verification | Complete |
| Authorization foundations | Complete |
| Automated Python tests | Complete — 44 passing |
| Local Java–Python integration | Verified |
| Terraform infrastructure definitions | Complete |
| IAM least-privilege configuration | Implemented |
| API Gateway configuration | Implemented |
| CloudWatch logging and alarms | Configured in Terraform |
| SNS alarm topic | Configured in Terraform |
| GitHub Actions CI workflow | Implemented |
| Local Terraform formatting and validation | Passed |
| GitHub Actions execution | Passed |
| Lambda deployment artifact | Built and uploaded by CI |
| AWS deployment | Intentionally not performed |

## 14. Skills Demonstrated

**Cloud Engineering**
- AWS Lambda
- Amazon API Gateway
- AWS IAM
- Amazon CloudWatch
- Amazon SNS
- Serverless architecture

**Software Engineering**
- Python
- Java integration
- HTTP APIs
- JSON request processing
- Error handling
- Modular application design

**Security**
- JWT authentication
- JWKS public-key verification
- ES256 signature validation
- Authorization and resource ownership
- IAM least privilege
- Gitleaks secret scanning

**DevOps and Automation**
- Terraform
- Infrastructure as Code
- Git and GitHub
- GitHub Actions
- Continuous Integration
- Automated testing
- Infrastructure validation

## 15. Project Outcome

This project demonstrates the development of a security-focused serverless backend and its supporting cloud infrastructure definitions.

It brings together backend engineering, authentication, cloud architecture, infrastructure automation, automated testing, and operational monitoring.

The implementation has been tested and validated locally, including a successful Java–Python Supabase authentication integration.

The project is maintained as a cost-conscious engineering portfolio. Live AWS deployment is outside its current scope.

---

**Project:** AWS Cloud Infrastructure & Software Engineering
**Application:** Cloud Research Report Service
**Primary Focus:** Cloud Engineering | Backend Security | Infrastructure as Code | DevOps