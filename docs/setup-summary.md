# Setup Summary – Serverless File Processing Pipeline

## Overview

Designed and implemented a serverless, event-driven image processing pipeline using AWS services. The system automatically processes images uploaded to S3, generates thumbnails, and sends notifications.

---

## Key Steps

- Created two S3 buckets:
  - Source bucket for uploads (`uploads/` prefix)
  - Destination bucket for processed thumbnails (`thumbnails/` prefix)

- Configured S3 event notification to trigger Lambda on object upload (PUT event)

- Developed a Lambda function (Python 3.12) to:
  - Retrieve uploaded image from S3
  - Resize image to 200×200 using Pillow
  - Store processed thumbnail in destination bucket
  - Publish notification via SNS

- Added external dependency (Pillow) using a Lambda Layer

- Created SNS topic and email subscription for alert notifications

- Configured IAM role to allow Lambda access to S3, SNS, and CloudWatch

---

## Key Design Decisions

- Used separate S3 buckets to prevent recursive Lambda triggers
- Implemented event-driven architecture for scalability and cost efficiency
- Used Lambda Layers to manage third-party dependencies
- Enabled logging via CloudWatch for observability

---

## Outcome

- Successfully built a fully automated image processing pipeline
- Verified end-to-end flow: upload → processing → storage → notification
- Achieved scalable, serverless architecture with minimal operational overhead
