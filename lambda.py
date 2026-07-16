import json
import boto3
import uuid
import os
from datetime import datetime

# AWS Clients
s3 = boto3.client("s3")
polly = boto3.client("polly")
dynamodb = boto3.resource("dynamodb")

# Environment Variables
BUCKET_NAME = os.environ["BUCKET_NAME"]
TABLE_NAME = os.environ["TABLE_NAME"]

table = dynamodb.Table(TABLE_NAME)


def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "*",
            "Access-Control-Allow-Methods": "OPTIONS,POST"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    try:

        # Parse API Gateway Body
        if "body" in event:
            body = json.loads(event["body"])
        else:
            body = event

        action = body.get("action", "generate")

        #######################################################
        # GENERATE STORY
        #######################################################

        if action == "generate":

            story_title = body.get("storyTitle")
            story_text = body.get("storyText")
            voice = body.get("voice", "Joanna")
            created_by = body.get("createdBy", "Teacher")

            if not story_title:
                return response(400, {
                    "success": False,
                    "message": "Story Title Required"
                })

            if not story_text:
                return response(400, {
                    "success": False,
                    "message": "Story Text Required"
                })

            story_id = str(uuid.uuid4())

            txt_key = f"stories/{story_id}.txt"
            mp3_key = f"audio/{story_id}.mp3"

            upload_date = datetime.now().strftime("%d %B %Y %H:%M:%S")

            # Upload Story Text
            s3.put_object(
                Bucket=BUCKET_NAME,
                Key=txt_key,
                Body=story_text.encode("utf-8"),
                ContentType="text/plain"
            )

            # Generate MP3
            polly_response = polly.synthesize_speech(
                Text=story_text,
                VoiceId=voice,
                OutputFormat="mp3"
            )

            audio = polly_response["AudioStream"].read()

            s3.put_object(
                Bucket=BUCKET_NAME,
                Key=mp3_key,
                Body=audio,
                ContentType="audio/mpeg"
            )

            audio_url = f"https://{BUCKET_NAME}.s3.ap-south-1.amazonaws.com/{mp3_key}"
            story_url = f"https://{BUCKET_NAME}.s3.ap-south-1.amazonaws.com/{txt_key}"

            # Save Metadata
            table.put_item(
                Item={
                    "storyId": story_id,
                    "storyTitle": story_title,
                    "storyText": story_text,
                    "storyFile": txt_key,
                    "storyUrl": story_url,
                    "audioFile": mp3_key,
                    "audioUrl": audio_url,
                    "voice": voice,
                    "storyLength": len(story_text),
                    "createdBy": created_by,
                    "uploadDate": upload_date
                }
            )

            return response(200, {
                "success": True,
                "message": "Story Generated Successfully",
                "storyId": story_id,
                "storyTitle": story_title,
                "audioUrl": audio_url,
                "storyUrl": story_url,
                "voice": voice,
                "uploadDate": upload_date,
                "storyLength": len(story_text)
            })

        #######################################################
        # LIST STORIES
        #######################################################

        elif action == "list":

            result = table.scan()

            stories = sorted(
                result.get("Items", []),
                key=lambda x: x.get("uploadDate", ""),
                reverse=True
            )

            return response(200, {
                "success": True,
                "stories": stories
            })

        #######################################################
        # GET STORY
        #######################################################

        elif action == "get":

            story_id = body.get("storyId")

            result = table.get_item(
                Key={
                    "storyId": story_id
                }
            )

            if "Item" not in result:

                return response(404, {
                    "success": False,
                    "message": "Story Not Found"
                })

            return response(200, {
                "success": True,
                "story": result["Item"]
            })

        #######################################################
        # DELETE STORY
        #######################################################

        elif action == "delete":

            story_id = body.get("storyId")

            result = table.get_item(
                Key={
                    "storyId": story_id
                }
            )

            if "Item" not in result:

                return response(404, {
                    "success": False,
                    "message": "Story Not Found"
                })

            item = result["Item"]

            # Delete from S3
            s3.delete_object(
                Bucket=BUCKET_NAME,
                Key=item["storyFile"]
            )

            s3.delete_object(
                Bucket=BUCKET_NAME,
                Key=item["audioFile"]
            )

            # Delete from DynamoDB
            table.delete_item(
                Key={
                    "storyId": story_id
                }
            )

            return response(200, {
                "success": True,
                "message": "Story Deleted"
            })

        #######################################################
        # DASHBOARD
        #######################################################

        elif action == "stats":

            items = table.scan().get("Items", [])

            voices = {}

            latest = ""

            for story in items:

                voice = story.get("voice", "Unknown")

                voices[voice] = voices.get(voice, 0) + 1

                if story.get("uploadDate", "") > latest:
                    latest = story.get("uploadDate")

            most_used_voice = ""

            if voices:
                most_used_voice = max(
                    voices,
                    key=voices.get
                )

            return response(200, {
                "success": True,
                "totalStories": len(items),
                "voicesUsed": len(voices),
                "mostUsedVoice": most_used_voice,
                "latestStory": latest
            })

        #######################################################

        else:

            return response(400, {
                "success": False,
                "message": "Invalid Action"
            })

    except Exception as e:

        return response(500, {
            "success": False,
            "message": str(e)
        })
