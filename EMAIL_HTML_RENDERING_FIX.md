# Email HTML Rendering Fix

## Problem
The Gmail draft email is displaying HTML source code instead of rendered HTML formatting.

## Root Cause
The custom MCP server at `https://google-docs-gmail-mcp-server-woi9.onrender.com` needs to be configured to send HTML emails instead of plain text emails.

## Solution

### Option 1: Server-Side Fix (Recommended)

Update your custom MCP server's `gmail_tool.py` file:

**File**: `gmail_tool.py` in https://github.com/asthapattanaik/google-docs-gmail-mcp-server

**Line 23** - Change from:
```python
message = MIMEText(body)
```

**To**:
```python
message = MIMEText(body, 'html')
```

**Lines 68-72** - Remove or comment out the timestamp prefix:
```python
# Don't add timestamp prefix for HTML emails
formatted_body = body  # Use body as-is
```

**After making changes**:
1. Commit and push to GitHub
2. Redeploy on Render.com (should auto-deploy if connected)
3. Wait for deployment to complete (~2-3 minutes)
4. Test with: `python -m agent publish <run_id> --target gmail`

### Option 2: Client-Side Workaround (If server can't be modified)

If you cannot modify the server, we can try passing a `content_type` parameter:

**File**: `agent/mcp_client/gmail_ops.py` (already updated)

Added `"content_type": "html"` to the draft payload on line 85.

**Note**: This only works if your custom server recognizes the `content_type` parameter.

### Option 3: Check Server Parameter Support

Your custom server might support different parameters. Check the server's API documentation or code to see if it accepts:
- `html_body` instead of `body`
- `is_html` boolean flag
- `mime_type` parameter
- `content_type` parameter

## Testing

After applying the fix, run:
```bash
python -m agent publish groww_20260425211228_cc60a5cb --target gmail
```

Then check your Gmail drafts. The email should display:
- ✅ Styled headings (h1, h2)
- ✅ Colored text and badges
- ✅ Proper formatting and spacing
- ✅ Clickable blue "View Full Report" button
- ✅ Formatted table at the bottom

## Current Status

**Client-side**: Updated to pass `content_type: "html"` parameter
**Server-side**: Needs verification that the fix was deployed

## Next Steps

1. Verify your server code has the `MIMEText(body, 'html')` fix
2. Confirm the server is redeployed on Render.com
3. Test email draft generation
4. If still not working, check server logs for errors
5. Consider adding server-side logging to see what parameters are received

## Alternative: Use Standard Gmail MCP Server

If the custom server continues to have issues, consider using the standard Gmail MCP server:
- Install: `uvx install gmail-mcp-server`
- Configure in `.kiro/settings/mcp.json`
- Update code to use standard MCP protocol instead of custom HTTP API
