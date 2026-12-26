resource "aws_apigatewayv2_api" "research_api" {
  name          = "cloud-research-report-api"
  protocol_type = "HTTP"
}

resource "aws_apigatewayv2_integration" "lambda" {
  api_id = aws_apigatewayv2_api.research_api.id

  integration_type       = "AWS_PROXY"
  integration_uri        = aws_lambda_function.research_report.invoke_arn
  payload_format_version = "2.0"
}

resource "aws_apigatewayv2_route" "research_report" {
  api_id = aws_apigatewayv2_api.research_api.id

  route_key = "POST /reports"
  target    = "integrations/${aws_apigatewayv2_integration.lambda.id}"
}

resource "aws_apigatewayv2_stage" "default" {
  api_id = aws_apigatewayv2_api.research_api.id

  name        = "$default"
  auto_deploy = true

  access_log_settings {
    destination_arn = aws_cloudwatch_log_group.api_gateway_access.arn

    format = jsonencode({
      requestId      = "$context.requestId"
      requestTime    = "$context.requestTime"
      sourceIp       = "$context.identity.sourceIp"
      httpMethod     = "$context.httpMethod"
      routeKey       = "$context.routeKey"
      status         = "$context.status"
      responseLength = "$context.responseLength"
    })
  }

  default_route_settings {
    throttling_burst_limit = 10
    throttling_rate_limit  = 5
  }
}

resource "aws_lambda_permission" "api_gateway" {
  statement_id  = "AllowApiGatewayInvoke"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.research_report.function_name
  principal     = "apigateway.amazonaws.com"

  source_arn = "${aws_apigatewayv2_api.research_api.execution_arn}/*/POST/reports"
}

resource "aws_cloudwatch_log_group" "api_gateway_access" {
  name              = "/aws/apigateway/cloud-research-report-api"
  retention_in_days = 7

  tags = {
    Project = "AWS-Cloud-Infrastructure"
  }
}