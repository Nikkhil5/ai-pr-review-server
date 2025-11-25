from flask import Flask, request
from dotenv import load_dotenv
import os
from ai_review.analyze import ai_code_review


from mcp_server.slack import send_slack_message
# AI review logic: optional
# from ai_review.analyze import ai_code_review

load_dotenv()

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def github_webhook():
    data = request.json
    if data and 'pull_request' in data:
        pr = data['pull_request']
        pr_title = pr.get('title', 'Untitled')
        pr_author = pr.get('user', {}).get('login', 'Unknown')
        pr_url = pr.get('html_url', '')
        
        msg = f"🔥 New PR by `{pr_author}`:\n*{pr_title}*\n<{pr_url}>"
        
        # Optional: Pull diff & AI Review
        diff_text = pr.get('diff_url', '')  # Real diff: extra request needed
        ai_feedback = ai_code_review(diff_text)
        msg += f"\n🤖 AI Review Suggestion:\n{ai_feedback}"
        
        send_slack_message(msg)
        
        return "Slack notification sent!", 200
    return "No PR found.", 200

if __name__ == "__main__":
    app.run(port=5000)
