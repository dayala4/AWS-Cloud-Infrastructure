# AWS Cloud Infrastructure & Software Engineering

**An end-to-end cloud engineering project focused on serverless architecture, backend development, infrastructure automation, security, and operational reliability.**

> **Project Status:** Planning & Architecture  
> **Primary Focus:** AWS Cloud Engineering | Software Engineering | DevOps  
> **Application:** Cloud-Based Research Report Service

---

## 1. Project Overview

This project involves designing, developing, deploying, and maintaining a cloud-based application using Amazon Web Services (AWS).

The application will accept research requests through an API, process information using backend services, generate structured reports, and securely store the resulting data.

The project is intended to demonstrate practical engineering experience across the software development lifecycle, including requirements analysis, system architecture, backend implementation, cloud infrastructure, security, automation, testing, and production operations.

Rather than focusing exclusively on deploying cloud resources, the project emphasizes building a functional system in which software components and cloud infrastructure work together.



## 2. Engineering Objectives

The project is designed around five core engineering areas:

| Engineering Area | Objectives |
|---|---|
| Software Engineering | Modular architecture, backend development, API design, testing |
| Cloud Engineering | AWS architecture, serverless computing, storage, networking |
| DevOps | Terraform, Git, GitLab CI/CD, deployment automation |
| Cloud Security | IAM, least privilege, authentication, secure configuration |
| Operations | Monitoring, logging, troubleshooting, reliability, documentation |

## 3. Proposed System Architecture

The initial architecture will use the following AWS services:

| Component | Technology | Responsibility |
|---|---|---|
| API Layer | Amazon API Gateway | Receive and route application requests |
| Compute | AWS Lambda | Execute backend processing logic |
| Storage | Amazon S3 | Store generated research reports |
| Access Management | AWS IAM | Control service and resource permissions |
| Monitoring | Amazon CloudWatch | Collect logs, metrics, and operational information |

**Proposed request flow:**

1. A user submits a research report request.
2. API Gateway receives the request.
3. The API validates and forwards the request.
4. Lambda executes the application logic.
5. The application generates a structured report.
6. S3 stores the completed report.
7. An authorized user retrieves the report.

The architecture will evolve as implementation requirements, security considerations, and service limitations are evaluated.

## 4. Software Engineering

### Application Architecture
- Design modular application components with clearly defined responsibilities.
- Separate business logic from infrastructure-specific functionality.
- Establish consistent interfaces between application components.
- Minimize unnecessary dependencies.
- Design for maintainability and future expansion.

### Backend Development
- Implement backend processing logic.
- Design REST API endpoints and request/response formats.
- Validate input data and handle invalid requests.
- Implement structured error handling.
- Manage application configuration securely.

### Testing and Code Quality
- Write unit tests for application logic.
- Perform API and integration testing.
- Validate error handling and edge cases.
- Use version control to track changes.
- Document implementation decisions and known limitations.

## 5. AWS Cloud Engineering

### Serverless Architecture
- Develop AWS Lambda functions for backend processing.
- Configure execution roles and resource permissions.
- Evaluate execution time, memory allocation, and performance.
- Implement appropriate failure handling.

### Cloud Storage
- Configure Amazon S3 for report storage.
- Apply restrictive bucket access policies.
- Organize stored objects and report identifiers.
- Evaluate data retention, recovery, and protection requirements.

### API Infrastructure
- Configure Amazon API Gateway.
- Define endpoints, methods, and request formats.
- Implement request validation and authorization.
- Handle application errors and service responses.

### Identity and Access Management
- Apply least-privilege access principles.
- Create appropriately scoped IAM roles and policies.
- Separate application permissions from administrative access.
- Review resource access and security configurations.

## 6. Infrastructure as Code & DevOps

Infrastructure management will progressively move toward automated, repeatable deployment.

**Planned technologies:**

- **Terraform:** Define and manage AWS infrastructure as code.
- **Git:** Track source code and infrastructure changes.
- **GitLab:** Host repositories and manage CI/CD pipelines.
- **CI/CD:** Automate validation, builds, and deployments.

**Engineering goals:**
- Maintain version-controlled infrastructure definitions.
- Automate infrastructure provisioning and updates.
- Validate changes before deployment.
- Separate development and production configurations where appropriate.
- Document deployment procedures and recovery strategies.

## 7. Security & Reliability

Security and reliability will be considered throughout the development lifecycle.

### Security
- Least-privilege IAM permissions.
- Secure API authorization.
- Protected credentials and application configuration.
- Restricted access to stored reports.
- Input validation and error handling.
- Security-conscious logging.
- Review of infrastructure permissions and configurations.

### Reliability
- Application and infrastructure logging.
- Monitoring of execution failures.
- Error investigation and troubleshooting.
- Service performance evaluation.
- Recovery and data protection planning.
- Documented operational procedures.

## 8. Monitoring & Operational Support

The project will incorporate operational practices used to support deployed cloud applications.

Planned capabilities include:

- AWS CloudWatch logs and metrics.
- Application error monitoring.
- Identification of failed requests and executions.
- Performance and resource utilization analysis.
- Troubleshooting and root-cause investigation.
- Operational documentation and standard operating procedures.
- Maintenance and recovery planning.

