
document.addEventListener('DOMContentLoaded', function() {

    // ---- Navbar scroll effect ----
    const navbar = document.getElementById('navbar');

    window.addEventListener('scroll', function() {
        if (navbar) {
            if (window.scrollY > 30) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        }
    });



/* =========================================
   MOBILE NAVIGATION FUNCTIONALITY
========================================= */

const hamburger = document.getElementById('hamburger');
const navLinks = document.getElementById('navLinks');

if (hamburger && navLinks) {

    const mushroomItem = navLinks.querySelector(
        ':scope > li > a[href="#"]'
    )?.parentElement;

    const mushroomLink = mushroomItem?.querySelector(':scope > a');

    // Open / Close main menu
    hamburger.addEventListener('click', function () {

        const isOpen = navLinks.classList.toggle('open');

        hamburger.classList.toggle('active', isOpen);

        hamburger.setAttribute('aria-expanded', isOpen);

    });

    // Mushrooms submenu toggle
    if (mushroomItem && mushroomLink) {

        mushroomLink.addEventListener('click', function (e) {

            if (window.innerWidth <= 768) {

                e.preventDefault();
                e.stopPropagation();

                mushroomItem.classList.toggle('open');

            }

        });

    }

    // Close menu only for actual navigation links
    navLinks.querySelectorAll('a').forEach(link => {

        link.addEventListener('click', function () {

            if (
                window.innerWidth <= 768 &&
                this !== mushroomLink
            ) {

                navLinks.classList.remove('open');
                hamburger.classList.remove('active');

                hamburger.setAttribute('aria-expanded', 'false');

                if (mushroomItem) {
                    mushroomItem.classList.remove('open');
                }

            }

        });

    });

    // Close when clicking outside
    document.addEventListener('click', function (e) {

        if (
            window.innerWidth <= 768 &&
            !navLinks.contains(e.target) &&
            !hamburger.contains(e.target)
        ) {

            navLinks.classList.remove('open');
            hamburger.classList.remove('active');

            hamburger.setAttribute('aria-expanded', 'false');

            if (mushroomItem) {
                mushroomItem.classList.remove('open');
            }

        }

    });

}


    // ---- Reveal on scroll (Intersection Observer) ----
    const revealElements = document.querySelectorAll(
        '.reveal, .reveal-left, .reveal-right, .reveal-scale'
    );

    if ('IntersectionObserver' in window) {

        const observer = new IntersectionObserver((entries) => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    entry.target.classList.add('visible');

                    observer.unobserve(entry.target);

                }

            });

        }, {
            threshold: 0.12,
            rootMargin: '0px 0px -40px 0px'
        });

        revealElements.forEach(el => observer.observe(el));

    } else {

        revealElements.forEach(el => {
            el.classList.add('visible');
        });

    }


    // ---- FAQ Accordion ----
    const faqQuestions = document.querySelectorAll('.faq-question');

    faqQuestions.forEach(btn => {

        btn.addEventListener('click', function() {

            const item = this.closest('.faq-item');

            if (!item) return;

            const isActive = item.classList.contains('active');

            const parent = item.closest('.faq-list');

            if (parent) {

                parent.querySelectorAll('.faq-item').forEach(other => {

                    if (other !== item) {
                        other.classList.remove('active');
                    }

                });

            }

            if (isActive) {
                item.classList.remove('active');
            } else {
                item.classList.add('active');
            }

        });

    });


    // ---- Testimonial Slider ----
    const track = document.getElementById('testimonialTrack');

    if (track) {

        const slides = track.querySelectorAll('.testimonial-slide');
        const nextBtn = document.getElementById('nextTestimonial');
        const prevBtn = document.getElementById('prevTestimonial');
        const sliderContainer = document.querySelector('.testimonial-slider');

        let currentSlide = 0;
        const totalSlides = slides.length;

        function goToSlide(index) {

            if (!totalSlides) return;

            currentSlide = (index + totalSlides) % totalSlides;

            track.style.transform =
                `translateX(-${currentSlide * 100}%)`;

        }

        if (nextBtn && prevBtn && totalSlides > 0) {

            nextBtn.addEventListener('click', () => {
                goToSlide(currentSlide + 1);
            });

            prevBtn.addEventListener('click', () => {
                goToSlide(currentSlide - 1);
            });

            let autoSlide = setInterval(() => {
                goToSlide(currentSlide + 1);
            }, 6000);

            if (sliderContainer) {

                sliderContainer.addEventListener('mouseenter', () => {
                    clearInterval(autoSlide);
                });

                sliderContainer.addEventListener('mouseleave', () => {

                    clearInterval(autoSlide);

                    autoSlide = setInterval(() => {
                        goToSlide(currentSlide + 1);
                    }, 6000);

                });

            }

        }

    }


    // ---- Back to Top ----
    const backToTop = document.querySelector('.back-to-top');

    if (backToTop) {

        window.addEventListener('scroll', function() {

            backToTop.classList.toggle(
                'visible',
                window.scrollY > 400
            );

        });

        backToTop.addEventListener('click', function() {

            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });

        });

    }


    // ---- Contact Form ----
    // Django handles the actual contact form submission.
    // Do not prevent the default form submission here.


    // ---- Smooth anchor scroll ----
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {

        anchor.addEventListener('click', function(e) {

            const targetId = this.getAttribute('href');

            if (!targetId || targetId === '#') return;

            const target = document.querySelector(targetId);

            if (target) {

                e.preventDefault();

                const offset = 80;

                const top =
                    target.getBoundingClientRect().top +
                    window.pageYOffset -
                    offset;

                window.scrollTo({
                    top: top,
                    behavior: 'smooth'
                });

            }

        });

    });

});


