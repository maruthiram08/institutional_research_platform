# Frontend Testing Guide - Institutional Research Platform

## 🚀 Quick Start

The frontend is now running and ready for testing! 

### ✅ Current Status:
- **Server**: Running on http://localhost:3000
- **Status**: Development server active
- **Build**: Components compiled successfully
- **Styling**: Tailwind CSS with institutional design system

## 🧪 What You Can Test

### 1. **Navigation & Layout**
- Visit: http://localhost:3000
- Test responsive navigation (resize browser)
- Check mobile menu functionality
- Verify footer links and layout

### 2. **Dashboard Page**
- Visit: http://localhost:3000/dashboard
- View executive metrics and KPIs
- Test portfolio performance cards
- Check sentiment analysis displays

### 3. **Documents Page**
- Visit: http://localhost:3000/documents
- **Drag & Drop**: Try uploading PDF/DOCX files
- **File Processing**: Watch processing status updates
- **Document Cards**: View extracted insights
- **Search & Filter**: Test document filtering

### 4. **Analysis Page**
- Visit: http://localhost:3000/analysis
- **Sentiment Analysis**: View sector-wise sentiment
- **Risk Assessment**: Check risk factor displays
- **Trend Analysis**: View market trends
- **Key Insights**: Read AI-generated insights

### 5. **Settings Page**
- Visit: http://localhost:3000/settings
- **Profile Settings**: View institution details
- **Notification Settings**: Check alert configurations
- **Security Settings**: View authentication status
- **Processing Preferences**: Check analysis options

## 📁 Test Files to Use

### Sample Documents for Upload:
```bash
# Create test PDF files (if you have any research documents)
# Supported formats: .pdf, .docx, .doc
# Max size: 50MB per file

# Example test scenarios:
1. Upload a financial report PDF
2. Upload multiple documents at once
3. Test with large files (20-50MB)
4. Try unsupported file types to see error handling
```

## 🔍 Key Features to Test

### Document Processing
- ✅ **Drag & Drop**: Files can be dropped anywhere in upload area
- ✅ **File Validation**: Only PDF/DOCX/DOC files accepted
- ✅ **Progress Tracking**: Real-time processing status
- ✅ **Results Display**: Sentiment, risk, and topic extraction
- ✅ **Download Results**: Export processed analysis

### Analysis Features
- ✅ **Sentiment Heatmap**: Visual sentiment by sector
- ✅ **Risk Matrix**: Probability vs impact assessment
- ✅ **Trend Analysis**: Market trend identification
- ✅ **Key Insights**: AI-generated actionable insights

### UI/UX Elements
- ✅ **Responsive Design**: Works on desktop, tablet, mobile
- ✅ **Loading States**: Skeleton loaders and progress bars
- ✅ **Error Handling**: User-friendly error messages
- ✅ **Professional Styling**: Institutional color scheme
- ✅ **Accessibility**: ARIA labels and keyboard navigation

## 🚨 Known Issues (Minor)

1. **TypeScript Warnings**: Some import warnings in development (doesn't affect functionality)
2. **Build Time**: Initial build may be slow due to component library size
3. **Mock Data**: Some components use mock data for demonstration

## 🛠️ Troubleshooting

### If Server Stops:
```bash
cd /Users/maruthi/Desktop/MainDirectory/researchreports_test/institutional-research-platform/frontend
npm run dev
```

### If Pages Don't Load:
1. Check console for errors
2. Verify all imports are working
3. Try refreshing the page

### If Styling Looks Wrong:
1. Check if Tailwind CSS is loaded
2. Verify browser cache is cleared
3. Check console for CSS errors

## 📊 Expected Behavior

### Document Upload Flow:
1. **Drag files** → Upload area highlights
2. **Drop files** → Processing starts immediately
3. **Progress bar** → Shows 0-100% completion
4. **Results appear** → Sentiment, risk, topics displayed
5. **Actions available** → View, download, delete

### Analysis Dashboard:
1. **Metrics load** → Key performance indicators
2. **Charts render** → Sentiment and risk visualizations
3. **Interactive elements** → Hover effects and tooltips
4. **Real-time updates** → Data refreshes automatically

## 🎉 Success Criteria

✅ **Navigation works smoothly**  
✅ **Pages load without errors**  
✅ **Document upload processes correctly**  
✅ **Analysis results display properly**  
✅ **Mobile responsive design works**  
✅ **Professional UI looks polished**  

## 📞 Need Help?

If you encounter any issues:
1. Check the browser console for error messages
2. Verify the backend API is running (if testing full functionality)
3. Document the issue with steps to reproduce

---

**Happy Testing!** 🎉
The frontend is ready for your manual testing and feedback.