/**
 * Government Jobs Finder - Frontend JavaScript
 * Handles form submission, API calls, and result display
 */

// DOM Elements
const jobSearchForm = document.getElementById('jobSearchForm');
const resultsSection = document.getElementById('resultsSection');
const loadingState = document.getElementById('loadingState');
const jobsGrid = document.getElementById('jobsGrid');
const noResults = document.getElementById('noResults');
const errorMessage = document.getElementById('errorMessage');
const resultCount = document.getElementById('resultCount');
const btnText = document.querySelector('.btn-text');
const btnLoader = document.querySelector('.btn-loader');

// Global variable to store jobs for modal access
let currentJobs = [];

/**
 * Initialize event listeners
 */
document.addEventListener('DOMContentLoaded', () => {
    jobSearchForm.addEventListener('submit', handleFormSubmit);
});

/**
 * Handle form submission
 */
async function handleFormSubmit(e) {
    e.preventDefault();

    // Get form data
    const formData = new FormData(jobSearchForm);
    const userData = {
        age: formData.get('age'),
        qualification: formData.get('qualification'),
        state: formData.get('state'),
        category: formData.get('category')
    };

    // Validate form
    if (!validateForm(userData)) {
        return;
    }

    // Show results section and loading state
    resultsSection.style.display = 'block';
    loadingState.style.display = 'block';
    jobsGrid.style.display = 'none';
    noResults.style.display = 'none';
    errorMessage.style.display = 'none';
    resultCount.style.display = 'none';

    // Disable form and show loading in button
    jobSearchForm.style.opacity = '0.6';
    jobSearchForm.style.pointerEvents = 'none';
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline-flex';

    // Scroll to results
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }, 100);

    try {
        // Add timestamp to request for cache-busting
        const requestTimestamp = new Date().getTime();
        const requestID = `${requestTimestamp}-${Math.random().toString(36).substr(2, 9)}`;
        
        console.log(`Request ID: ${requestID}`);
        console.log(`Making FRESH API request at: ${new Date().toISOString()}`);
        
        // Call the API with cache-busting parameters and headers
        const response = await fetch(`/api/search-jobs?t=${requestTimestamp}&id=${requestID}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Cache-Control': 'no-cache, no-store, must-revalidate',
                'Pragma': 'no-cache',
                'Expires': '0',
                'X-Request-Time': requestTimestamp,
                'X-Request-ID': requestID
            },
            body: JSON.stringify(userData),
            cache: 'no-store',
            // Force revalidation on every request
            credentials: 'same-origin'
        });

        const data = await response.json();

        // Hide loading state
        loadingState.style.display = 'none';

        if (data.success) {
            console.log(`✅ Fresh results received - ${data.count} jobs`);
            console.log(`Server timestamp: ${data.server_timestamp}`);
            displayResults(data.jobs, userData);
        } else {
            displayError(data.error || 'An error occurred while searching for jobs');
        }

    } catch (error) {
        console.error('Fetch error:', error);
        loadingState.style.display = 'none';
        displayError(`Network error: ${error.message}. Please check your connection and try again.`);
    } finally {
        // Re-enable form and reset button state
        jobSearchForm.style.opacity = '1';
        jobSearchForm.style.pointerEvents = 'auto';
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
}

/**
 * Validate form data
 */
function validateForm(data) {
    // Check for empty fields
    if (!data.age || !data.qualification || !data.state || !data.category) {
        showAlert('Please fill in all required fields', 'error');
        return false;
    }

    // Validate age
    const age = parseInt(data.age);
    if (isNaN(age) || age < 18 || age > 65) {
        showAlert('Age must be between 18 and 65', 'error');
        return false;
    }

    // Validate state
    if (data.state.trim().length < 2) {
        showAlert('Please enter a valid state name', 'error');
        return false;
    }

    return true;
}

/**
 * Display search results
 */
function displayResults(jobs, userData) {
    // Store jobs globally for modal access
    currentJobs = jobs;
    
    // Clear previous results
    jobsGrid.innerHTML = '';
    noResults.style.display = 'none';
    errorMessage.style.display = 'none';

    if (jobs.length === 0) {
        // Show no results message
        noResults.style.display = 'block';
        jobsGrid.style.display = 'none';
        resultCount.style.display = 'none';
    } else {
        // Display job cards
        jobsGrid.style.display = 'grid';
        resultCount.style.display = 'block';
        resultCount.innerHTML = `
            <strong>Found ${jobs.length} matching government jobs for you!</strong>
            <span style="margin-left: 10px; color: #6b7280;">Age: ${userData.age} | 
            Qualification: ${userData.qualification} | 
            State: ${userData.state}</span>
        `;

        jobs.forEach((job, index) => {
            const jobCard = createJobCard(job, index);
            jobsGrid.appendChild(jobCard);
        });

        // Animate cards
        const cards = jobsGrid.querySelectorAll('.job-card');
        cards.forEach((card, index) => {
            card.style.animation = `slideUp 0.5s ease ${index * 0.05}s forwards`;
        });
    }
}

/**
 * Get status display information based on job status
 * Returns emoji, text, and CSS class for the status badge
 */
function getStatusInfo(status) {
    const statusMap = {
        'Form Open': {
            emoji: '🟢',
            text: 'Form Open',
            class: 'status-open'
        },
        'Coming Soon': {
            emoji: '🔴',
            text: 'Coming Soon',
            class: 'status-coming-soon'
        },
        'Closed': {
            emoji: '⚪',
            text: 'Closed',
            class: 'status-closed'
        }
    };
    
    return statusMap[status] || statusMap['Coming Soon'];
}

/**
 * Create a job card element
 */
function createJobCard(job, index) {
    const card = document.createElement('div');
    card.className = 'job-card';
    
    // Determine urgency class
    const urgencyClass = job.days_until_deadline && job.days_until_deadline <= 7 ? 'countdown-urgent' : 'countdown-normal';
    
    // Get status display info
    const statusInfo = getStatusInfo(job.status);
    
    card.innerHTML = `
        <div class="job-header">
            <h3>${escapeHtml(job.title)}</h3>
            <div class="badge-container">
                ${statusInfo ? `
                    <div class="badge-status ${statusInfo.class}">
                        <span class="badge-status-icon">${statusInfo.emoji}</span>
                        <span class="badge-status-text">${statusInfo.text}</span>
                    </div>
                ` : ''}
                ${job.confidence_badge ? `
                    <div class="badge-confidence ${job.confidence_level ? job.confidence_level.toLowerCase() : 'unverified'}">
                        <span class="badge-icon">${job.confidence_badge}</span>
                        <span class="badge-text-confidence">${job.confidence_level || 'Unverified'}</span>
                    </div>
                ` : ''}
                ${job.is_trusted ? `
                    <div class="badge-official">
                        <span class="badge-verified">✓</span>
                        <span class="badge-text">Official Source</span>
                    </div>
                ` : ''}
            </div>
        </div>
        
        <div class="job-meta">
            ${job.source_name ? `
                <div class="job-meta-item">
                    <span class="job-meta-label">📋 Organization:</span>
                    <span class="job-meta-value">${escapeHtml(job.source_name)}</span>
                </div>
            ` : ''}
            
            ${job.age_limit ? `
                <div class="job-meta-item">
                    <span class="job-meta-label">👤 Age Limit:</span>
                    <span class="job-meta-value highlight">${escapeHtml(job.age_limit)}</span>
                </div>
            ` : ''}
            
            ${job.qualification ? `
                <div class="job-meta-item">
                    <span class="job-meta-label">🎓 Qualification:</span>
                    <span class="job-meta-value">${escapeHtml(job.qualification)}</span>
                </div>
            ` : ''}
            
            ${job.vacancies ? `
                <div class="job-meta-item">
                    <span class="job-meta-label">📊 Vacancies:</span>
                    <span class="job-meta-value">${escapeHtml(job.vacancies.toString())}</span>
                </div>
            ` : ''}
            
            ${job.salary ? `
                <div class="job-meta-item">
                    <span class="job-meta-label">💰 Salary:</span>
                    <span class="job-meta-value highlight-salary">${escapeHtml(job.salary)}</span>
                </div>
            ` : ''}
            
            ${job.last_date ? `
                <div class="job-meta-item">
                    <span class="job-meta-label">📅 Last Date:</span>
                    <span class="job-meta-value">${escapeHtml(job.last_date)}</span>
                </div>
            ` : ''}
        </div>
        
        ${job.countdown_text ? `
            <div class="countdown-section">
                <span class="countdown-badge ${urgencyClass}">⏰ ${escapeHtml(job.countdown_text)}</span>
            </div>
        ` : ''}
        
        <div class="job-actions">
            <button 
                class="btn-details"
                onclick="showJobDetailsModal(currentJobs[${index}])"
            >
                ℹ️ Details
            </button>
            ${job.apply_link ? `
                <a 
                    href="${escapeHtml(job.apply_link)}" 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    class="btn-apply"
                >
                    Apply Now →
                </a>
            ` : ''}
        </div>
    `;
    return card;
}

/**
 * Display error message
 */
function displayError(error) {
    errorMessage.innerHTML = `<strong>⚠️ Error:</strong> ${escapeHtml(error)}`;
    errorMessage.style.display = 'block';
    jobsGrid.style.display = 'none';
    noResults.style.display = 'none';
    resultCount.style.display = 'none';
}

/**
 * Reset search form
 */
function resetSearch() {
    jobSearchForm.reset();
    resultsSection.style.display = 'none';
    jobsGrid.innerHTML = '';
    
    // Scroll back to form
    document.querySelector('.form-section').scrollIntoView({ behavior: 'smooth' });
    
    // Focus on first input
    document.getElementById('age').focus();
}

/**
 * Filter jobs by status (Form Open, Coming Soon, Closed)
 */
function filterJobsByStatus() {
    const filterSelect = document.getElementById('statusFilter');
    const selectedStatus = filterSelect.value;
    
    // If no filter selected, show all jobs
    if (!selectedStatus) {
        displayJobs(currentJobs);
        return;
    }
    
    // Filter jobs by selected status
    const filteredJobs = currentJobs.filter(job => job.status === selectedStatus);
    
    // Display filtered results
    if (filteredJobs.length === 0) {
        jobsGrid.innerHTML = '';
        jobsGrid.style.display = 'none';
        resultCount.innerHTML = `<strong>No jobs found with status: ${selectedStatus}</strong>`;
        resultCount.style.display = 'block';
    } else {
        displayJobs(filteredJobs);
    }
}

/**
 * Display filtered jobs in the grid
 */
function displayJobs(jobs) {
    jobsGrid.innerHTML = '';
    jobsGrid.style.display = 'grid';
    resultCount.style.display = 'block';
    
    const statusCounts = {
        'Form Open': 0,
        'Coming Soon': 0,
        'Closed': 0
    };
    
    // Count jobs by status
    currentJobs.forEach(job => {
        if (statusCounts[job.status] !== undefined) {
            statusCounts[job.status]++;
        }
    });
    
    resultCount.innerHTML = `
        <strong>Displaying ${jobs.length} jobs</strong>
        <span style="margin-left: 20px; color: #6b7280; font-size: 0.9rem;">
            🟢 Form Open: ${statusCounts['Form Open']} | 
            🔴 Coming Soon: ${statusCounts['Coming Soon']} | 
            ⚪ Closed: ${statusCounts['Closed']}
        </span>
    `;
    
    jobs.forEach((job, index) => {
        const jobCard = createJobCard(job, index);
        jobsGrid.appendChild(jobCard);
    });
    
    // Animate cards
    const cards = jobsGrid.querySelectorAll('.job-card');
    cards.forEach((card, index) => {
        card.style.animation = `slideUp 0.5s ease ${index * 0.05}s forwards`;
    });
}

/**
 * Show alert message
 */
function showAlert(message, type = 'info') {
    // Create a simple alert by updating error message temporarily
    errorMessage.innerHTML = `<strong>${type === 'error' ? '❌' : 'ℹ️'} ${message}</strong>`;
    errorMessage.style.display = 'block';
    
    // Scroll to error
    resultsSection.style.display = 'block';
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth' });
    }, 100);
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        errorMessage.style.display = 'none';
        resultsSection.style.display = 'none';
    }, 5000);
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Format date from various formats to readable format
 */
function formatDate(dateString) {
    if (!dateString) return '';
    
    try {
        const date = new Date(dateString);
        if (isNaN(date)) return dateString;
        
        return date.toLocaleDateString('en-IN', {
            day: 'numeric',
            month: 'short',
            year: 'numeric'
        });
    } catch {
        return dateString;
    }
}

/**
 * Debounce function for input handlers
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Display job details in modal
 */
function showJobDetailsModal(job) {
    // Validate job object
    if (!job || typeof job !== 'object') {
        console.error('Invalid job object:', job);
        showAlert('Error loading job details. Please try again.', 'error');
        return;
    }
    
    // Close any existing modal
    const existingModal = document.getElementById('jobDetailsModal');
    if (existingModal) {
        existingModal.remove();
    }
    
    // Create modal overlay
    const modalOverlay = document.createElement('div');
    modalOverlay.className = 'modal-overlay';
    modalOverlay.id = 'jobDetailsModal';
    
    modalOverlay.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h2>${escapeHtml(job.title)}</h2>
                <button class="modal-close" onclick="closeJobDetailsModal()">✕</button>
            </div>
            
            <div class="modal-body">
                <div class="details-grid">
                    <div class="detail-section">
                        <h3>📋 Basic Information</h3>
                        <div class="detail-item">
                            <span class="detail-label">Department:</span>
                            <span class="detail-value">${escapeHtml(job.department || 'N/A')}</span>
                        </div>
                        <div class="detail-item">
                            <span class="detail-label">Vacancies:</span>
                            <span class="detail-value">${escapeHtml((job.vacancies || 'N/A').toString())}</span>
                        </div>
                        <div class="detail-item">
                            <span class="detail-label">Salary:</span>
                            <span class="detail-value highlight-salary">${escapeHtml(job.salary || 'N/A')}</span>
                        </div>
                    </div>
                    
                    <div class="detail-section">
                        <h3>👤 Eligibility Criteria</h3>
                        <div class="detail-item">
                            <span class="detail-label">Age Limit:</span>
                            <span class="detail-value">${escapeHtml(job.age_limit || 'N/A')}</span>
                        </div>
                        <div class="detail-item">
                            <span class="detail-label">Qualification:</span>
                            <span class="detail-value">${escapeHtml(job.qualification || 'N/A')}</span>
                        </div>
                        <div class="detail-item">
                            <span class="detail-label">Application Deadline:</span>
                            <span class="detail-value">${escapeHtml(job.last_date || 'N/A')}</span>
                        </div>
                    </div>
                    
                    <div class="detail-section full-width">
                        <h3>📝 Job Description</h3>
                        <p>${escapeHtml(job.description || 'No description available')}</p>
                    </div>
                    
                    <div class="detail-section full-width">
                        <h3>✅ Required Eligibility</h3>
                        <p>${escapeHtml(job.eligibility || 'Please refer official notification for eligibility details')}</p>
                    </div>
                </div>
            </div>
            
            <div class="modal-footer">
                <a 
                    href="${escapeHtml(job.apply_link)}" 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    class="btn-apply-modal"
                >
                    🔗 Apply Now on Official Website
                </a>
                <button class="btn-close-modal" onclick="closeJobDetailsModal()">Close</button>
            </div>
        </div>
    `;
    
    document.body.appendChild(modalOverlay);
    
    // Close on overlay click
    modalOverlay.addEventListener('click', (e) => {
        if (e.target === modalOverlay) {
            closeJobDetailsModal();
        }
    });
    
    // Close on Escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeJobDetailsModal();
        }
    });
}

/**
 * Close job details modal
 */
function closeJobDetailsModal() {
    const modal = document.getElementById('jobDetailsModal');
    if (modal) {
        modal.style.animation = 'fadeOut 0.3s ease';
        setTimeout(() => {
            modal.remove();
        }, 300);
    }
}

console.log('✅ Government Jobs Finder loaded successfully!');
console.log('Ready to search for government jobs...');
