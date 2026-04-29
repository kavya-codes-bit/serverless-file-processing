Serverless File Processing Pipeline
Project Overview

Built an event-driven serverless pipeline on AWS that automatically processes images uploaded to S3 by generating thumbnails and sending notifications.

This project demonstrates how to design scalable, decoupled architectures without managing servers.

# Architecture

![Architecture](diagrams/architecture.png)

# AWS Services Used

Amazon S3 (Source & Destination Buckets)
AWS Lambda (Python 3.12)
Amazon SNS (Email Notifications)
Amazon CloudWatch (Logging & Monitoring)
AWS IAM (Permissions & Security)

# Workflow

User uploads .jpg file to S3 (uploads/ folder)
S3 triggers Lambda function
Lambda resizes image (200×200 thumbnail using Pillow)
Processed image stored in destination S3 bucket
SNS sends email notification

# Implementation Summary

Created two S3 buckets (source + destination) to avoid recursive triggers
Configured S3 event notification (PUT → Lambda trigger)
Developed Lambda function for image processing using Pillow
Added Lambda Layer for external dependency
Integrated SNS for email alerts
Used IAM role for secure service interaction

# Use Cases

Image processing for e-commerce platforms
Media optimization pipelines for web applications

# Testing

Uploaded .jpg image to source bucket
Verified:
Thumbnail creation in destination bucket
Email notification received via SNS

# Key Learnings

Designed event-driven architecture using S3 and Lambda
Implemented serverless image processing
Integrated AWS services (S3, Lambda, SNS, CloudWatch)
Used Lambda Layers for dependency management

Author
Kavya
