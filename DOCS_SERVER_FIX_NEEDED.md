# Google Docs Server Fix - Support Formatting Requests

## Problem

Your custom MCP server at `https://google-docs-gmail-mcp-server-woi9.onrender.com` only handles plain text insertion and ignores all formatting requests (colors, bold, italic, headings).

## Current Server Code Issue

**File**: `docs_tool.py` (lines 62-68)

```python
# ❌ CURRENT CODE - Only handles plain text
requests = [
    {
        "insertText": {
            "endOfSegmentLocation": {},
            "text": formatted_content
        }
    }
]
```

This creates a single `insertText` request and ignores all the formatting requests we send.

## What We're Sending

Our client sends 49 requests including:
- `insertText` - Insert the text content
- `updateParagraphStyle` - Apply heading styles (H1, H2)
- `updateTextStyle` - Apply bold, italic, colors

**Example of what we send**:
```json
[
  {"insertText": {"location": {"index": 1}, "text": "..."}},
  {"updateParagraphStyle": {"range": {...}, "paragraphStyle": {"namedStyleType": "HEADING_1"}}},
  {"updateTextStyle": {"range": {...}, "textStyle": {"bold": true}}},
  {"updateTextStyle": {"range": {...}, "textStyle": {"foregroundColor": {"color": {"rgbColor": {"red": 0.0, "green": 0.816, "blue": 0.612}}}}}},
  ...
]
```

## Required Fix

Update `docs_tool.py` to accept and use the requests array from the client:

### Option 1: Accept Requests Array (Recommended)

**Replace lines 30-90 with**:

```python
def append_to_doc(doc_id: str, requests: list):
    """
    Appends content with formatting to a Google Doc using batchUpdate requests.

    Args:
        doc_id (str): Google Doc ID
        requests (list): Array of batchUpdate requests (insertText, updateTextStyle, etc.)

    Returns:
        dict: status + message
    """

    try:
        logger.info(f"Starting append_to_doc for doc_id={doc_id}")

        # -------- INPUT VALIDATION -------- #
        if not doc_id or not requests:
            logger.error("Missing doc_id or requests")
            return {
                "status": "error",
                "message": "doc_id and requests are required"
            }

        # -------- AUTH -------- #
        creds = get_creds()
        logger.info("Credentials loaded")

        # -------- INIT SERVICE -------- #
        service = build("docs", "v1", credentials=creds)
        logger.info("Google Docs service initialized")

        # -------- EXECUTE API CALL -------- #
        try:
            # Use the requests array directly from client
            service.documents().batchUpdate(
                documentId=doc_id,
                body={"requests": requests}
            ).execute()

            logger.info(f"Content appended successfully with {len(requests)} requests")

            return {
                "status": "success",
                "message": "Content appended to document with formatting",
                "document_id": doc_id,
                "request_count": len(requests)
            }

        except HttpError as e:
            logger.error(f"Google Docs API error: {e}")

            return {
                "status": "error",
                "message": "Google Docs API error",
                "details": str(e)
            }

        except Exception as e:
            logger.error(f"Execution error: {e}")

            return {
                "status": "error",
                "message": "Failed during API execution",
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
```

### Option 2: Keep Backward Compatibility

If you want to support both old (plain text) and new (formatted) requests:

```python
def append_to_doc(doc_id: str, content: str = None, requests: list = None):
    """
    Appends content to a Google Doc.
    
    Args:
        doc_id (str): Google Doc ID
        content (str): Plain text to append (legacy)
        requests (list): Array of batchUpdate requests (new, with formatting)
    
    Returns:
        dict: status + message
    """
    
    try:
        logger.info(f"Starting append_to_doc for doc_id={doc_id}")
        
        # -------- INPUT VALIDATION -------- #
        if not doc_id:
            logger.error("Missing doc_id")
            return {"status": "error", "message": "doc_id is required"}
        
        if not content and not requests:
            logger.error("Missing content or requests")
            return {"status": "error", "message": "content or requests are required"}
        
        # -------- AUTH -------- #
        creds = get_creds()
        logger.info("Credentials loaded")
        
        # -------- INIT SERVICE -------- #
        service = build("docs", "v1", credentials=creds)
        logger.info("Google Docs service initialized")
        
        # -------- PREPARE REQUESTS -------- #
        if requests:
            # New format: use provided requests array (with formatting)
            batch_requests = requests
            logger.info(f"Using provided requests array ({len(requests)} requests)")
        else:
            # Legacy format: create simple insertText request
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            formatted_content = f"\n[{timestamp}]\n{content}\n"
            batch_requests = [
                {
                    "insertText": {
                        "endOfSegmentLocation": {},
                        "text": formatted_content
                    }
                }
            ]
            logger.info("Using legacy plain text format")
        
        # -------- EXECUTE API CALL -------- #
        try:
            service.documents().batchUpdate(
                documentId=doc_id,
                body={"requests": batch_requests}
            ).execute()
            
            logger.info(f"Content appended successfully with {len(batch_requests)} requests")
            
            return {
                "status": "success",
                "message": "Content appended to document",
                "document_id": doc_id,
                "request_count": len(batch_requests)
            }
        
        except HttpError as e:
            logger.error(f"Google Docs API error: {e}")
            return {
                "status": "error",
                "message": "Google Docs API error",
                "details": str(e)
            }
        
        except Exception as e:
            logger.error(f"Execution error: {e}")
            return {
                "status": "error",
                "message": "Failed during API execution",
                "details": str(e)
            }
    
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return {
            "status": "error",
            "message": "Unexpected error occurred",
            "details": str(e)
        }
```

## Update server.py

Also update `server.py` to accept the `requests` parameter:

**Find the endpoint** (around line 50-60):
```python
@app.post("/append_to_doc")
async def append_to_doc_endpoint(doc_id: str, content: str):
    result = append_to_doc(doc_id, content)
    return result
```

**Change to**:
```python
from typing import Optional, List

@app.post("/append_to_doc")
async def append_to_doc_endpoint(
    doc_id: str, 
    content: Optional[str] = None,
    requests: Optional[List[dict]] = None
):
    result = append_to_doc(doc_id, content=content, requests=requests)
    return result
```

## Steps to Deploy

1. **Update GitHub**:
   - Go to: https://github.com/asthapattanaik/google-docs-gmail-mcp-server
   - Edit `docs_tool.py` with one of the options above
   - Edit `server.py` to accept `requests` parameter
   - Commit changes

2. **Redeploy on Render.com**:
   - Render will auto-deploy if connected to GitHub
   - Wait 2-3 minutes for deployment
   - Check deployment logs for success

3. **Test**:
   ```bash
   python -m agent publish groww_20260425211228_cc60a5cb --target docs
   ```

4. **Check Google Doc**:
   - Open: https://docs.google.com/document/d/1PbXO8cnCsY-q347z1C__8WxiT6zI-BLxOiWvAeJMt4s
   - You should see:
     - ✅ Green colored heading
     - ✅ Bold theme names with colored sentiment badges
     - ✅ Green italic quotes
     - ✅ Bold action titles with colored audience badges
     - ✅ Proper heading styles (H1, H2)

## Expected Result

After the fix, the Google Doc will display beautifully with:
- Groww green main heading
- Color-coded sentiment indicators (green/red/orange)
- Color-coded audience badges
- Bold and italic formatting
- Professional, branded appearance

## Alternative: Remove Timestamp

While you're updating the code, you might also want to remove the timestamp prefix from docs (similar to what we did for Gmail):

```python
# Don't add timestamp to formatted content
# The client already provides complete formatted content
```

This ensures the formatting we send is preserved exactly as designed.
