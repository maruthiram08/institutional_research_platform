# Testing Guide - Institutional Research Platform

## 🚀 Quick Start Testing

### System Status Check
```bash
# Frontend Status
curl http://localhost:3004/health
# Expected: HTML page showing "Frontend is Working!"

# Backend Status  
curl http://localhost:8001/health
# Expected: JSON with status "healthy"

# Both servers should be running
```

## 🌐 Browser Testing

### Access Points
- **Frontend**: http://localhost:3004
- **Backend API**: http://localhost:8001
- **API Documentation**: http://localhost:8001/docs

## 📱 Page-by-Page Testing

### 1. Homepage Testing (`/`)
**URL**: http://localhost:3004

#### Visual Tests
- [ ] Professional blue color scheme displays correctly
- [ ] Navigation bar shows "📊 Research Platform" branding
- [ ] Navigation links (Dashboard, Documents, Analysis, Settings) are visible
- [ ] Footer displays copyright and version information

#### Functional Tests
- [ ] Click each navigation link - should load respective pages
- [ ] Portfolio performance cards show metrics (+12.3%, 7.2/10, 1,247)
- [ ] Document upload area has drag & drop zone
- [ ] All text is readable and properly styled

#### Responsive Tests
- [ ] Resize browser window - layout should adapt
- [ ] Mobile view (< 768px) should show collapsed navigation
- [ ] Tablet view should maintain readability

### 2. Documents Page Testing (`/documents`)
**URL**: http://localhost:3004/documents

#### Document Upload Testing
- [ ] Drag & drop area is visible and styled
- [ ] "Select Files" button is clickable
- [ ] Upload area highlights when dragging files over it

#### File Upload Process
1. **Prepare Test Files**:
   ```bash
   # Create test PDF (if you don't have one)
   echo "Test financial analysis document" > test_document.txt
   # Convert to PDF or use any existing PDF/DOCX file
   ```

2. **Test Upload Methods**:
   - [ ] **Drag & Drop**: Drag a PDF/DOCX file into upload area
   - [ ] **File Selection**: Click "Select Files" button
   - [ ] **Multiple Files**: Try uploading multiple documents

3. **Expected Results**:
   - [ ] File appears in document list
   - [ ] Processing status shows ("Pending" → "Processing" → "Completed")
   - [ ] Progress bar displays during processing
   - [ ] Analysis results appear when complete

#### Document Management Testing
- [ ] Document cards display with filename, type, size, date
- [ ] Sentiment badge shows (Bullish/Bearish/Neutral)
- [ ] Risk badge shows (Low/Medium/High)
- [ ] Topics are listed as badges
- [ ] View, Download, Delete buttons are present
- [ ] Search functionality filters documents
- [ ] Status filter dropdown works

### 3. Dashboard Page Testing (`/dashboard`)
**URL**: http://localhost:3004/dashboard

#### Metrics Testing
- [ ] Portfolio performance card displays correctly
- [ ] Risk score visualization is clear
- [ ] Document processing counter updates

#### Analysis Visualization
- [ ] Sentiment analysis by sector section loads
- [ ] Risk assessment section displays risk factors
- [ ] Sector allocation chart renders
- [ ] Trend analysis section shows insights

#### Interactive Elements
- [ ] Hover effects work on charts/elements
- [ ] Any interactive charts respond to clicks
- [ ] Data updates when new documents are processed

### 4. Analysis Page Testing (`/analysis`)
**URL**: http://localhost:3004/analysis

#### Analysis Features
- [ ] Sentiment analysis heatmap displays
- [ ] Risk assessment matrices show probability/impact
- [ ] Sector analysis section loads with allocation data
- [ ] Key insights panel displays AI-generated insights

#### Data Presentation
- [ ] All charts and visualizations render properly
- [ ] Text is readable against backgrounds
- [ ] Professional styling is consistent

### 5. Settings Page Testing (`/settings`)
**URL**: http://localhost:3004/settings

#### Settings Sections
- [ ] Profile settings section displays
- [ ] Notification preferences are visible
- [ ] Security settings show authentication status
- [ ] Processing preferences are listed
- [ ] Storage usage is displayed

#### UI Elements
- [ ] All badge variants display correctly
- [ ] Settings are organized in cards
- [ ] Professional styling maintained

## 🔧 API Testing

### Document Upload API
```bash
# Test document upload
curl -X POST http://localhost:8001/api/v1/documents/upload \
  -F "file=@your-document.pdf"

# Expected response:
# {
#   "document_id": "uuid-string",
#   "filename": "your-document.pdf",
#   "status": "processing",
#   "upload_timestamp": "2024-12-31T..."
# }
```

### Document Listing API
```bash
# List all documents
curl http://localhost:8001/api/v1/documents/

# Expected response:
# {
#   "documents": [...],
#   "total": number,
#   "page": 1,
#   "per_page": 10
# }
```

### Analysis API
```bash
# Get analysis for specific document
curl http://localhost:8001/api/v1/analysis/{document_id}

# Expected response:
# {
#   "document_id": "uuid-string",
#   "sentiment_analysis": {...},
#   "risk_assessment": {...},
#   "key_insights": [...]
# }
```

