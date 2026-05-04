import logging
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from auth import get_creds

# ---------------- LOGGING SETUP ---------------- #
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ---------------- MESSAGE BUILDER ---------------- #
def create_message(to: str, subject: str, body: str, from_email: str = None, is_html: bool = True):
    """
    Creates a base64 encoded email message with HTML support.
    
    Args:
        to: Recipient email address
        subject: Email subject
        body: Email body (HTML or plain text)
        from_email: Sender email address (optional)
        is_html: Whether the body is HTML (default: True)
    """

    try:
        # Create multipart message to support both HTML and plain text
        message = MIMEMultipart('alternative')
        message["to"] = to
        message["subject"] = subject
        
        if from_email:
            message["from"] = from_email
        
        # Add timestamp as HTML comment if HTML, or as text if plain
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if is_html:
            # For HTML emails, add timestamp as HTML comment
            formatted_body = f"<!-- Generated: {timestamp} -->\n{body}"
            # Attach HTML part
            html_part = MIMEText(formatted_body, 'html')
            message.attach(html_part)
        else:
            # For plain text emails, add timestamp as text
            formatted_body = f"[{timestamp}]\n\n{body}"
            text_part = MIMEText(formatted_body, 'plain')
            message.attach(text_part)

        raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

        return {"raw": raw}

    except Exception as e:
        logger.error(f"Error creating message: {e}")
        raise


# ---------------- MAIN FUNCTION ---------------- #
def create_email_draft(to: str, subject: str, body: str, from_email: str = None, is_html: bool = True):
    """
    Creates a Gmail draft with HTML support.

    Args:
        to (str): Recipient email
        subject (str): Email subject
        body (str): Email body (HTML or plain text)
        from_email (str): Sender email address (optional)
        is_html (bool): Whether body is HTML (default: True)

    Returns:
        dict: status + message
    """

    try:
        logger.info("Starting create_email_draft")

        # -------- INPUT VALIDATION -------- #
        if not to or not subject or not body:
            logger.error("Missing required email fields")

            return {
                "status": "error",
                "message": "to, subject, and body are required"
            }

        # -------- AUTH -------- #
        creds = get_creds()
        logger.info("Credentials loaded")

        # -------- INIT SERVICE -------- #
        service = build("gmail", "v1", credentials=creds)
        logger.info("Gmail service initialized")

        # -------- CREATE MESSAGE -------- #
        message = create_message(to, subject, body, from_email, is_html)

        # -------- EXECUTE API CALL -------- #
        try:
            draft = service.users().drafts().create(
                userId="me",
                body={"message": message}
            ).execute()

            logger.info("Email draft created successfully")

            return {
                "status": "success",
                "message": "Draft created",
                "draft_id": draft.get("id")
            }

        except HttpError as e:
            logger.error(f"Gmail API error: {e}")

            return {
                "status": "error",
                "message": "Gmail API error",
                "details": str(e)
            }

        except Exception as e:
            logger.error(f"Execution error: {e}")

            return {
                "status": "error",
                "message": "Failed during draft creation",
                "details": str(e)
            }

    # -------- FALLBACK ERROR -------- #
    except Exception as e:
        logger.error(f"Unexpected error: {e}")

        return {
            "status": "error",
            "message": "Unexpected error occurred",
            "details": str(e)
        }
