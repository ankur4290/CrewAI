// Global utility functions
function showLoading(button) {
    button.classList.add('loading');
    button.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
    button.disabled = true;
}

function hideLoading(button, originalText) {
    button.classList.remove('loading');
    button.innerHTML = originalText;
    button.disabled = false;
}

// Form submission handlers
document.addEventListener('DOMContentLoaded', function() {
    // Handle generate content form
    const generateForm = document.querySelector('form[action*="generate_content"]');
    if (generateForm) {
        generateForm.addEventListener('submit', function(e) {
            const button = this.querySelector('button[type="submit"]');
            showLoading(button);
        });
    }

    // Handle schedule posts form
    const scheduleForm = document.querySelector('form[action*="schedule_posts"]');
    if (scheduleForm) {
        scheduleForm.addEventListener('submit', function(e) {
            const button = this.querySelector('button[type="submit"]');
            showLoading(button);
        });
    }

    // Auto-refresh analytics every 30 seconds
    if (window.location.pathname === '/analytics') {
        setInterval(function() {
            fetch('/api/analytics/summary')
                .then(response => response.json())
                .then(data => {
                    document.getElementById('totalLikes').textContent = data.total_likes;
                    document.getElementById('totalShares').textContent = data.total_shares;
                    document.getElementById('totalComments').textContent = data.total_comments;
                    document.getElementById('avgEngagement').textContent = data.avg_engagement_rate.toFixed(2) + '%';
                })
                .catch(error => console.error('Error refreshing analytics:', error));
        }, 30000);
    }

    // Auto-refresh posts list every 60 seconds on dashboard
    if (window.location.pathname === '/') {
        setInterval(function() {
            fetch('/api/posts')
                .then(response => response.json())
                .then(posts => {
                    // Update posts count if needed
                    const postsCountElement = document.querySelector('.text-primary');
                    if (postsCountElement && posts.length !== parseInt(postsCountElement.textContent)) {
                        location.reload(); // Simple refresh for now
                    }
                })
                .catch(error => console.error('Error refreshing posts:', error));
        }, 60000);
    }
});

// Toast notifications for better UX
function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toast-container') || createToastContainer();

    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type} border-0`;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;

    toastContainer.appendChild(toast);

    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();

    // Remove toast after it's hidden
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'toast-container position-fixed top-0 end-0 p-3';
    container.style.zIndex = '11';
    document.body.appendChild(container);
    return container;
}

// Confirm actions
function confirmAction(message) {
    return confirm(message);
}

// Copy to clipboard functionality
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showToast('Copied to clipboard!', 'success');
    }, function(err) {
        console.error('Could not copy text: ', err);
        showToast('Failed to copy to clipboard', 'error');
    });
}
