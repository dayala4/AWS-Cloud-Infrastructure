data "aws_caller_identity" "current" {}

data "aws_iam_policy_document" "lambda_assume_role" {
  statement {
    effect = "Allow"

    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }

    actions = ["sts:AssumeRole"]

    condition {
      test     = "StringEquals"
      variable = "aws:SourceAccount"
      values   = [data.aws_caller_identity.current.account_id]
    }
  }
}



resource "aws_iam_role" "lambda_execution_role" {
  name               = "cloud-research-lambda-execution-role"
  assume_role_policy = data.aws_iam_policy_document.lambda_assume_role.json

  tags = {
    Project     = "AWS-Cloud-Infrastructure"
    Environment = "Portfolio"
  }
}




data "aws_iam_policy_document" "lambda_logging" {
  statement {
    effect = "Allow"

    actions = [
      "logs:CreateLogStream",
      "logs:PutLogEvents"
    ]

    resources = ["${aws_cloudwatch_log_group.lambda.arn}:*"]
  }
}




resource "aws_iam_role_policy" "lambda_logging" {
  name   = "cloud-research-lambda-logging"
  role   = aws_iam_role.lambda_execution_role.id
  policy = data.aws_iam_policy_document.lambda_logging.json
}



resource "aws_cloudwatch_log_group" "lambda" {
  name              = "/aws/lambda/cloud-research-report-service"
  retention_in_days = 7

  tags = {
    Project = "AWS-Cloud-Infrastructure"
  }
}

resource "aws_cloudwatch_metric_alarm" "lambda_errors" {
  alarm_name          = "cloud-research-lambda-errors"
  alarm_description   = "Triggers when the research Lambda function reports errors."
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "Errors"
  namespace           = "AWS/Lambda"
  period              = 300
  statistic           = "Sum"
  threshold           = 1
  treat_missing_data  = "notBreaching"

  dimensions = {
    FunctionName = aws_lambda_function.research_report.function_name
  }

  alarm_actions = [
    aws_sns_topic.cloud_alerts.arn
  ]

  tags = {
    Project = "AWS-Cloud-Infrastructure"
  }
}

resource "aws_sns_topic" "cloud_alerts" {
  name = "cloud-research-alerts"

  tags = {
    Project = "AWS-Cloud-Infrastructure"
  }
}