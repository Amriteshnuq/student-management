1. Project Overview

This document explains how the Student Management System was deployed on an Amazon EC2 instance using AWS services.

The application is developed using:

Java 21

Spring Boot

Spring Data JPA

MySQL

Thymeleaf

HTML and CSS

Maven

2. AWS EC2 Configuration

Configuration

Details

AWS Service

Amazon EC2

Operating System

Amazon Linux 2023

Instance Type

As configured in AWS

Java Version

21

Application Port

8080

Web Server

Nginx

Deployment Method

JAR Deployment

Database

Amazon RDS MySQL

3. Connect to EC2 Instance

Connect to the EC2 instance using SSH.

ssh -i your-key.pem ec2-user@YOUR_EC2_PUBLIC_IP

Switch to root user if required:

sudo su -

4. Install Java 21

Install Java 21:

sudo dnf install java-21-amazon-corretto-devel -y

Verify installation:

java -version
javac -version

5. Install Git and Maven

Install Git:

sudo dnf install git -y

Verify Git:

git --version

Clone the GitHub repository:

git clone https://github.com/Amriteshnuq/student-management.git

Navigate to the project:

cd student-management

6. Build Spring Boot Application

Build the application using Maven Wrapper:

./mvnw clean package -DskipTests

After successful compilation, the executable JAR file is generated inside the target directory.

Verify:

ls -lh target/

7. Configure Amazon RDS Connection

Configure the database connection in:

src/main/resources/application.properties

Example configuration:

spring.datasource.url=jdbc:mysql://database-1.cjiayus2qm1i.ap-south-1.rds.amazonaws.com:3306/studentdb
spring.datasource.username=${xxxxxxxxx}
spring.datasource.password=${xxxxxxxxxx}

spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true

Database credentials should be stored securely rather than committed to GitHub.

The application connects to Amazon RDS MySQL for persistent student data storage.

8. Run the Application

Start the Spring Boot application:

java -jar target/student-management-0.0.1-SNAPSHOT.jar

The application runs on:

http://EC2_PUBLIC_IP:8080

9. Configure Nginx Reverse Proxy

Install Nginx:

sudo dnf install nginx -y

Enable and start Nginx:

sudo systemctl enable nginx
sudo systemctl start nginx

Create the Nginx configuration:

sudo nano /etc/nginx/conf.d/student-management.conf

Add the following configuration:

server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}

Test the configuration:

sudo nginx -t

Restart Nginx:

sudo systemctl restart nginx

Now access the application using:

http://EC2_PUBLIC_IP

10. Configure Systemd Service

Create a systemd service:

sudo nano /etc/systemd/system/student-management.service

Add:

[Unit]
Description=Student Management Application
After=network.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/student-management
ExecStart=/usr/bin/java -jar /home/ec2-user/student-management/target/student-management-0.0.1-SNAPSHOT.jar
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target

Reload systemd:

sudo systemctl daemon-reload

Enable the service:

sudo systemctl enable student-management

Start the application:

sudo systemctl start student-management

Check service status:

sudo systemctl status student-management

11. Configure EC2 Security Group

Configure inbound rules according to the deployment architecture.

Type

Port

Purpose

SSH

22

Secure EC2 access

HTTP

80

Application access through Nginx

Custom TCP

8080

Direct application testing, if required

For production, restrict SSH access to trusted IP addresses and avoid exposing port 8080 publicly when Nginx is used.

12. Verify Application

Check whether the application is running:

sudo ss -lntp | grep 8080

Test locally:

curl -I http://localhost:8080/

Check Nginx:

sudo systemctl status nginx

Check application logs:

sudo journalctl -u student-management -f

13. Deployment Architecture

The application deployment follows this flow:

User Browser → Amazon EC2 → Nginx → Spring Boot Application → Amazon RDS MySQL

14. Conclusion

Successfully deployed the Student Management System on AWS EC2 using Amazon Linux 2023, Java 21, Spring Boot, and Nginx.

The application uses Amazon RDS MySQL for database storage.

This deployment demonstrates practical knowledge of:

AWS EC2 instance management

Linux commands

Java application deployment

Spring Boot

Maven build process

Nginx reverse proxy configuration

Systemd service management

Amazon RDS database connectivity

AWS Security Groups
