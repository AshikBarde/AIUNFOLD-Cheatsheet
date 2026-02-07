# Recipe 19: PDF Generation Service

## 🎯 The Problem
Convert HTML/URLs to PDF documents programmatically for invoices, reports, or exports.

## 🥗 Ingredients
| API | Free Tier | Get Key |
|-----|-----------|---------|
| **PDFShift** | 50 conversions/month | [pdfshift.io](https://pdfshift.io/) |
| **HTML2PDF API** | 1,500 credits/month | [html2pdf.app](https://html2pdf.app/) |

**Endpoint (PDFShift)**: `https://api.pdfshift.io/v3/convert/pdf`

## 📋 The Logic (Step by Step)
1. **INPUT**: URL or raw HTML content
2. **PREPARE** POST request:
   - Header: `Authorization: Basic {base64(api_key:)}`
   - Body: `{"source": "https://example.com"}` or `{"source": "<html>...</html>"}`
3. **OPTIONS**:
   - `landscape: true` - Horizontal orientation
   - `format: "A4"` or `"Letter"`
   - `margin: "20px"`
   - `javascript: true` - Wait for JS to execute
4. **FETCH** - Response is PDF binary
5. **SAVE** as `output.pdf`

## 🍽️ The Result
A professional PDF file generated from your webpage or HTML template.

## 🔑 Getting Your Key
1. Sign up at pdfshift.io
2. Get API key from dashboard
3. 50 free conversions/month

## 💡 Use Cases
- Invoice generation
- Report exports
- Web page archiving
- Certificate creation