### Health Check API
```bash
# System health check
curl http://localhost:8001/health

# Expected response:
# {
#   "status": "healthy",
#   "timestamp": "2024-12-31T...",
#   "services": {...}
# }
```

## 📊 Performance Testing

### Load Testing
```bash
# Test concurrent uploads
for i in {1..5}; do
  curl -X POST http://localhost:8001/api/v1/documents/upload \
    -F "file=@document$i.pdf" &
done
wait
```

### Stress Testing
```bash
# Rapid sequential requests
for i in {1..20}; do
  curl http://localhost:8001/api/v1/documents/ > /dev/null
done
```

## 🧪 Edge Case Testing

### File Testing
1. **Large Files** (20-50MB):
   - [ ] Upload completes successfully
   - [ ] Processing time is reasonable
   - [ ] Progress bar updates correctly

2. **Unsupported Formats**:
   - [ ] Try uploading .txt, .jpg, .exe files
   - [ ] Error message displays clearly
   - [ ] Upload is rejected gracefully

3. **Corrupted Files**:
   - [ ] System handles gracefully
   - [ ] Error message is user-friendly
   - [ ] No system crash

### Browser Testing
1. **Different Browsers**:
   - [ ] Chrome (primary)
   - [ ] Firefox
   - [ ] Safari
   - [ ] Edge

2. **Different Screen Sizes**:
   - [ ] Desktop (1920x1080)
   - [ ] Laptop (1366x768)
   - [ ] Tablet (768x1024)
   - [ ] Mobile (375x667)

3. **Network Conditions**:
   - [ ] Fast connection
   - [ ] Slow connection (throttle to 3G)
   - [ ] Intermittent connection

## 🔍 Error Handling Testing

### Frontend Error Scenarios
1. **Network Errors**:
   - [ ] Disconnect network during upload
   - [ ] Backend server down
   - [ ] Timeout scenarios

2. **Invalid Operations**:
   - [ ] Upload same file twice
   - [ ] Delete non-existent document
   - [ ] Navigate to invalid routes

### Backend Error Scenarios
1. **Database Errors**:
   ```bash
   # Simulate database connection loss
   mv research.db research.db.backup
   # Try operations - should show error
   mv research.db.backup research.db
   ```

2. **AI Service Errors**:
   ```bash
   # Test without OpenAI API key
   unset OPENAI_API_KEY
   # Upload should still work but skip AI analysis
   ```

## 📈 Success Criteria

### ✅ Frontend Success
- [ ] All pages load without errors
- [ ] Navigation works smoothly
- [ ] Document upload processes correctly
- [ ] Professional styling is consistent
- [ ] Responsive design works on all devices
- [ ] No JavaScript errors in console

### ✅ Backend Success
- [ ] API endpoints respond correctly
- [ ] Document processing completes successfully
- [ ] Analysis results are generated
- [ ] Database operations work properly
- [ ] No server errors in logs

### ✅ Integration Success
- [ ] Frontend successfully calls backend APIs
- [ ] Data flows correctly between systems
- [ ] File uploads process end-to-end
- [ ] Real-time updates work (where applicable)

## 🚀 Performance Benchmarks

### Expected Performance
- **Page Load Time**: <2 seconds
- **Document Upload**: <5 seconds (for 10MB file)
- **Processing Time**: 30-60 seconds per document
- **API Response Time**: <200ms for most endpoints
- **Concurrent Users**: 10+ supported

### Browser Compatibility
- **Chrome**: ✅ Primary support
- **Firefox**: ✅ Full support
- **Safari**: ✅ Full support  
- **Edge**: ✅ Full support
- **Mobile Browsers**: ✅ Responsive support

## 🎯 User Experience Testing

### Accessibility Testing
- [ ] Keyboard navigation works throughout
- [ ] Screen reader compatible (ARIA labels)
- [ ] Color contrast meets WCAG standards
- [ ] Focus indicators are visible
- [ ] Form labels are properly associated

### Usability Testing
- [ ] Upload process is intuitive
- [ ] Navigation is clear and logical
- [ ] Error messages are helpful
- [ ] Loading states are informative
- [ ] Success feedback is clear

## 📋 Testing Checklist Summary

### Before You Start
- [ ] Both servers are running (frontend: 3004, backend: 8001)
- [ ] You have test documents (PDF/DOCX files)
- [ ] Browser developer tools are open for debugging

### Core Functionality
- [ ] Homepage loads and displays correctly
- [ ] Document upload works with drag & drop
- [ ] Analysis results are generated and displayed
- [ ] All navigation links work properly
- [ ] Professional styling is consistent

### Advanced Features
- [ ] Multiple file uploads work
- [ ] Search and filtering functions
- [ ] Responsive design on mobile
- [ ] Error handling works gracefully
- [ ] Performance is acceptable

### Edge Cases
- [ ] Large file handling works
- [ ] Unsupported file types are rejected
- [ ] Network errors are handled
- [ ] Browser compatibility verified

---

## 🎉 Testing Complete!

**Start Testing**: Open http://localhost:3004 in your browser  
**Status**: ✅ Frontend and Backend are LIVE  
**Support**: Check logs in browser console for any issues  

**Happy Testing!** 🚀