# SmartPark Cloud – AWS-Powered Smart Parking Management System

## Project Overview
SmartPark Cloud is a cloud-based parking management system designed to simplify parking availability monitoring and online reservations on campus.

## Key Features
- Real-time parking slot availability
- Online parking slot booking
- Worker dashboard for manual parking status updates
- Automatic 20-minute reservation expiry
- Automatic release of expired parking slots

## AWS Services Used
- Amazon S3 – Static website hosting
- Amazon API Gateway – API management
- AWS Lambda – Backend processing
- Amazon DynamoDB – Parking and reservation data storage
- Amazon EventBridge Scheduler – Automatic reservation expiry

## Project Workflow
1. Users view available parking slots.
2. Users book an available slot using their name and vehicle number.
3. The booking is stored in DynamoDB.
4. Each reservation remains valid for 20 minutes.
5. EventBridge Scheduler triggers the expiry Lambda every minute.
6. Expired reservations are automatically released.

## Live Project
[Open SmartPark Cloud](http://smart-parking-arthik-2026.s3-website.ap-south-1.amazonaws.com/)

## Demo Video
[Watch Project Demo](https://youtu.be/ZFSsGteDDsc)

## Repository Structure
- `index.html` – Main parking dashboard
- `booking.html` – Online booking page
- `worker.html` – Worker dashboard
- `backend/` – AWS Lambda backend functions

## Developed For
AWS ShipIt Challenge 2026 – Techfest, IIT Bombay in collaboration with AWS.