## 9. Cost Management

Cost efficiency is a core architectural constraint.

Development will prioritize AWS services and configurations compatible with the available Free Plan and eligible account credits.

Before provisioning resources, service eligibility, pricing, usage limits, and potential charges will be evaluated.

The project will prioritize:
- Minimal resource allocation.
- Avoidance of unnecessary infrastructure.
- Appropriate resource cleanup.
- Cost-conscious architectural decisions.
- Verification of resource usage.

No paid upgrade or intentional out-of-pocket spending is planned.

## 10. Testing & Validation Strategy

Testing will cover individual components as well as the complete application.

| Test Category | What It Validates |
|---|---|
| Unit Testing | Individual application functions |
| API Testing | Requests, responses, and validation |
| Integration Testing | Communication between AWS services |
| Security Testing | Permissions and authorization |
| Failure Testing | Error handling and recovery |
| Deployment Testing | Infrastructure and application deployment |
| Data Testing | Report storage and retrieval |

Actual test results and identified issues will be documented during implementation.

## 11. Engineering Documentation

The repository will maintain:

- System architecture diagrams.
- Infrastructure diagrams.
- API documentation.
- Terraform configuration documentation.
- IAM and security decisions.
- Deployment instructions.
- Troubleshooting procedures.
- Testing results.
- Standard operating procedures.
- Technical decision records.

Significant engineering decisions will document the problem, alternatives considered, selected solution, reasoning, trade-offs, and cost implications.

## 12. Development Roadmap

| Phase | Deliverable | Status |
|---|---|---|
| 1 | Requirements gathering and architecture | In Progress |
| 2 | AWS account and security preparation | In Progress |
| 3 | Initial Lambda implementation | Planned |
| 4 | S3 storage integration | Planned |
| 5 | API Gateway integration | Planned |
| 6 | Authentication and authorization | Planned |
| 7 | Java application integration | Planned |
| 8 | Terraform infrastructure automation | Planned |
| 9 | GitLab CI/CD pipeline | Planned |
| 10 | Monitoring, testing, and troubleshooting | Planned |
| 11 | Documentation and final evaluation | Planned |

## 13. Skills Demonstrated

The completed project aims to demonstrate practical experience with:

**Software Engineering**
- Java and backend development.
- Object-oriented programming.
- API design and integration.
- Modular application architecture.
- Automated testing and debugging.

**Cloud Engineering**
- AWS Lambda.
- Amazon API Gateway.
- Amazon S3.
- AWS IAM.
- Amazon CloudWatch.
- Serverless application architecture.

**DevOps & Infrastructure**
- Terraform.
- Git and GitLab.
- CI/CD pipelines.
- Infrastructure as Code.
- Deployment automation.

**Security & Operations**
- Identity and access management.
- Least-privilege security.
- Application monitoring.
- Logging and troubleshooting.
- Reliability and recovery planning.

---

## Customer Requirements & Use Cases

### Target User

The intended user is an individual or application that requires a reliable service for generating, storing, and retrieving structured company research reports.

### Problem

Users need a consistent way to request research reports and access previously generated results without managing the underlying processing infrastructure or storage systems.

The service must provide a reliable interface for submitting requests, processing information, storing results, and retrieving reports securely.

### Primary Use Cases

| ID | Use Case | Expected Outcome |
|---|---|---|
| UC-01 | Submit a report request | The service accepts a valid company ticker. |
| UC-02 | Validate a request | Invalid or incomplete requests are rejected. |
| UC-03 | Process a request | Backend logic processes the submitted information. |
| UC-04 | Generate a report | The service produces a structured report. |
| UC-05 | Store a report | The completed report is saved in cloud storage. |
| UC-06 | Retrieve a report | An authorized user can access a previously generated report. |
| UC-07 | Handle failures | Errors are handled without exposing sensitive information. |
| UC-08 | Monitor activity | Application activity and failures can be investigated. |

### Acceptance Criteria

The project will be considered functionally successful when:

- Valid requests can be submitted through the API.
- Invalid requests are rejected with appropriate responses.
- Backend processing produces the expected report format.
- Reports are successfully stored in cloud storage.
- Authorized users can retrieve their reports.
- Unauthorized users cannot access another user's reports.
- Failures are logged and can be investigated.
- The application can be deployed using documented procedures.

### Engineering Constraints

- AWS Free Plan and eligible credits are the initial spending constraints.
- The architecture must avoid unnecessary infrastructure.
- Application components should be modular and maintainable.
- Security must be incorporated into the design.
- Deployment and configuration should become repeatable through automation.
- Existing Market Intelligence functionality must remain intact during integration.

## 14. Project Outcome

The intended outcome is a functional, documented, and maintainable cloud application that demonstrates the ability to:

- Translate requirements into technical solutions.
- Design and implement application architecture.
- Integrate software with cloud infrastructure.
- Automate infrastructure and deployment processes.
- Apply security and cost-management principles.
- Test, monitor, and troubleshoot deployed systems.
- Document technical decisions and operational procedures.

This project serves as a practical demonstration of software engineering and cloud engineering capabilities across the application lifecycle.