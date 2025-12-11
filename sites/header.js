// Function to set active menu item based on current page
function setActiveMenuItem() {
    // Get the current page filename
    const currentPage = window.location.pathname.split('/').pop() || 'index.html';
    
    // Remove all active classes
    const menuItems = document.querySelectorAll('nav a');
    menuItems.forEach(item => item.classList.remove('active'));
    
    // Map page names to menu items
    const pageMap = {
        'index.html': 'home',
        'ranking.html': 'ranking',
        'info-news.html': 'info-news'
    };
    
    // Find the current page in the map
    const currentPageKey = Object.keys(pageMap).find(key => 
        currentPage === key || currentPage.endsWith(key)
    );
    
    if (currentPageKey) {
        const menuItem = document.querySelector(`nav a[data-page="${pageMap[currentPageKey]}"]`);
        if (menuItem) {
            menuItem.classList.add('active');
        }
    } else if (currentPage === '' || currentPage === 'index.html' || currentPage.endsWith('/')) {
        // Default to home if no match
        const homeItem = document.querySelector('nav a[data-page="home"]');
        if (homeItem) {
            homeItem.classList.add('active');
        }
    }
}

// Run when DOM is loaded
document.addEventListener('DOMContentLoaded', setActiveMenuItem);
