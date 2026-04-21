# Frontend API Documentation

## Overview
This document describes the JavaScript API and functions available in the frontend for the Government Jobs Finder application.

## Table of Contents
1. [Form Handling](#form-handling)
2. [API Functions](#api-functions)
3. [UI Functions](#ui-functions)
4. [Utility Functions](#utility-functions)
5. [Events](#events)

---

## Form Handling

### `handleFormSubmit(e)`
Main form submission handler.

**Parameters:**
- `e` - Form submit event

**Flow:**
1. Prevents default form submission
2. Collects form data
3. Validates input
4. Sends API request
5. Displays results or error

**Example:**
```javascript
// Automatically called on form submit
// No manual invocation needed
```

---

## API Functions

### `fetch('/api/search-jobs', options)`
Make API request to search for government jobs.

**Method:** POST

**Headers:**
```javascript
{
  'Content-Type': 'application/json'
}
```

**Request Body:**
```javascript
{
  "age": 25,
  "qualification": "Graduate",
  "state": "Maharashtra",
  "category": "General"
}
```

**Response Success:**
```javascript
{
  "success": true,
  "count": 5,
  "jobs": [
    {
      "title": "SSC CGL 2026",
      "age_limit": "18-32 years",
      "qualification": "Graduate",
      "last_date": "20 Feb 2026",
      "apply_link": "https://..."
    }
  ]
}
```

**Response Error:**
```javascript
{
  "success": false,
  "error": "Error message"
}
```

---

## UI Functions

### `displayResults(jobs, userData)`
Display search results as job cards.

**Parameters:**
- `jobs` - Array of job objects
- `userData` - User search parameters

**Updates:**
- Shows job count
- Renders job cards in grid
- Animates cards with staggered delay

**Example:**
```javascript
const jobs = [/* job data */];
displayResults(jobs, userData);
```

### `createJobCard(job, index)`
Create a single job card element.

**Parameters:**
- `job` - Job object with title, age_limit, qualification, last_date, apply_link
- `index` - Card index for animation delay

**Returns:**
- DOM element (div.job-card)

**Contents:**
- Job title
- Age limit (highlighted)
- Qualification
- Last date
- Apply button

**Example:**
```javascript
const card = createJobCard(job, 0);
jobsGrid.appendChild(card);
```

### `displayError(error)`
Display error message to user.

**Parameters:**
- `error` - Error message string

**Updates:**
- Shows error in error message div
- Hides results and no-results sections

**Example:**
```javascript
displayError('Failed to fetch jobs');
```

### `resetSearch()`
Reset form and return to search state.

**Actions:**
- Clears form fields
- Hides results section
- Scrolls to form
- Focuses age input

**Example:**
```javascript
// Automatically called when "New Search" button clicked
resetSearch();
```

---

## Utility Functions

### `validateForm(data)`
Validate user input data.

**Parameters:**
- `data` - User input object with age, qualification, state, category

**Validations:**
- ✓ All fields are filled
- ✓ Age is 18-65
- ✓ State has minimum length
- ✓ Category is not empty

**Returns:**
- `true` if valid
- `false` if invalid (shows error)

**Example:**
```javascript
if (validateForm(userData)) {
  // Proceed with search
}
```

### `escapeHtml(text)`
Escape HTML special characters to prevent XSS.

**Parameters:**
- `text` - String to escape

**Returns:**
- HTML-escaped string

**Example:**
```javascript
const safe = escapeHtml('<script>alert("xss")</script>');
// Result: "&lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;"
```

### `formatDate(dateString)`
Format date string to readable format.

**Parameters:**
- `dateString` - Date string in various formats

**Returns:**
- Formatted date string (e.g., "20 Feb 2026")

**Example:**
```javascript
const formatted = formatDate('2026-02-20');
// Result: "20 Feb 2026"
```

### `debounce(func, wait)`
Debounce a function call.

**Parameters:**
- `func` - Function to debounce
- `wait` - Delay in milliseconds

**Returns:**
- Debounced function

**Example:**
```javascript
const debouncedSearch = debounce(handleFormSubmit, 500);
```

### `showAlert(message, type)`
Show temporary alert message.

**Parameters:**
- `message` - Alert message text
- `type` - 'info', 'error', 'success' (default: 'info')

**Features:**
- Auto-hides after 5 seconds
- Scrolls to visible area
- Shows appropriate icon

**Example:**
```javascript
showAlert('Search failed', 'error');
showAlert('Jobs found!', 'success');
```

---

## Events

### Form Submit
```javascript
jobSearchForm.addEventListener('submit', handleFormSubmit);
```

### Button Click (New Search)
```html
<button onclick="resetSearch()">New Search</button>
```

### Window Load
```javascript
document.addEventListener('DOMContentLoaded', () => {
  jobSearchForm.addEventListener('submit', handleFormSubmit);
});
```

---

## State Management

### Form State
```javascript
{
  age: "25",
  qualification: "Graduate",
  state: "Maharashtra",
  category: "General"
}
```

### Results State
```javascript
{
  isLoading: boolean,
  hasResults: boolean,
  jobs: Array<Job>,
  error: string | null
}
```

---

## Error Handling

### Network Error
```javascript
try {
  const response = await fetch('/api/search-jobs', options);
} catch (error) {
  displayError(`Network error: ${error.message}`);
}
```

### Validation Error
```javascript
if (!validateForm(userData)) {
  showAlert('Please fill all fields', 'error');
  return;
}
```

### API Error
```javascript
if (!data.success) {
  displayError(data.error);
}
```

---

## Console Debugging

### Enable Debug Logging
```javascript
// Edit script.js to add console.logs
console.log('Job search initiated');
console.log('Form data:', userData);
console.log('Response:', data);
```

### Check Browser Console
```
Ctrl+Shift+J (Windows/Linux)
Cmd+Option+J (macOS)
```

---

## Performance Tips

### Lazy Loading
```javascript
// Images and heavy content load on demand
<img loading="lazy" src="...">
```

### Debouncing
```javascript
// Prevents excessive function calls
const debouncedSearch = debounce(handleFormSubmit, 300);
```

### CSS Animations
```javascript
// Hardware-accelerated animations
animation: slideUp 0.5s ease;
```

---

## Accessibility

### Keyboard Navigation
- Tab: Move between form fields
- Enter: Submit form
- Ctrl+Enter: Apply for job (in future)

### Screen Reader Support
```html
<label for="age">Age <span class="required">*</span></label>
<input id="age" aria-required="true">
```

### Color Contrast
- All text meets WCAG AA standards
- Status indicators use icons + color

---

## Browser Compatibility

| Browser | Version | Support |
|---------|---------|---------|
| Chrome | 90+ | ✅ Full |
| Firefox | 88+ | ✅ Full |
| Safari | 14+ | ✅ Full |
| Edge | 90+ | ✅ Full |
| IE 11 | - | ❌ Not supported |

---

## Mobile Optimization

### Touch Events
- Larger touch targets (48px minimum)
- Swipe gestures (future)

### Responsive Layout
- Mobile: Single column
- Tablet: 2 columns
- Desktop: 3+ columns

### Performance
- Lazy loading
- Optimized images
- Minimal JavaScript

---

## Development Notes

### Adding New Features
1. Update HTML structure if needed
2. Add CSS in `style.css`
3. Add JavaScript functions in `script.js`
4. Update this documentation

### Testing
```javascript
// Test in browser console
handleFormSubmit(e);
displayResults(mockJobs, userData);
validateForm({age: 25, ...});
```

### Debugging
```javascript
// Add to script.js
window.debugMode = true;

// Use in functions
if (window.debugMode) console.log(...);
```

---

## External Resources

- [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [DOM Manipulation](https://developer.mozilla.org/en-US/docs/Web/API/Document)
- [JavaScript Events](https://developer.mozilla.org/en-US/docs/Web/Events)
- [Accessible Web Design](https://www.w3.org/WAI/)

---

*Last Updated: 2026*
