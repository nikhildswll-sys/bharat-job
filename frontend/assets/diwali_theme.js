/**
 * RozgarOne - Grand Sitewide Diwali Festival Theme (3-Day Special)
 * Transforms the entire portal into a joyous, illuminated festival celebration:
 * Toran Bandanwar, Fairy Lights, Akash Kandils, Glowing Diyas, Twinkling Stars & Fireworks.
 */

(function () {
    // 1. Precise 3-Day Window Logic (72 Hours)
    const DIWALI_KEY = 'rozgar_diwali_festive_v1';
    const THREE_DAYS_MS = 3 * 24 * 60 * 60 * 1000;
    const now = Date.now();

    let launchTime = parseInt(localStorage.getItem(DIWALI_KEY) || '0', 10);
    if (!launchTime) {
        launchTime = now;
        localStorage.setItem(DIWALI_KEY, launchTime.toString());
    }

    // Check if 3 days (72 hours) have elapsed
    if (now - launchTime > THREE_DAYS_MS) {
        // Automatically cleanup & exit
        document.body && document.body.classList.remove('diwali-festive-active');
        return;
    }

    // 2. Load CSS immediately
    if (!document.getElementById('diwali-theme-css')) {
        const link = document.createElement('link');
        link.id = 'diwali-theme-css';
        link.rel = 'stylesheet';
        link.href = '/assets/diwali_theme.css';
        document.head.appendChild(link);
    }

    function renderDiwaliPortalDecorations() {
        if (document.body) {
            document.body.classList.add('diwali-festive-active');
        }

        // A. Grand Top Festive Announcement Bar (Sticky or top of page)
        if (!document.getElementById('diwaliGrandBanner')) {
            const banner = document.createElement('div');
            banner.id = 'diwaliGrandBanner';
            banner.className = 'diwali-top-banner';
            banner.innerHTML = `
                <div class="diwali-banner-content">
                    <div class="diwali-banner-text">
                        <span style="font-size: 18px;" class="diwali-flame">🪔</span>
                        <span><strong class="diwali-gold">शुभ दीपावली 2026!</strong> RozgarOne परिवार की ओर से समस्त देशवासियों व युवाओं को दीपावली की हार्दिक शुभकामनाएं!</span>
                        <span class="diwali-gold">✨ इस दिवाली सरकारी नौकरी का संकल्प हो साकार! 🎇</span>
                        <span style="font-size: 18px;" class="diwali-flame">🪔</span>
                    </div>
                </div>
            `;
            document.body.insertBefore(banner, document.body.firstChild);
        }

        // B. Hanging Marigold & Mango Leaves Toran (Bandanwar)
        if (!document.getElementById('diwaliToran')) {
            const toran = document.createElement('div');
            toran.id = 'diwaliToran';
            toran.className = 'diwali-toran';
            const topBanner = document.getElementById('diwaliGrandBanner');
            if (topBanner && topBanner.nextSibling) {
                document.body.insertBefore(toran, topBanner.nextSibling);
            } else {
                document.body.insertBefore(toran, document.body.firstChild);
            }
        }

        // C. Hanging Fairy Lights (झालर) under Header
        if (!document.getElementById('diwaliFairyLights')) {
            const lights = document.createElement('div');
            lights.id = 'diwaliFairyLights';
            lights.className = 'diwali-fairy-lights';
            let bulbs = '';
            for (let i = 0; i < 40; i++) {
                bulbs += '<div class="diwali-bulb"></div>';
            }
            lights.innerHTML = bulbs;
            const header = document.querySelector('header') || document.getElementById('diwaliToran');
            if (header && header.nextSibling) {
                header.parentNode.insertBefore(lights, header.nextSibling);
            }
        }

        // D. Diya next to Logo in Header
        const logoBrand = document.querySelector('header a[title="RozgarOne"]') || document.querySelector('header a[href="index.html"]');
        if (logoBrand && !document.getElementById('diwaliLogoDiya')) {
            const logoDiya = document.createElement('span');
            logoDiya.id = 'diwaliLogoDiya';
            logoDiya.className = 'diwali-flame';
            logoDiya.style.cssText = 'font-size: 20px; line-height: 1; filter: drop-shadow(0 0 6px #f59e0b); margin-left: 2px;';
            logoDiya.innerHTML = '🪔';
            logoBrand.appendChild(logoDiya);
        }

        // E. Hanging Akash Kandils on Left & Right Margins (Desktop)
        if (!document.getElementById('diwaliKandilLeft')) {
            const leftKandil = document.createElement('div');
            leftKandil.id = 'diwaliKandilLeft';
            leftKandil.className = 'diwali-hanging-kandil diwali-kandil-left';
            leftKandil.innerHTML = `
                <div class="diwali-kandil-string"></div>
                <div class="diwali-kandil-body">🏮</div>
                <div style="font-size: 16px; margin-top: -6px;" class="diwali-flame">🪔</div>
            `;
            document.body.appendChild(leftKandil);
        }

        if (!document.getElementById('diwaliKandilRight')) {
            const rightKandil = document.createElement('div');
            rightKandil.id = 'diwaliKandilRight';
            rightKandil.className = 'diwali-hanging-kandil diwali-kandil-right';
            rightKandil.innerHTML = `
                <div class="diwali-kandil-string"></div>
                <div class="diwali-kandil-body">🏮</div>
                <div style="font-size: 16px; margin-top: -6px;" class="diwali-flame">🪔</div>
            `;
            document.body.appendChild(rightKandil);
        }

        // F. Floating Bottom Diyas (Left & Right)
        if (!document.getElementById('diwaliBottomDiyaLeft')) {
            const leftDiya = document.createElement('div');
            leftDiya.id = 'diwaliBottomDiyaLeft';
            leftDiya.className = 'diwali-floating-diya diwali-diya-left';
            leftDiya.innerHTML = `<span style="font-size: 20px;" class="diwali-flame">🪔</span><span class="diwali-text-label">शुभ दीपावली</span>`;
            leftDiya.title = 'Happy Diwali 2026! Click to burst festive sparklers!';
            leftDiya.addEventListener('click', () => triggerCelebrationBurst(60));
            document.body.appendChild(leftDiya);
        }

        if (!document.getElementById('diwaliBottomDiyaRight')) {
            const rightDiya = document.createElement('div');
            rightDiya.id = 'diwaliBottomDiyaRight';
            rightDiya.className = 'diwali-floating-diya diwali-diya-right';
            rightDiya.innerHTML = `<span class="diwali-text-label">Happy Diwali ✨</span><span style="font-size: 20px;" class="diwali-flame">🪔</span>`;
            rightDiya.title = 'Happy Diwali 2026! Click to burst festive sparklers!';
            rightDiya.addEventListener('click', () => triggerCelebrationBurst(60));
            document.body.appendChild(rightDiya);
        }

        // G. Ambient Twinkling Stars in Background
        for (let i = 0; i < 12; i++) {
            const star = document.createElement('span');
            star.className = 'diwali-ambient-sparkle';
            star.innerHTML = i % 2 === 0 ? '✨' : '⭐';
            star.style.top = (15 + Math.random() * 75) + 'vh';
            star.style.left = (Math.random() * 95) + 'vw';
            star.style.animationDelay = (Math.random() * 2) + 's';
            document.body.appendChild(star);
        }

        // H. Welcome Fireworks Burst on Arrival
        triggerCelebrationBurst(45);
    }

    // High Performance HTML5 Canvas Fireworks & Sparkler Burst
    function triggerCelebrationBurst(count) {
        let canvas = document.getElementById('diwaliBurstCanvas');
        if (!canvas) {
            canvas = document.createElement('canvas');
            canvas.id = 'diwaliBurstCanvas';
            canvas.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:99999;';
            document.body.appendChild(canvas);
        }

        const ctx = canvas.getContext('2d');
        let width = canvas.width = window.innerWidth;
        let height = canvas.height = window.innerHeight;

        const colors = ['#f59e0b', '#ef4444', '#fbbf24', '#ec4899', '#10b981', '#38bdf8', '#ffd700'];
        const particles = [];

        const origins = [
            { x: width * 0.2, y: height * 0.25 },
            { x: width * 0.5, y: height * 0.18 },
            { x: width * 0.8, y: height * 0.25 }
        ];

        origins.forEach(origin => {
            for (let i = 0; i < count; i++) {
                const angle = Math.random() * Math.PI * 2;
                const speed = 2 + Math.random() * 6;
                particles.push({
                    x: origin.x,
                    y: origin.y,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed - 1.8,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    radius: 1.5 + Math.random() * 2.5,
                    alpha: 1,
                    decay: 0.012 + Math.random() * 0.015,
                    gravity: 0.08
                });
            }
        });

        let frameId;
        const start = Date.now();

        function render() {
            const elapsed = Date.now() - start;
            if (elapsed > 4500 || particles.length === 0) {
                cancelAnimationFrame(frameId);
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

            frameId = requestAnimationFrame(render);
        }

        render();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', renderDiwaliPortalDecorations);
    } else {
        renderDiwaliPortalDecorations();
    }
})();
