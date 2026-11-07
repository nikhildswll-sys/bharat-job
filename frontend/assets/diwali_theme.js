/**
 * RozgarOne - Realistic Diwali Festival System (3-Day Special)
 * High-performance, clutter-free celebration.
 * Features: Pure canvas sparkler welcome burst, 72-hour timer, and zero screen obstruction.
 */

(function () {
    // 1. Precise 3-Day Window Logic (72 Hours)
    const DIWALI_KEY = 'rozgar_diwali_festive_v2';
    const THREE_DAYS_MS = 3 * 24 * 60 * 60 * 1000;
    const now = Date.now();

    let launchTime = parseInt(localStorage.getItem(DIWALI_KEY) || '0', 10);
    if (!launchTime) {
        launchTime = now;
        localStorage.setItem(DIWALI_KEY, launchTime.toString());
    }

    // Check if 3 days (72 hours) have elapsed
    if (now - launchTime > THREE_DAYS_MS) {
        // Automatically cleanup & hide festive elements
        const banner = document.getElementById('diwaliGrandBanner');
        const toran = document.getElementById('diwaliToran');
        if (banner) banner.style.display = 'none';
        if (toran) toran.style.display = 'none';
        return;
    }

    // 2. High-Performance Canvas Phuljhadi (Sparkler) Welcome Burst on Page Load
    function triggerWelcomeSparklers() {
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

        const colors = ['#f59e0b', '#fbbf24', '#ffffff', '#ffd700', '#ea580c', '#fde047'];
        const particles = [];

        // 2 Natural firework burst points at top left & top right
        const origins = [
            { x: width * 0.25, y: height * 0.18 },
            { x: width * 0.75, y: height * 0.18 }
        ];

        origins.forEach(origin => {
            for (let i = 0; i < 35; i++) {
                const angle = Math.random() * Math.PI * 2;
                const speed = 1.5 + Math.random() * 5.5;
                particles.push({
                    x: origin.x,
                    y: origin.y,
                    vx: Math.cos(angle) * speed,
                    vy: Math.sin(angle) * speed - 1.2,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    radius: 1.2 + Math.random() * 2.2,
                    alpha: 1,
                    decay: 0.015 + Math.random() * 0.018,
                    gravity: 0.07
                });
            }
        });

        let frameId;
        const start = Date.now();

        function render() {
            const elapsed = Date.now() - start;
            if (elapsed > 4000 || particles.length === 0) {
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
                ctx.shadowBlur = 6;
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
        document.addEventListener('DOMContentLoaded', triggerWelcomeSparklers);
    } else {
        triggerWelcomeSparklers();
    }
})();
