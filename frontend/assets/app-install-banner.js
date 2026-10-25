/**
 * RozgarOne App Install Banner & Service Worker Registrar
 */
(function() {
    // 1. Register Service Worker
    if ('serviceWorker' in navigator) {
        window.addEventListener('load', () => {
            navigator.serviceWorker.register('/service-worker.js').catch(() => {});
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

        const banner = document.createElement('div');
        banner.id = 'rozgarAppInstallBanner';
        banner.className = 'fixed bottom-3 left-3 right-3 sm:left-auto sm:right-6 sm:w-96 z-50 bg-gradient-to-r from-slate-900 via-blue-950 to-slate-900 text-white p-3.5 sm:p-4 rounded-2xl shadow-2xl border border-blue-500/40 backdrop-blur-md transition-all duration-300 animate-bounce-once';
        banner.innerHTML = `
            <div class="flex items-start gap-3">
                <img src="/assets/icon-96x96.png" alt="RozgarOne App" class="w-11 h-11 rounded-xl shadow-md shrink-0 border border-blue-400/30">
                <div class="flex-1 min-w-0">
                    <div class="flex items-center justify-between">
                        <span class="text-[10px] font-black uppercase tracking-wider text-amber-400">Official Mobile App</span>
                        <button onclick="dismissInstallBanner()" class="text-slate-400 hover:text-white p-0.5" title="Close">&times;</button>
                    </div>
                    <h4 class="text-xs sm:text-sm font-black text-white leading-tight mt-0.5">
                        Get RozgarOne App
                    </h4>
                    <p class="text-[11px] text-slate-300 leading-snug mt-1">
                        Instant exam alerts, admit card slips &amp; daily e-paper on your phone.
                    </p>
                    <div class="flex items-center gap-2 mt-2.5">
                        <button id="pwaInstallBtn" class="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-extrabold text-xs py-1.5 px-3 rounded-xl shadow-xs text-center transition-transform active:scale-95">
                            📲 Install App
                        </button>
                        <a href="/download-app.html" class="bg-slate-800 hover:bg-slate-700 text-slate-200 font-bold text-xs py-1.5 px-3 rounded-xl border border-slate-700 text-center">
                            APK (4.4 MB)
                        </a>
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
        sessionStorage.setItem('rozgar_install_dismissed', 'true');
    };
})();
