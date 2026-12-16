# AWS VPC – Network Infrastructure Configuration

## 1. Overview

Amazon VPC provides an isolated network environment for deploying the Student Management Application.

The project uses public and private subnets to separate application access, database resources and Lambda execution.

## 2. Create VPC

Navigate to:

`AWS Console → VPC → Your VPCs → Create VPC`

Configuration:

| Setting | Value |
|---|---|
| Name | Student-Management-VPC |
| IPv4 CIDR | Your selected VPC CIDR |
| Region | ap-south-1 |

## 3. Create Subnets

Create the following subnets:

| Subnet | Availability Zone | Type |
|---|---|---|
| PUBLIC-SUBNET-1A | ap-south-1a | Public |
| PUBLIC-SUBNET-1B | ap-south-1b | Public |
| PRIVATE-SUBNET-1A | ap-south-1a | Private |
| PRIVATE-SUBNET-1B | ap-south-1b | Private |

Assign non-overlapping CIDR blocks from your VPC CIDR.

## 4. Create Internet Gateway

Navigate to:

`VPC → Internet Gateways → Create Internet Gateway`

Name:

`Student-IGW`

Attach it to:

`Student-Management-VPC`

## 5. Configure Route Tables

### Public Route Table

Name: `Student-Public-RT`

Add route:

| Destination | Target |
|---|---|
| VPC CIDR | local |
| 0.0.0.0/0 | Student-IGW |

Associate with `PUBLIC-SUBNET-1A`.

### Private Route Table

Name: `Student-Private-RT`

Associate with:

- PRIVATE-SUBNET-1A
- PRIVATE-SUBNET-1B

Keep database and Lambda resources in private subnets.

## 6. Network Architecture

```text
             AWS VPC
                |
       Student-Management-VPC
                |
        Internet Gateway
                |
         Public Subnet
                |
          EC2 Instance
                |
         Private Network
           /          \
       Lambda          RDS
           \          /
          MySQL Database
```

## 7. Expected Result

Successfully created an isolated AWS network with public and private subnets, route tables and Internet Gateway connectivity.

**AWS Services:** Amazon VPC | Subnets | Internet Gateway | Route Tables | EC2 | RDS | Lambda
