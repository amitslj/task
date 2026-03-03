import requests
import os
import sys
from datetime import datetime
import pytz
def post_comment(comment_content, comment_type):
   url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/issues/{pull_request_number}/comments"
   headers = {
       "Authorization": f"Bearer {github_token}",
       "Accept": "application/vnd.github.v3+json",
       "User-Agent": "GitHub-PR-Comments-Script"
   }
   payload = {
       "body": comment_content
   }
   try:
       response = requests.post(url, headers=headers, json=payload, timeout=30)
   except requests.exceptions.RequestException as e:
       print(f"Network error posting {comment_type} comment: {e}")
       sys.exit(1)
   if response.status_code == 201:
       print(f"{comment_type} comment added successfully to the GitHub PR.")
       print(f"Link to the PR: https://github.com/{repo_owner}/{repo_name}/pull/{pull_request_number}")
   else:
       print(f"Failed to add {comment_type} comment. Status code: {response.status_code}")
       print(f"Error message: {response.text}")
       sys.exit(1)
def get_existing_comments():
   url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/issues/{pull_request_number}/comments"
   headers = {
       "Authorization": f"Bearer {github_token}",
       "Accept": "application/vnd.github.v3+json",
       "User-Agent": "GitHub-PR-Comments-Script"
   }
   try:
       response = requests.get(url, headers=headers, timeout=30)
       if response.status_code == 200:
           comments = response.json()
           return [comment['body'] for comment in comments]
       else:
           print(f"Warning: Failed to fetch existing comments. Status: {response.status_code}")
           print(f"Error: {response.text}")
           return []
   except requests.exceptions.RequestException as e:
       print(f"Error fetching comments: {e}")
       return []

repo_owner = os.getenv("REPO_OWNER")
repo_name = os.getenv("REPO_NAME")
pull_request_number = os.getenv("PR_NUMBER")
github_token = os.getenv("GITHUB_TOKEN")
pipeline_started = os.getenv("PIPELINE_STARTED")
pipeline_completed = os.getenv("PIPELINE_COMPLETED")
pipeline_url = os.getenv("PIPELINE_URL")
required_variables = [repo_owner, repo_name, pull_request_number, github_token]
if not all(required_variables):
   print("❌ One or more required environment variables are not set:")
   print(f"   REPO_OWNER: {'✅' if repo_owner else '❌ Missing'}")
   print(f"   REPO_NAME: {'✅' if repo_name else '❌ Missing'}")
   print(f"   PR_NUMBER: {'✅' if pull_request_number else '❌ Missing'}")
   print(f"   GITHUB_TOKEN: {'✅' if github_token else '❌ Missing'}")
   sys.exit(1)
else:
   print(f"✅ All required variables set. Processing PR #{pull_request_number} for {repo_owner}/{repo_name}")
   
   # First, let's verify the PR exists
   print("🔍 Verifying PR exists...")
   pr_url = f"https://api.github.com/repos/{repo_owner}/{repo_name}/pulls/{pull_request_number}"
   headers = {
       "Authorization": f"Bearer {github_token}",
       "Accept": "application/vnd.github.v3+json",
       "User-Agent": "GitHub-PR-Comments-Script"
   }
   
   try:
       pr_response = requests.get(pr_url, headers=headers, timeout=30)
       if pr_response.status_code == 200:
           pr_data = pr_response.json()
           print(f"✅ PR #{pull_request_number} found: '{pr_data['title']}'")
           print(f"   State: {pr_data['state']}")
           print(f"   Author: {pr_data['user']['login']}")
       else:
           print(f"❌ PR #{pull_request_number} not found. Status: {pr_response.status_code}")
           print(f"   Error: {pr_response.text}")
           print(f"   Check: https://github.com/{repo_owner}/{repo_name}/pull/{pull_request_number}")
           sys.exit(1)
   except requests.exceptions.RequestException as e:
       print(f"❌ Network error checking PR: {e}")
       sys.exit(1)
   
   tz = pytz.timezone('America/Chicago')
   current_time = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S %Z")
   existing_comments = get_existing_comments()
   
   print(f"📊 Pipeline Variables:")
   print(f"   PIPELINE_STARTED: {pipeline_started}")
   print(f"   PIPELINE_COMPLETED: {pipeline_completed}")
   print(f"   PIPELINE_URL: {pipeline_url}")
   print(f"   Existing comments count: {len(existing_comments)}")
   
   # Check for the existence of keywords in existing comments
   initiated_exists = any("Initiated Harness CICD pipeline" in comment for comment in existing_comments)
   successfully_exists = any("Successfully Deployed Community Hub Doc Changes" in comment for comment in existing_comments)
   
   print(f"🔍 Comment Analysis:")
   print(f"   Initiated comment exists: {initiated_exists}")
   print(f"   Successfully comment exists: {successfully_exists}")
   
   # Posting logic based on existing comments and pipeline variables
   if not initiated_exists and pipeline_started.lower() == "true":
       # Post in-progress comment if no comments exist and pipeline_started is True
       pipeline_status = "In Progress"
       in_progress_comment = f":rotating_light: **Initiated Harness CICD pipeline has been initiated to deploy your code changes :pencil2: to review environment.** \n :alarm_clock: **Pipeline Start Time** {current_time} \n:rocket: **Harness Pipeline URL**: [Platform Community Hub Review Pipeline URL]({pipeline_url}) \n :hourglass: Overall Harness CICD pipeline will take about 5 minutes :stopwatch: to complete. \n:octocat: **Github Reviewers**: @v123604_ual \n:yellow_circle: **Pipeline Status**: {pipeline_status}."
       post_comment(in_progress_comment, "In Progress")
   elif initiated_exists and pipeline_completed.lower() == "true" and not successfully_exists:
       # Post success comment if 'Initiated' exists, pipeline_completed is True, and 'Successfully' doesn't exist
       pipeline_status = "Success"
       success_comment = f":trophy: :trophy: **Successfully Deployed Community Hub Doc Changes to Review Platform Community Hub.** :tada: :tada: \n :link: **Review Community Hub URL**: https://review.platform.ual.com/ \n:green_circle: **Pipeline Status**: {pipeline_status}."
       post_comment(success_comment, "Success")
   elif initiated_exists and successfully_exists and pipeline_started.lower() == "true":
       # Post final comment if both 'Initiated' and 'Successfully' exist
       final_comment = f":rocket: :rocket: **Publishing the Doc Changes to [review community-hub](https://review.platform.ual.com/).** While you code :computer: and validate/fix them through this PR. \n :alarm_clock: **Pipeline Start Time** {current_time} \n :link: **Harness Pipeline URL**: [Platform Community Hub Review Pipeline URL]({pipeline_url})."
       post_comment(final_comment, "Final")
   else:
       print("ℹ️  No comment posted - none of the conditions were met:")
       print(f"   Condition 1: No initiated comment AND pipeline_started='true' -> {not initiated_exists} AND {pipeline_started.lower() == 'true'}")
       print(f"   Condition 2: Initiated exists AND pipeline_completed='true' AND not successfully exists -> {initiated_exists} AND {pipeline_completed.lower() == 'true' if pipeline_completed else 'None'} AND {not successfully_exists}")
       print(f"   Condition 3: Both initiated and successfully exist AND pipeline_started='true' -> {initiated_exists and successfully_exists} AND {pipeline_started.lower() == 'true'}")
       print("💡 Check your pipeline variables and existing comments to determine the correct action.")