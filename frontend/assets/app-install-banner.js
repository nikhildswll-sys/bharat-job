/**
 * RozgarOne App Install Banner & Service Worker Registrar
 */
(function() {
    // 1. Register Service Worker with active update checking
    if ('serviceWorker' in navigator) {
        window.addEventListener('load', () => {
            navigator.serviceWorker.register('/service-worker.js')
                .then((registration) => {
                    registration.update().catch(() => {});
                })
                .catch(() => {});
        });
    }

    // 2. Handle PWA BeforeInstallPrompt
    let deferredPrompt = null;
    const isStandalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;

    if (isStandalone) {
        // App is already installed and running standalone
        return;
    }

    window.addEventListener('beforeinstallprompt', (e) => {
        // Prevent default mini-infobar
        e.preventDefault();
        deferredPrompt = e;
        showInstallBanner();
    });

    function showInstallBanner() {
        if (sessionStorage.getItem('rozgar_install_dismissed')) return;
        if (document.getElementById('rozgarAppInstallBanner')) return;

        document.body.classList.add('has-install-banner');
        window.dispatchEvent(new CustomEvent('rozgar-banner-toggled', { detail: { open: true } }));

        const banner = document.createElement('div');
        banner.id = 'rozgarAppInstallBanner';
        banner.className = 'fixed bottom-3 left-3 right-3 sm:left-auto sm:right-6 sm:w-80 z-50 bg-gradient-to-r from-slate-900 via-blue-950 to-slate-900 text-white p-3.5 sm:p-4 rounded-2xl shadow-2xl border border-blue-500/40 backdrop-blur-md transition-all duration-300 animate-bounce-once';
        banner.innerHTML = `
            <div class="flex items-start gap-3">
                <img src="/assets/icon-96x96.png" alt="RozgarOne App" class="w-11 h-11 rounded-xl shadow-md shrink-0 border border-blue-400/30">
                <div class="flex-1 min-w-0">
                    <div class="flex items-center justify-between">
                        <span class="text-[10px] font-black uppercase tracking-wider text-amber-400">Official Web App</span>
                        <button onclick="dismissInstallBanner()" class="text-slate-200 hover:text-white bg-white/10 hover:bg-white/25 active:scale-90 w-7 h-7 rounded-full flex items-center justify-center text-lg leading-none transition-all cursor-pointer shrink-0" aria-label="Close" title="Close">&times;</button>
                    </div>
                    <h4 class="text-xs sm:text-sm font-black text-white leading-tight mt-0.5">
                        Get RozgarOne App
                    </h4>
                    <p class="text-[11px] text-slate-300 leading-snug mt-1">
                        Instant exam alerts, admit card slips &amp; daily e-paper on your phone.
                    </p>
                    <div class="mt-2.5">
                        <button id="pwaInstallBtn" class="w-full bg-blue-600 hover:bg-blue-700 text-white font-extrabold text-xs py-2 px-4 rounded-xl shadow-xs text-center transition-transform active:scale-95 flex items-center justify-center gap-1.5 cursor-pointer">
                            <span>📲</span>
                            <span>Install App (Free)</span>
                        </button>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(banner);

        const btn = document.getElementById('pwaInstallBtn');
        if (btn) {
            btn.addEventListener('click', () => {
                if (deferredPrompt) {
                    deferredPrompt.prompt();
                    deferredPrompt.userChoice.then((choiceResult) => {
                        if (choiceResult.outcome === 'accepted') {
                            dismissInstallBanner();
                        }
                        deferredPrompt = null;
                    });
                } else {
                    window.location.href = '/download-app.html';
                }
            });
        }
    }

    window.dismissInstallBanner = function() {
        const b = document.getElementById('rozgarAppInstallBanner');
        if (b) b.remove();
        document.body.classList.remove('has-install-banner');
        window.dispatchEvent(new CustomEvent('rozgar-banner-toggled', { detail: { open: false } }));
        sessionStorage.setItem('rozgar_install_dismissed', 'true');
    };
})();
