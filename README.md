Deploy Flask Web Application on AWS EC2 using Docker & Nginx
Project Overview

This project demonstrates the deployment of a containerized Flask web application on an AWS EC2 Ubuntu instance using Docker and Nginx.

The application is hosted inside a Docker container, while Nginx acts as a reverse proxy to handle incoming HTTP requests.

Architecture
text
                 User Browser
                      |
                      |
               AWS EC2 Instance
                      |
                Security Group
                   Port 80
                      |
                    Nginx
                Reverse Proxy
                      |
               Docker Container
                      |
                 Flask App
                 Port 5000

AWS Services Used
Amazon EC2 – Application hosting
Amazon VPC – Network infrastructure
Security Groups – Network access control
Amazon EBS – Persistent block storage
IAM – Identity and access management
Technologies Used
Ubuntu Linux
Docker
Dockerfile
Python Flask
Nginx
Git & GitHub
Implementation Steps
1. Launch EC2 Instance
Launched an Ubuntu EC2 instance.
Configured SSH and HTTP inbound rules.
Connected to the instance using SSH from Windows.
2. Install Docker
bash
sudo apt update
sudo apt install docker.io -y

sudo systemctl start docker
sudo systemctl enable docker

3. Clone GitHub Repository
bash
git clone <YOUR_REPOSITORY_URL>

cd simple-webapp-flask

4. Build Docker Image
bash
docker build -t flask-webapp:v1 .

5. Run Docker Container
bash
docker run -d \
  --name flask-container \
  -p 127.0.0.1:5000:5000 \
  --restart unless-stopped \
  flask-webapp:v1

6. Configure Nginx

Configured Nginx as a reverse proxy to forward HTTP requests to the Flask application running inside Docker.

Nginx listens on port 80 and forwards requests to the application on port 5000.

7. Verify Deployment
Verified Docker container status.
Tested Flask application using curl.
Verified Nginx service.
Accessed the application through EC2 Public IPv4.
Key Learnings
EC2 instance provisioning and management.
Linux administration.
Docker image building and container management.
Flask application containerization.
Nginx reverse proxy configuration.
AWS Security Group configuration.
EBS storage fundamentals.
Application deployment and troubleshooting.
Screenshots

Add your project screenshots inside the screenshots/ directory.

EC2 Instance Running
Docker Image
Docker Container Running
Nginx Service Status
Live Flask Web Application
Author

AWS & DevOps Learning Project
