# Recipe 11: Email Validation Service

## 🎯 The Problem
Verify if an email address is valid, deliverable, and not disposable/temporary.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **Abstract Email Validation** | 100 requests/month | [abstractapi.com](https://www.abstractapi.com/email-verification-validation-api) |

**Endpoint**: `https://emailvalidation.abstractapi.com/v1/?api_key={KEY}&email=test@example.com`

## 📋 The Logic (Step by Step)
1. **INPUT**: Email address to validate
2. **FETCH** validation results
3. **CHECK** flags:
   - `is_valid_format.value` - Syntax check
   - `is_mx_found.value` - Mail server exists
   - `is_smtp_valid.value` - SMTP verification
   - `is_disposable_email.value` - Temp email detection
   - `is_free_email.value` - Gmail, Yahoo, etc.
   - `quality_score` - 0 to 1 confidence
4. **OUTPUT**: Validation report with recommendations

## 🍽️ The Result
```
📧 EMAIL VALIDATION: user@tempmail.com
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Valid Format: Yes
✅ MX Record Found: Yes
⚠️ Disposable Email: YES
❌ Quality Score: 0.25 (Low)

Recommendation: REJECT - This is a temporary/disposable email.
```

## 🔑 Getting Your Key
1. Sign up at abstractapi.com
2. Navigate to Email Validation API
3. Copy your API key
