# 📚 StorySpark-AWS

## 🚀 Overview

StorySpark-AWS is a serverless Kids Storytelling application built on Amazon Web Services. It allows users to create children's stories, convert them into natural-sounding speech using Amazon Polly, store both text and audio files in Amazon S3, and manage story metadata in Amazon DynamoDB through a modern web interface.

The project demonstrates how multiple AWS services can be integrated to build a scalable, cloud-native application without managing servers.

---

## ✨ Features

- 📖 Create Kids Stories
- 🎤 Text-to-Speech using Amazon Polly
- ☁ Store Stories in Amazon S3
- 🗄 Store Metadata in DynamoDB
- 🌐 REST API using API Gateway
- ⚡ Serverless AWS Lambda Backend
- 📚 Story Library
- 🔍 Search Stories
- ▶ Play Audio
- ⬇ Download MP3
- 📊 Dashboard Statistics
- 📱 Responsive User Interface

---

## 🏗 Architecture

```
User
   │
   ▼
Website
   │
   ▼
Amazon API Gateway
   │
   ▼
AWS Lambda
   │
 ┌───────────────┬──────────────┐
 ▼               ▼              ▼
Amazon Polly    Amazon S3    DynamoDB
```

---

## 🛠 AWS Services Used

- AWS Lambda
- Amazon API Gateway
- Amazon Polly
- Amazon S3
- Amazon DynamoDB
- IAM

---

## 💻 Technologies

- HTML5
- CSS3
- JavaScript
- Python
- Boto3

---

## 📂 Project Workflow

1. User creates a story.
2. Story is sent to API Gateway.
3. Lambda processes the request.
4. Amazon Polly generates speech.
5. Story text and MP3 are stored in Amazon S3.
6. Story metadata is saved in DynamoDB.
7. Dashboard displays all stories in real time.

---

## 📸 Screenshots

- Home Page
- Create Story
- Story Library
- Dashboard
- Audio Player

(Add your screenshots here.)

---

## 🚀 Future Enhancements

- User Authentication (Amazon Cognito)
- Favorite Stories
- Story Categories
- AI Story Generation
- Multi-language Support
- Dark Mode
- Story Analytics

---

## 👩💻 Author

**Dipali Patil**

B.Tech Artificial Intelligence & Machine Learning

AWS & Python Cloud Project
