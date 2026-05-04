# Test Email Generation

## Issue Summary
1. ✅ Doc link placeholder `{DOC_DEEP_LINK}` - FIXED (will now use existing doc link or base URL)
2. ❓ Email body still not rendering as HTML - NEEDS TESTING

## Quick Test

Run this command to regenerate the email draft:

```bash
python -m agent publish groww_20260425211228_cc60a5cb --target both
```

**Why `--target both`?**
- This will first append to Google Docs (Phase 5) and get the deep link
- Then create the Gmail draft (Phase 6) with the correct deep link
- This ensures the `{DOC_DEEP_LINK}` placeholder is properly replaced

## Expected Behavior

After running the command:

1. **Console output should show**:
   ```
   Appending report to Google Doc 1PbXO8cnCsY-q347z1C__8WxiT6zI-BLxOiWvAeJMt4s...
   Google Docs: appended  →  https://docs.google.com/document/d/...
   Sending email to test.task07@gmail.com (confirm_send=False)...
   Gmail: draft  message_id=...
   ```

2. **Check Gmail drafts**:
   - Open Gmail
   - Go to Drafts
   - Find the email with subject: `[Weekly Pulse] Groww - 2026-W17 - App Issues`
   - The email should display with:
     - ✅ Styled headings (bold, larger font, with borders)
     - ✅ Colored sentiment badges
     - ✅ Formatted blockquotes
     - ✅ Blue clickable button at the bottom
     - ✅ Working Google Docs link (not `{DOC_DEEP_LINK}`)

## If Email Still Shows HTML Code

If the email still displays HTML source code instead of formatted content, the issue is in your custom server.

### Verify Server Fix

1. Go to: https://github.com/asthapattanaik/google-docs-gmail-mcp-server/blob/main/gmail_tool.py

2. Check line 23:
   ```python
   message = MIMEText(body, 'html')  # Should have 'html' parameter
   ```

3. Check lines 66-73 (should be removed or modified):
   ```python
   # OLD CODE (BREAKS HTML):
   formatted_body = f"""
   [{timestamp}]
   
   {body}
   """
   
   # NEW CODE (CORRECT):
   formatted_body = body  # Use body as-is
   ```

4. Check Render.com deployment:
   - Go to your Render.com dashboard
   - Find your service: `google-docs-gmail-mcp-server`
   - Check "Events" tab - should show recent deployment
   - If no recent deployment, manually trigger: "Manual Deploy" → "Deploy latest commit"

## Alternative: Test with Gmail-only Target

If you already ran `--target both` before, you can test Gmail-only:

```bash
python -m agent publish groww_20260425211228_cc60a5cb --target gmail
```

This will now:
1. Look up the existing doc link from the database
2. Use that link in the email
3. Create a new Gmail draft

## Debugging Steps

If it still doesn't work:

### 1. Check the generated HTML file
```bash
cat data/artifacts/groww_20260425211228_cc60a5cb/email.html
```

Look for:
- Should NOT contain `{DOC_DEEP_LINK}` placeholder
- Should contain actual Google Docs URL

### 2. Check server logs on Render.com
- Go to Render.com dashboard
- Click on your service
- Go to "Logs" tab
- Look for errors when creating draft

### 3. Test server directly
```bash
curl -X POST https://google-docs-gmail-mcp-server-woi9.onrender.com/create_email_draft \
  -H "Content-Type: application/json" \
  -d '{
    "to": "test@example.com",
    "subject": "Test HTML",
    "body": "<h1>Test</h1><p>This is <b>bold</b> text</p>"
  }'
```

Check the Gmail draft - if it shows HTML code, the server fix isn't deployed.

## Final Solution

If all else fails, we can:
1. Use the standard Gmail MCP server instead of custom
2. Or modify the client code to work around server limitations
3. Or add explicit content-type headers in the request

Let me know what you see after running `--target both`!
