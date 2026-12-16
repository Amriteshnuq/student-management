# AWS VPC Endpoints – Private AWS Service Connectivity

## 1. Overview

VPC Endpoints allow resources inside private subnets to communicate with supported AWS services without requiring internet access through a NAT Gateway.

In this project, VPC endpoints allow the Lambda function to access Secrets Manager, S3, CloudWatch Logs and SNS.

## 2. Create VPC Endpoints

Navigate to:

`AWS Console → VPC → Endpoints → Create Endpoint`

Create the following endpoints:

| AWS Service | Endpoint Type |
|---|---|
| Secrets Manager | Interface |
| S3 | Gateway |
| CloudWatch Logs | Interface |
| SNS | Interface |

## 3. Configure Interface Endpoints

For Secrets Manager, CloudWatch Logs and SNS:

1. Select `Student-Management-VPC`.
2. Select the required AWS service.
3. Choose Interface endpoint.
4. Select private subnets in both Availability Zones.
5. Enable Private DNS.
6. Attach the endpoint security group.

## 4. Configure Endpoint Security Group

Allow the following inbound rule:

| Type | Protocol | Port | Source |
|---|---|---|---|
| HTTPS | TCP | 443 | Student-Lambda-SG |

This allows Lambda to communicate with the interface endpoints.

## 5. Configure S3 Gateway Endpoint

1. Select Amazon S3.
2. Choose Gateway endpoint.
3. Select `Student-Management-VPC`.
4. Associate `Student-Private-RT`.
5. Create the endpoint.

The gateway endpoint adds the required S3 route to the selected route table.

## 6. Verify Configuration

Check:

`VPC → Endpoints`

Verify that all endpoints show:

`Available`

Also verify:
- Private DNS is enabled for interface endpoints.
- Correct security group is attached.
- S3 Gateway endpoint is associated with the private route table.
- Lambda execution role has the required IAM permissions.

## 7. Expected Result

Lambda can privately communicate with the required AWS services without a NAT Gateway.

**AWS Services:** Amazon VPC | VPC Endpoints | Lambda | S3 | Secrets Manager | CloudWatch | SNS
