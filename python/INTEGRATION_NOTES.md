# Deck API Integration - Status & Issues

## What's Working ✓

1. **Environment Setup**
   - Python Flask server running on port 8080
   - Tunnelmole providing public webhook URL
   - Environment variables configured with Deck API credentials

2. **Deck Widget Integration**
   - Link token creation with ADP source_id (9c8ed0ae-bc8c-41c9-8468-8ebadb4924e4)
   - Widget opens and allows user authentication
   - ConnectionCreated webhook successfully received with public_token

3. **Webhook Endpoint**
   - Webhook URL configured: https://g8qq6b-ip-99-241-131-1.tunnelmole.net/api/webhook
   - Successfully receiving webhooks from Deck

## Known Issue ⚠️

### EnsureConnection Webhook Not Received

**Expected Flow:**
1. User authenticates via Deck Widget
2. `ConnectionCreated` webhook arrives with `public_token`
3. Deck automatically runs EnsureConnection job
4. `EnsureConnection` webhook arrives with `access_token`
5. Use `access_token` to make API calls (e.g., FetchPaymentMethods)

**Actual Behavior:**
1. User authenticates via Deck Widget ✓
2. `ConnectionCreated` webhook arrives with `public_token` ✓
3. **EnsureConnection webhook never arrives** ✗

### Error Details

When manually attempting to trigger EnsureConnection job:
```
400 Bad Request
{
  "error_category": "CONNECTION_ERROR",
  "error_code": "PRODUCT_NOT_ENABLED",
  "error_message": "A requested product was not enabled for the current access token.
                    Please ensure it is included when initializing Link and create the Connection again."
}
```

### Attempted Solutions

1. ✓ Specified `source_ids` in link token creation
2. ✓ Added `products` array ["directory", "payments", "payroll"]
3. ✓ Verified webhook URL is correct and receiving webhooks
4. ✗ No product enablement section found in Deck Dashboard
5. ✗ Cannot manually enable products for API credentials

## Current Workaround

For demonstration purposes:
- Using `public_token` as `access_token`
- Added demo mode flag to show integration flow
- Clear messaging about the limitation

## Next Steps

**Contact Deck Support:**

Questions to ask:
1. How do I enable products (payments, payroll, directory) for API credentials in sandbox mode?
2. Why isn't the EnsureConnection webhook being triggered after widget authentication?
3. Is there a missing configuration step for sandbox accounts?
4. How can I view/debug EnsureConnection job status in the Dashboard?

**Information to Provide:**
- Client ID: 887a0813-f9dd-4e5f-f4c9-08de170a9999
- Source: ADP (9c8ed0ae-bc8c-41c9-8468-8ebadb4924e4)
- Webhook URL: https://g8qq6b-ip-99-241-131-1.tunnelmole.net/api/webhook
- Issue: EnsureConnection webhook not received after authentication

## Files Modified

- `src/deck.py` - Added source_ids and products to link token creation
- `src/webhook.py` - Added demo mode workaround and detailed logging
- `src/server.py` - Enhanced fetch_payment_methods with helpful error messages

## Testing the Demo

1. Start server: `python src/server.py`
2. Visit: http://127.0.0.1:8080
3. Click "Link Account"
4. Complete ADP authentication (sandbox accepts any credentials)
5. Click "Fetch Payment Methods"
6. See demo mode message confirming flow works (minus actual API call)

## Technical Details

**Webhooks Received:**
```json
{
  "link_token": "link-sandbox-...",
  "public_token": "public-sandbox-...",
  "webhook_type": "Link",
  "webhook_code": "ConnectionCreated",
  "environment": "Sandbox"
}
```

**Webhooks NOT Received:**
```json
{
  "job_guid": "...",
  "output": {
    "access_token": "access-sandbox-..."
  },
  "webhook_type": "Job",
  "webhook_code": "EnsureConnection",
  "environment": "Sandbox"
}
```
