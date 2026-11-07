/**
 * RozgarOne - 3-Day Diwali Celebration Theme System
 * Automatically active for 3 days (Nov 7, 2026 to Nov 10, 2026)
 * Features: Festive Top Banner, Fairy Lights, Bottom Glowing Diyas, Switcher 4-Corner Lamps, and Welcome Sparkles
 */

(function () {
    // 1. Check 3-Day Expiry Window
    const DIWALI_EXPIRY_DATE = new Date('2026-11-10T23:59:59+05:30').getTime();
    const now = Date.now();

    // Check / initialize 3-day local window
    let firstVisit = parseInt(localStorage.getItem('rozgar_diwali_seen_ts') || '0', 10);
    if (!firstVisit) {
        firstVisit = now;
        localStorage.setItem('rozgar_diwali_seen_ts', now.toString());
    }

    const threeDaysMs = 3 * 24 * 60 * 60 * 1000;
    const isPastThreeDays = (now > (firstVisit + threeDaysMs)) && (now > DIWALI_EXPIRY_DATE);

    if (isPastThreeDays) {
        // Automatically cleanup and exit after 3 days
        return;
    }

    // 2. Load CSS if not already loaded
    if (!document.getElementById('diwali-theme-css')) {
        const link = document.createElement('link');
        link.id = 'diwali-theme-css';
        link.rel = 'stylesheet';
        link.href = 'assets/diwali_theme.css';
        document.head.appendChild(link);
    }

    function initDiwaliTheme() {
        // A. Inject Sitewide Top Greeting Banner (unless dismissed in this session)
        if (!sessionStorage.getItem('rozgar_diwali_banner_closed')) {
            const banner = document.createElement('div');
            banner.id = 'diwaliTopBanner';
            banner.className = 'diwali-top-banner';
            banner.innerHTML = `
                <div class="diwali-banner-content">
                    <div class="diwali-banner-text">
                        <span style="font-size: 16px;">🪔</span>
                        <span><strong>शुभ दीपावली!</strong> RozgarOne परिवार की ओर से आप सभी को दिवाली की हार्दिक शुभकामनाएं ✨ Happy Diwali 2026! 🎇</span>
                    </div>
                    <button class="diwali-banner-dismiss" id="closeDiwaliBanner" title="Dismiss" aria-label="Close Diwali Banner">✕</button>
                </div>
            `;
            document.body.insertBefore(banner, document.body.firstChild);

            document.getElementById('closeDiwaliBanner')?.addEventListener('click', function () {
                banner.style.transition = 'all 0.3s ease';
                banner.style.opacity = '0';
                banner.style.maxHeight = '0';
                setTimeout(() => banner.remove(), 300);
                sessionStorage.setItem('rozgar_diwali_banner_closed', '1');
            });
        }

        // B. Inject Hanging Fairy Lights Garland
        if (!document.getElementById('diwaliFairyLights')) {
            const lights = document.createElement('div');
            lights.id = 'diwaliFairyLights';
            lights.className = 'diwali-fairy-lights';
            let bulbsHtml = '';
            for (let i = 0; i < 28; i++) {
                bulbsHtml += '<div class="diwali-bulb"></div>';
            }
            lights.innerHTML = bulbsHtml;
            const topTarget = document.getElementById('diwaliTopBanner') || document.body.firstChild;
            if (topTarget && topTarget.parentNode) {
                topTarget.parentNode.insertBefore(lights, topTarget.nextSibling);
            }
        }

        // C. Inject Floating Corner Diyas (Bottom Left & Right)
        if (!document.getElementById('diwaliFloatingDiyaLeft')) {
            const leftDiya = document.createElement('div');
            leftDiya.id = 'diwaliFloatingDiyaLeft';
            leftDiya.className = 'diwali-floating-diya diwali-diya-left';
            leftDiya.innerHTML = `<span style="font-size: 18px;" class="diwali-flame">🪔</span><span class="diwali-text-label">शुभ दीपावली</span>`;
            leftDiya.title = 'Happy Diwali 2026! RozgarOne wishes you success & prosperity.';
            leftDiya.addEventListener('click', () => triggerDiwaliSparkles(50));
            document.body.appendChild(leftDiya);
        }

        if (!document.getElementById('diwaliFloatingDiyaRight')) {
            const rightDiya = document.createElement('div');
            rightDiya.id = 'diwaliFloatingDiyaRight';
            rightDiya.className = 'diwali-floating-diya diwali-diya-right';
            rightDiya.innerHTML = `<span class="diwali-text-label">Happy Diwali</span><span style="font-size: 18px;" class="diwali-flame">🪔</span>`;
            rightDiya.title = 'Click for festive sparkles!';
            rightDiya.addEventListener('click', () => triggerDiwaliSparkles(50));
            document.body.appendChild(rightDiya);
        }

        // D. Trigger Welcome Celebration Sparklers (runs for 4.5 seconds then smoothly removes)
        triggerDiwaliSparkles(35);
    }

    // 3. High Performance Canvas Festive Sparkles / Fireworks
    function triggerDiwaliSparkles(particleCount) {
        let canvas = document.getElementById('diwaliSparkleCanvas');
        if (!canvas) {
            canvas = document.createElement('canvas');
            canvas.id = 'diwaliSparkleCanvas';
            canvas.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:99999;';
            document.body.appendChild(canvas);
        }

        const ctx = canvas.getContext('2d');
        let width = canvas.width = window.innerWidth;
        let height = canvas.height = window.innerHeight;

        const handleResize = () => {
            width = canvas.width = window.innerWidth;
            height = canvas.height = window.innerHeight;
        };
        window.addEventListener('resize', handleResize);

        const colors = ['#f59e0b', '#ef4444', '#fbbf24', '#ec4899', '#10b981', '#ffffff', '#ffd700'];
        const particles = [];

        // Create initial bursts from 2 festive origin points (top corners / center)
        const origins = [
            { x: width * 0.25, y: height * 0.2 },
            { x: width * 0.5, y: height * 0.15 },
            { x: width * 0.75, y: height * 0.2 }
        ];

        origins.forEach(origin => {
            for (let i = 0; i < (particleCount || 30); i++) {
                const angle = Math.random() * Math.PI * 2;
                const speed = 1.5 + Math.random() * 5.5;
                particles.push({
                    x: origin.x,
                    y: origin.y,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed - 1.5,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    radius: 1.5 + Math.random() * 2.5,
                    alpha: 1,
                    decay: 0.012 + Math.random() * 0.018,
                    gravity: 0.08
                });
            }
        });

        let animationFrameId;
        const startTime = Date.now();
        const duration = 4500; // 4.5 seconds auto-fade

        function render() {
            const elapsed = Date.now() - startTime;
            if (elapsed > duration || particles.length === 0) {
                // Done - clean up completely
                cancelAnimationFrame(animationFrameId);
                window.removeEventListener('resize', handleResize);
                canvas.style.transition = 'opacity 0.6s ease';
                canvas.style.opacity = '0';
                setTimeout(() => canvas.remove(), 600);
                return;
            }

            ctx.clearRect(0, 0, width, height);

            for (let i = particles.length - 1; i >= 0; i--) {
                const p = particles[i];
                p.x += p.vx;
                p.y += p.vy;
                p.vy += p.gravity;
                p.vx *= 0.98;
                p.alpha -= p.decay;

                if (p.alpha <= 0) {
                    particles.splice(i, 1);
                    continue;
                }

                ctx.save();
                ctx.globalAlpha = Math.max(0, p.alpha);
                ctx.fillStyle = p.color;
                ctx.shadowColor = p.color;
                ctx.shadowBlur = 8;
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
                ctx.fill();
                ctx.restore();
            }

            animationFrameId = requestAnimationFrame(render);
        }

        render();
    }

    // Run when DOM is ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initDiwaliTheme);
    } else {
        initDiwaliTheme();
    }
})();
