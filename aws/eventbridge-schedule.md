# EventBridge – Automated Lambda Scheduling

## 1. Overview

Amazon EventBridge is used to automatically trigger the AWS Lambda function at scheduled intervals.

In this project, EventBridge triggers `Student-Daily-Report` once every day to generate student CSV reports.

## 2. Create EventBridge Schedule

Navigate to:

`AWS Console → Amazon EventBridge → Scheduler → Create Schedule`

Configuration:

| Setting | Value |
|---|---|
| Schedule name | Student-Daily-Report-Schedule |
| Schedule pattern | Recurring schedule |
| Schedule type | Rate-based |
| Rate | 1 day |
| Flexible time window | Off |
| Time zone | UTC |

## 3. Configure Target

Select:

`AWS Lambda → Student-Daily-Report`

Configure the execution role with permission to invoke the Lambda function:

`lambda:InvokeFunction`

## 4. Enable Schedule

- Review the configuration.
- Create the schedule.
- Ensure the schedule is enabled.

## 5. Verify Execution

Navigate to:

`Lambda → Student-Daily-Report → Monitor → CloudWatch Logs`

Check whether Lambda executes automatically.

Expected output:

```text
STEP 1: Lambda started
STEP 2: Credentials retrieved
STEP 3: RDS connected
STEP 4: Retrieved student records
STEP 5: Report uploaded
```

## 6. Expected Result

EventBridge automatically triggers the Lambda function every day, generating and uploading student reports to Amazon S3.

**AWS Services:** Amazon EventBridge | AWS Lambda | CloudWatch