// =====================================================
// GALLERY DATA
// =====================================================

const galleryData = [

    {
        id: 1,
        category: 'farm',
        title: 'Morning Harvest',
        desc: 'Fresh organic vegetables picked at dawn.',
        image: 'https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=600&h=400&fit=crop',
        badge: 'Organic'
    },

    {
        id: 2,
        category: 'mushrooms',
        title: 'Shiitake Logs',
        desc: 'Premium shiitake mushrooms grown on oak logs.',
        image: 'https://images.unsplash.com/photo-1587590227264-0ac64ce63ce4?w=600&h=400&fit=crop',
        badge: 'Premium'
    },

    {
        id: 3,
        category: 'team',
        title: 'Our Farming Team',
        desc: 'The passionate people behind every harvest.',
        image: 'https://images.unsplash.com/photo-1581578731548-c64695cc6952?w=600&h=400&fit=crop',
        badge: 'People'
    },

    {
        id: 4,
        category: 'delivery',
        title: 'Farm-to-Table',
        desc: 'Fresh produce delivered straight to your door.',
        image: 'https://images.unsplash.com/photo-1566576912321-d58ddd7a6088?w=600&h=400&fit=crop',
        badge: 'Fast'
    },

    {
        id: 5,
        category: 'farm',
        title: 'Greenhouse Greens',
        desc: 'Lush greens thriving in our controlled environment.',
        image: 'https://images.unsplash.com/photo-1523348837708-15c4ad09bee0?w=600&h=400&fit=crop',
        badge: 'Sustainable'
    },

    {
        id: 6,
        category: 'mushrooms',
        title: 'Oyster Mushrooms',
        desc: 'Delicate oyster mushrooms ready for harvest.',
        image: 'https://images.unsplash.com/photo-1595179368675-daa49db4b0e8?w=600&h=400&fit=crop',
        badge: 'Fresh'
    },

    {
        id: 7,
        category: 'team',
        title: 'Workshop Day',
        desc: 'Team members learning new cultivation techniques.',
        image: 'https://images.unsplash.com/photo-1524178232363-1fb2b075b655?w=600&h=400&fit=crop',
        badge: 'Education'
    },

    {
        id: 8,
        category: 'delivery',
        title: 'Eco-Friendly Packaging',
        desc: 'Sustainable packaging for all our deliveries.',
        image: 'https://images.unsplash.com/photo-1589462135915-faa63b49e579?w=600&h=400&fit=crop',
        badge: 'Green'
    },

    {
        id: 9,
        category: 'farm',
        title: 'Sunflower Fields',
        desc: 'Golden sunflowers brightening the farm landscape.',
        image: 'https://images.unsplash.com/photo-1566305977571-5666677c6df8?w=600&h=400&fit=crop',
        badge: 'Scenic'
    },

    {
        id: 10,
        category: 'mushrooms',
        title: 'Mushroom Spawning',
        desc: 'Inoculating substrate with high-quality spawn.',
        image: 'https://images.unsplash.com/photo-1587580126398-0277cf1f0e45?w=600&h=400&fit=crop',
        badge: 'Process'
    }

];


// =====================================================
// GALLERY RENDER
// =====================================================

const grid = document.getElementById('galleryGrid');
const noResults = document.getElementById('noResults');

const categories = document.querySelectorAll(
    '#categoryFilter span'
);


function renderGallery(category = 'all') {

    if (!grid) return;

    const filtered = category === 'all'
        ? galleryData
        : galleryData.filter(item => item.category === category);

    if (noResults) {

        noResults.classList.toggle(
            'visible',
            filtered.length === 0
        );

    }

    let html = '';

    filtered.forEach(item => {

        html += `
            <div class="gallery-item" data-category="${item.category}">

                <img
                    src="${item.image}"
                    alt="${item.title}"
                    loading="lazy"
                >

                <div class="info">

                    <h4>${item.title}</h4>

                    <p>${item.desc}</p>

                    <span class="badge">${item.badge}</span>

                </div>

            </div>
        `;

    });

    grid.innerHTML = html;

}


// =====================================================
// GALLERY CATEGORY FILTER
// =====================================================

if (grid) {

    categories.forEach(btn => {

        btn.addEventListener('click', function() {

            categories.forEach(item => {
                item.classList.remove('active');
            });

            this.classList.add('active');

            renderGallery(this.dataset.category);

        });

    });

    renderGallery('all');

}
