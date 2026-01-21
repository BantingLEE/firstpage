const works = [
    {
        id: 1,
        title: "品牌视觉设计",
        category: "design",
        description: "为科技初创公司打造的品牌视觉系统",
        icon: "🎨"
    },
    {
        id: 2,
        title: "电商网站设计",
        category: "web",
        description: "现代化电商平台用户体验设计",
        icon: "🌐"
    },
    {
        id: 3,
        title: "城市风光摄影",
        category: "photo",
        description: "记录城市建筑与人文的摄影系列",
        icon: "📷"
    },
    {
        id: 4,
        title: "企业官网开发",
        category: "web",
        description: "响应式企业官方网站设计与开发",
        icon: "💻"
    },
    {
        id: 5,
        title: "产品插画设计",
        category: "design",
        description: "为移动应用创作的系列插画",
        icon: "✏️"
    },
    {
        id: 6,
        title: "人像摄影作品",
        category: "photo",
        description: "富有表现力的人像摄影集",
        icon: "📸"
    }
];

function renderWorks(filter = 'all') {
    const worksGrid = document.querySelector('.works-grid');
    const filteredWorks = filter === 'all' ? works : works.filter(work => work.category === filter);

    worksGrid.innerHTML = filteredWorks.map(work => `
        <div class="work-card fade-in" data-category="${work.category}">
            <div class="work-image">
                <span style="font-size: 4rem;">${work.icon}</span>
                <div class="work-overlay">
                    <a href="#" class="view-btn">查看详情</a>
                </div>
            </div>
            <div class="work-info">
                <h3 class="work-title">${work.title}</h3>
                <p class="work-description">${work.description}</p>
            </div>
        </div>
    `).join('');

    setTimeout(() => {
        document.querySelectorAll('.work-card').forEach(card => {
            card.classList.add('visible');
        });
    }, 100);
}

function setupFilters() {
    const filterBtns = document.querySelectorAll('.filter-btn');

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const filter = btn.dataset.filter;
            renderWorks(filter);
        });
    });
}

function setupMobileMenu() {
    const mobileBtn = document.querySelector('.mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');
    const navLinksItems = document.querySelectorAll('.nav-link');

    mobileBtn.addEventListener('click', () => {
        navLinks.classList.toggle('active');
        mobileBtn.classList.toggle('active');
    });

    navLinksItems.forEach(link => {
        link.addEventListener('click', () => {
            navLinks.classList.remove('active');
            mobileBtn.classList.remove('active');
        });
    });
}

function setupScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, observerOptions);

    const fadeElements = document.querySelectorAll('.fade-in');
    fadeElements.forEach(el => observer.observe(el));
}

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

function setupNavbarScroll() {
    const navbar = document.querySelector('.navbar');

    const handleScroll = debounce(() => {
        if (window.pageYOffset > 50) {
            navbar.style.boxShadow = '0 4px 6px -1px rgba(0, 0, 0, 0.1)';
        } else {
            navbar.style.boxShadow = 'var(--shadow-sm)';
        }
    }, 100);

    window.addEventListener('scroll', handleScroll);
}

document.addEventListener('DOMContentLoaded', () => {
    renderWorks();
    setupFilters();
    setupMobileMenu();
    setupScrollAnimations();
    setupNavbarScroll();
});
