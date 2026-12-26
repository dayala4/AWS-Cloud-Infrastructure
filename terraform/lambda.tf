resource "aws_lambda_function" "research_report" {
  function_name = "cloud-research-report-service"

  role = aws_iam_role.lambda_execution_role.arn

  runtime       = "python3.13"
  handler       = "src.lambda_function.main.lambda_handler"
  architectures = ["x86_64"]

  filename         = "${path.module}/../build/cloud_research_lambda.zip"
  source_code_hash = filebase64sha256("${path.module}/../build/cloud_research_lambda.zip")

  timeout     = 10
  memory_size = 256

  depends_on = [
    aws_iam_role_policy.lambda_logging,
    aws_cloudwatch_log_group.lambda
  ]
}