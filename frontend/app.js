window.SARKARI_SLUG_ORDER = window.SARKARI_SLUG_ORDER || {"admit_cards": ["mpesb-sub-inspector-subedar-sep26", "bank-of-baroda-so-august26", "rrb-alp-cen-01-2026", "uppsc-various-june23", "up-special-tet-exam", "ssc-junior-engineer-2026", "upsssc-pet-exam-jun26", "bseb-stet-august26", "railway-rrb-junior-engineer-cen-04-2026", "nicl-assistant-july26", "mrxs93fc", "ibps-so-16th-june26", "mppsc-adpo-2026", "rrb-alp-cen-01-2025", "sbi-clerk-backlog-aug26", "bseb-stet-august26", "uiic-ao-sep26", "jac-jhtet-2026", "aai-manager-junior-executive-july26", "rajasthan-high-court-july26", "delhi-hc-hjs-july26", "ssc-cgl-2026", "bpsc-72-pre-exam-2026", "upcisb-various-post-may26", "rrb-section-controller-03-2026", "skau-non-teaching-post-july26", "railway-rrb-junior-engineer-cen-04-2026", "rrb-technician-cen-02-2026", "ibps-clerk-16th-august26", "ssc-chsl-2026-sep", "ssc-cpo-si-capf-2026", "ssc-junior-engineer-2026", "delhi-hc-jja-restorer-feb26", "uppsc-atp-november25", "chhattisgarh-set-jul26"], "results": ["isro-various-post-jul26", "up-police-home-guard-02-2025", "ccl-various-post-july26", "ssc-gd-2025-exam-2026", "ibps-so-16th-june26", "upsc-cds-ii-exam-2026", "sbi-clerk-backlog-aug26", "uppsc-lt-grade-teacher-2025", "ibps-so-16th-june26", "sbi-po-june26", "up-police-constable-jan26", "ssb-hc-ministerial-jul21", "upsc-nda-ii-exam-2026", "upsc-cpf-ac-2024", "rajasthan-rpsc-senior-teacher-07-2025", "dsssb-latest-result", "up-board-exam-2027", "upsssc-moharir-07-2022", "upsssc-cane-13-exam-2026", "india-post-gds-july2026", "aiims-norcet-11th-july26", "csbc-bihar-constable-special-01-2026", "nicl-assistant-july26", "rrb-isolated-cen-08-2025", "ssc-stenographer-2025", "ssc-chsl-2025", "ssc-mts-2025", "uptet-november-2021", "MHA_IB_MTS_Final_Result_05102026.pdf", "upsssc-forest-10-2023", "up-police-home-guard-02-2025", "rrb-alp-cen-01-2025", "upsssc-enforcement-04-2023", "upsssc-havaldar-11-exam-2026", "upsssc-10-exam-2026"], "answer_keys": ["rrb-section-controller-03-2026", "rrb-technician-cen-02-2026", "ssc-selection-post-14th-2026", "mpesb-group2-subgroup-4-aug26", "rajasthan-set-jun", "uttarakhand-utet-2026", "nbe-various-post-june26", "upsssc-forest-guard-12-exam-2026", "upsssc-paramedical-fsl-15-exam-2026", "indian-airforce-agniveervayu-02-2027", "indian-air-force-medical-assistant", "upessc-principal-02-2026", "isro-various-post-jul26", "rrb-ntpc-ug-07-2025", "patna-high-court-july26", "ssc-stenographer-2026", "upsssc-pharmaceutical-01-2024", "upsssc-excise-constable-08-exam2026", "ssc-jht-2026", "bsf-hcmin-asisteno-june24", "mpesb-group2-sub1-krashi-vistar", "nta-aiapget-admissions-july26", "rssb-computer-instructor-07-2026", "upsc-cds-ii-exam-2026", "upsc-nda-ii-exam-2026", "upsssc-teacher-03-exam-2026", "upsssc-asst-boring-tech-04-2026", "dsssb-admit-card-download", "nta-ugc-net-june-2026", "rrb-group-d-cen-09-2025", "rpsc-apo-june26", "nta-aiapget-admissions-july26", "htet-dec-2025", "bsnl-jto-2026", "nta-csir-net-june2026"], "latest_jobs": ["uppsc-ro-aro-jun26", "upessc-up-tgt-07-2026", "upessc-up-headmaster-09-2026", "lic-hfl-apprentice-oct26", "upessc-up-principal-08-2026", "nwr-rrc-jaipur-apprentices-04-2026", "bhel-artisan-various-trade-oct26", "upsssc-23-exam-2026", "rrb-station-master-08-26", "sci-court-master-oct26", "icsil-data-entry-operator-deo-oct26", "cwc-am-je-oct26", "upsssc-lower-pcs-26-exam-oct26", "mpesb-mpp-constable-driver-oct26", "supreme-court-of-india-jca-oct26", "upessc-up-primary-teacher-05-2026", "railway-rrb-ntpc-ug-level-07-2026", "army-tes-57th-oct26", "bpsc-tre-4-2026", "railway-rrb-paramedical-cen-05-2026", "up-anganwadi-worker", "sci-senior-personal-assistant-oct26", "mpesb-group-3-sub-engineer-august26", "delhi-dsssb-advt-no-05-2026", "upsssc-cje-electrical-adv-25-exam", "upsssc-junior-engg-adv-24-exam", "nta-ugc-net-december2026", "nta-csir-ugc-net-dec2026", "army-tgc-145-sep26", "rrb-ntpc-graduate-cen-06-2026", "nicl-ao-oct2026", "sci-junior-court-assistant-sep26", "mphc-stenographer-grade-ii-666-exam", "dsssb-various-post-oct26", "csjmu-kanpur-teaching-oct26"]};
/**
 * Bharat Job Portal — High Performance Interactive Application Script
 * - Uses Authentic Official Government Emblems (SSC, UPSC, Railways, IBPS, Defence, Police, Court)
 * - Renders Top Featured Jobs, Admit Cards, and Results
 * - Powers Full 4,378 Government Jobs Explorer with Smart Multi-Field Category Matching
 * - Live Newspaper Section with Real Photos & Direct Publisher Redirect
 */

(function () {
    let allJobs = [];
    function cleanJobDataset(list) {
        if (!Array.isArray(list)) return [];
        return list.filter(j => {
            if (!j || !j.title) return false;
            const t = j.title.toLowerCase();
            if (t.includes('rozgarone 2026') || t.includes('rozgarone.com') || t.includes('rozgarones')) return false;
                        return true;
        });
    }

    let hasStartedApp = false;

    let currentNewsCategory = 'top_news';
    let newsData = null;

    function escapeHTML(str) {
        if (!str || typeof str !== 'string') return '';
        return str
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#39;');
    }

    function init() {
        function checkAndStart() {
            if (window.BHARAT_HOME_JOBS && Array.isArray(window.BHARAT_HOME_JOBS) && window.BHARAT_HOME_JOBS.length > 0) {
                allJobs = cleanJobDataset(window.BHARAT_HOME_JOBS);
                startApp();
                loadFullDataset();
                return true;
            } else if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS) && window.BHARAT_JOBS.length > 0) {
                allJobs = cleanJobDataset(window.BHARAT_JOBS);
                startApp();
                return true;
            }
            return false;
        }

        if (!checkAndStart()) {
            let retries = 0;
            const timer = setInterval(() => {
                retries++;
                if (checkAndStart() || retries > 30) {
                    clearInterval(timer);
                    if (!hasStartedApp) {
                        loadFullDataset();
                    }
                }
            }, 40);
        }
    }

    function syncTotalJobCounts() {
        if (!allJobs || !Array.isArray(allJobs) || allJobs.length === 0) return;

        const isFull = allJobs.length >= 1000;
        if (!isFull) {
            // Keep SSR verified baseline counts until full dataset finishes loading
            return;
        }

        const total = allJobs.length;
        const formatted = total.toLocaleString('en-IN');
        document.querySelectorAll('[data-total]').forEach(el => {
            el.textContent = formatted;
        });

        // Dynamic category aggregation directly from canonical dataset
        const btnCounts = {
            latest_jobs: 0,
            results: 0,
            admit_cards: 0,
            answer_keys: 0,
            admissions: 0,
            syllabus: 0,
            ssc: 0,
            banking: 0,
            defence: 0,
            police: 0,
            teaching: 0,
            railways: 0,
            upsc: 0
        };
        let closingSoonCount = 0;

        for (let i = 0; i < allJobs.length; i++) {
            const j = allJobs[i];
            const c = (j.category_id || j.cat || '').toLowerCase();
            const title = (j.title || '').toLowerCase();
            const org = (j.org || j.organization || '').toLowerCase();
            const status = (j.status || '').toLowerCase();

            if (j.close === true || j.is_closing === true) {
                closingSoonCount++;
            }

            const isResult = status.includes('result') || title.includes('result');
            const isAdmit = status.includes('admit') || title.includes('admit card') || title.includes('hall ticket');
            const isAns = status.includes('answer key') || title.includes('answer key');

            if (!isResult && !isAdmit && !isAns && (status.includes('application open') || c === 'latest_jobs' || ['ssc', 'upsc', 'banking', 'railways', 'defence', 'police', 'teaching'].includes(c))) {
                btnCounts.latest_jobs++;
            }
            if (!(status.includes('application open') && !title.includes('result') && !title.includes('marks') && !title.includes('scorecard') && !title.includes('merit list'))) {
                if (c === 'results' || status.includes('result') || title.includes('result') || title.includes('marks') || title.includes('scorecard') || title.includes('merit list') || title.includes('cut off')) {
                    btnCounts.results++;
                }
            }
            if (!(status.includes('result') || title.includes('result') || title.includes('final result'))) {
                if (c === 'admit_cards' || status.includes('admit') || title.includes('admit card') || title.includes('hall ticket') || title.includes('call letter')) {
                    btnCounts.admit_cards++;
                }
            }
            if (c === 'answer_keys' || title.includes('answer key') || title.includes('response sheet') || title.includes('objection')) {
                btnCounts.answer_keys++;
            }
            if (c === 'admission' || c === 'school_board' || title.includes('admission') || title.includes('entrance') || title.includes('neet') || title.includes('cuet') || title.includes('cet') || title.includes('jee')) {
                btnCounts.admissions++;
            }
            if (c === 'syllabus' || title.includes('syllabus') || title.includes('exam pattern')) {
                btnCounts.syllabus++;
            }
            if (c === 'ssc' || title.includes('ssc') || title.includes('cgl') || title.includes('chsl') || title.includes('mts')) {
                btnCounts.ssc++;
            }
            const bankKeywords = ['bank', 'ibps', 'sbi', 'pnb', 'rbi', 'nabard', 'sebi', 'baroda'];
            if (c === 'banking' || c === 'banking_ibps' || bankKeywords.some(w => title.includes(w) || org.includes(w))) {
                btnCounts.banking++;
            }
            const defKeywords = ['defence', 'army', 'navy', 'airforce', 'agniveer', 'nda', 'cds', 'afcat', 'coast guard', 'paramilitary'];
            if (['defence', 'army', 'navy', 'airforce', 'coast_guard', 'paramilitary'].includes(c) || defKeywords.some(w => title.includes(w) || org.includes(w))) {
                btnCounts.defence++;
            }
            const policeKeywords = ['police', 'constable', 'sub inspector', 'daroga', 'cisf', 'crpf', 'bsf', 'itbp', 'ssb'];
            if (c.includes('police') || policeKeywords.some(w => title.includes(w) || org.includes(w))) {
                btnCounts.police++;
            }
            const teachKeywords = ['teach', 'tet', 'ctet', 'uptet', 'stet', 'pgt', 'tgt', 'prt', 'professor', 'kvs', 'nvs', 'faculty'];
            if (teachKeywords.some(w => title.includes(w) || org.includes(w))) {
                btnCounts.teaching++;
            }
            const rlyKeywords = ['railway', 'rrb', 'rrc', 'ntpc', 'alp'];
            if (c === 'railways' || rlyKeywords.some(w => title.includes(w) || org.includes(w))) {
                btnCounts.railways++;
            }
            if (c === 'upsc' || title.includes('upsc') || title.includes('civil service') || title.includes('ias') || title.includes('ips')) {
                btnCounts.upsc++;
            }
        }

        // Harmonize Top Hero Cards with Explorer Tab counts so they never contradict each other
        const heroMetric = document.getElementById('heroTotalJobsMetric');
        if (heroMetric) heroMetric.textContent = btnCounts.latest_jobs.toLocaleString('en-IN') + '+';

        const admitMetric = document.getElementById('heroAdmitCardsMetric');
        if (admitMetric) admitMetric.textContent = btnCounts.admit_cards.toLocaleString('en-IN') + '+';

        const resultMetric = document.getElementById('heroResultsMetric');
        if (resultMetric) resultMetric.textContent = btnCounts.results.toLocaleString('en-IN') + '+';

        const closingMetric = document.getElementById('heroClosingSoonMetric');
        if (closingMetric) closingMetric.textContent = closingSoonCount.toLocaleString('en-IN') + '+';

        // Dynamically harmonize explorer category tab pills with matching counts
        const catButtons = document.querySelectorAll('.exp-cat-btn');
        if (catButtons && catButtons.length > 0) {
            catButtons.forEach(btn => {
                const cat = btn.getAttribute('data-cat');
                if (cat && btnCounts[cat] !== undefined) {
                    const label = btn.textContent.replace(/\s*\([\d,]+\)/, '').trim();
                    btn.textContent = label + ' (' + btnCounts[cat].toLocaleString('en-IN') + ')';
                }
            });
        }
    }

    function loadFullDataset() {
        function onDatasetLoaded() {
            if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS)) {
                allJobs = cleanJobDataset(window.BHARAT_JOBS);
                syncTotalJobCounts();
                renderTopSections();
                if (currentSearchTerm || currentCategory !== 'all') {
                    filterExplorerData();
                } else {
                    initExplorer();
                }
                if (!hasStartedApp) {
                    startApp();
                }
            }
        }

        if (window.BHARAT_JOBS && Array.isArray(window.BHARAT_JOBS) && window.BHARAT_JOBS.length > 500) {
            onDatasetLoaded();
            return;
        }

        const script = document.createElement('script');
        script.src = 'data.js?v=20261024_1';
        script.async = true;
        script.onload = onDatasetLoaded;
        document.body.appendChild(script);
    }

    function startApp() {
        if (hasStartedApp) return;
        hasStartedApp = true;

        try { syncTotalJobCounts(); } catch (e) { console.error('syncTotalJobCounts error:', e); }
        try { renderTopSections(); } catch (e) { console.error('renderTopSections error:', e); }
        try { initNewspaper(); } catch (e) { console.error('initNewspaper error:', e); }
        try { initExplorer(); } catch (e) { console.error('initExplorer error:', e); }
        try { bindSearch(); } catch (e) { console.error('bindSearch error:', e); }
        try { fetchHomeWeatherLive(currentHomeLat, currentHomeLon); } catch (e) { console.error('fetchHomeWeatherLive error:', e); }
    }

    function getRealLogo(cat, title) {
        const c = (cat || '').toLowerCase();
        const t = (title || '').toLowerCase();
        const full = `${c} ${t}`;
        const v = '?v=20261020_7';

        // 1. Railways
        if (full.includes('railway') || full.includes('rrb') || full.includes('rrc') || full.includes('ntpc') || full.includes('alp') || full.includes('loco pilot')) {
            return 'assets/logo-railway.png' + v;
        }

        // 2. India Post / Postal Dept
        if (full.includes('post office') || full.includes('india post') || full.includes('dak sevak') || full.includes('gds') || full.includes('postal')) {
            return 'assets/logo-post.svg' + v;
        }

        // 3. Court / Law / Judiciary / Bar Exam
        if (full.includes('court') || full.includes('judiciary') || full.includes('sci') || full.includes('high court') || full.includes('district court') || full.includes('judge') || full.includes('bar examination') || full.includes('aibe') || full.includes('bar council')) {
            return 'assets/logo-court.svg' + v;
        }

        // 4. Police
        if (full.includes('police') || full.includes('constable') || full.includes('sub inspector') || full.includes('daroga') || full.includes('cisf') || full.includes('crpf') || full.includes('bsf') || full.includes('itbp') || full.includes('ssb')) {
            return 'assets/logo-police.png' + v;
        }

        // 5. Defence & Paramilitary
        if (full.includes('defence') || full.includes('army') || full.includes('navy') || full.includes('airforce') || full.includes('air force') || full.includes('agniveer') || full.includes('nda') || full.includes('cds') || full.includes('afcat') || full.includes('coast guard') || full.includes('assam rifles')) {
            return 'assets/logo-defence.svg' + v;
        }

        // 6. Teaching & Education
        if (c === 'teaching' || full.includes('teacher') || full.includes('teaching') || full.includes('tet') || full.includes('ctet') || full.includes('pgt') || full.includes('tgt') || full.includes('prt') || full.includes('professor') || full.includes('lecturer') || full.includes('school') || full.includes('dav')) {
            return 'assets/logo-teaching.svg' + v;
        }

        // 7. SSC
        if (c === 'ssc' || /(ssc|cgl|chsl|mts|stenographer)/.test(full)) {
            return 'assets/logo-ssc.png' + v;
        }

        // 8. UPSC
        if (c === 'upsc' || /(upsc|civil service|civil services|ias|ips|ifs)/.test(full)) {
            return 'assets/logo-upsc.png' + v;
        }

        // 9. Banking
        if (c.includes('bank') || /(bank|banking|ibps|sbi|pnb|rbi|nabard|sebi|bob|canara|uco)/.test(full) || /po/.test(t) || /clerk/.test(t)) {
            if (full.includes('sbi')) return 'assets/logo-sbi.svg' + v;
            return 'assets/logo-ibps.png' + v;
        }

        // 10. Default: Authentic National Emblem of India (Ashoka Stambh)
        return 'assets/logo-default.svg' + v;
    }

    function getPayAndQual(job) {
        if (!job) return { pay: 'As per 7th CPC Rules', qual: '10th / 12th / Graduate' };
        
        let qual = job.qualification;
        let pay = job.salary;
        const t = (job.title || '').toLowerCase();

        // Dynamic Post-Specific Resolution if not present:
        if (!qual || qual === 'Check Notification') {
            if (t.includes('artisan') || t.includes('iti ') || t.includes('technician') || t.includes('fitter') || t.includes('welder')) {
                qual = '10th + ITI in Relevant Trade';
            } else if (t.includes('driver')) {
                qual = '10th Pass + Valid Driving Licence (LMV/HMV)';
            } else if (t.includes('deo') || t.includes('data entry') || t.includes('typist')) {
                qual = '12th Pass / Graduate + Computer Typing';
            } else if (t.includes('station master') || t.includes('traffic assistant')) {
                qual = 'Bachelor Degree in Any Stream';
            } else if (t.includes('court master') || t.includes('legal')) {
                qual = 'Bachelor Degree / Law Graduate (LL.B)';
            } else if (t.includes('food safety') || t.includes('fso')) {
                qual = 'B.Sc / B.Tech in Food Tech / Dairy / Chemistry';
            } else if (t.includes('physical instructor') || t.includes('instructor')) {
                qual = '12th Pass + D.P.Ed / B.P.Ed Physical Education';
            } else if (t.includes('pgt') || t.includes('lecturer')) {
                qual = 'Post Graduate in Related Subject + B.Ed';
            } else if (t.includes('tgt') || t.includes('teacher')) {
                qual = 'Bachelor Degree in Related Subject + B.Ed';
            } else if (t.includes('constable') || t.includes('police')) {
                qual = '10th / 12th Pass (State Board)';
            } else if (t.includes('sub inspector') || t.includes(' si ') || t.includes('daroga')) {
                qual = 'Bachelor Degree in Any Stream';
            } else if (t.includes('po') || t.includes('probationary')) {
                qual = 'Graduation in Any Discipline (60%)';
            } else if (t.includes('clerk') || t.includes('assistant')) {
                qual = 'Bachelor Degree in Any Stream';
            } else if (t.includes('mts') || t.includes('peon') || t.includes('attendant')) {
                qual = '10th Class (Matriculation) Pass';
            } else if (t.includes('10+2') || t.includes('chsl') || t.includes('inter')) {
                qual = '12th (10+2) Intermediate Pass';
            } else if (t.includes('cgl') || t.includes('graduate')) {
                qual = 'Bachelor Degree from Recognized University';
            } else if (t.includes('upsc') || t.includes('civil service')) {
                qual = 'Graduate Degree in Any Stream';
            } else if (t.includes('nurse') || t.includes('nursing')) {
                qual = 'B.Sc Nursing / GNM Diploma';
            } else if (t.includes('engineer') || t.includes('je ')) {
                qual = 'Diploma / Degree in Engineering';
            } else {
                qual = '10th / 12th / Graduate (Check Notification)';
            }
        }

        if (!pay || pay === 'As per official rules') {
            if (t.includes('artisan')) {
                pay = '₹ 29,500 – 62,000 (Grade-IV)';
            } else if (t.includes('driver')) {
                pay = '₹ 19,500 – 62,000 (Level 4)';
            } else if (t.includes('deo') || t.includes('data entry')) {
                pay = '₹ 21,215 – 24,000 / month';
            } else if (t.includes('station master') || t.includes('food safety') || t.includes('fso') || t.includes('sub inspector') || t.includes(' si ')) {
                pay = '₹ 35,400 – 1,12,400 (Level 6)';
            } else if (t.includes('court master')) {
                pay = '₹ 78,800 – 2,09,200 (Level 12)';
            } else if (t.includes('pgt')) {
                pay = '₹ 47,600 – 1,51,100 (Level 8)';
            } else if (t.includes('tgt')) {
                pay = '₹ 44,900 – 1,42,400 (Level 7)';
            } else if (t.includes('physical instructor')) {
                pay = '₹ 29,200 – 92,300 (Level 5)';
            } else if (t.includes('constable')) {
                pay = '₹ 21,700 – 69,100 (Level 3)';
            } else if (t.includes('mts') || t.includes('peon')) {
                pay = '₹ 18,000 – 56,900 (Level 1)';
            } else if (t.includes('clerk') || t.includes('10+2') || t.includes('chsl')) {
                pay = '₹ 19,900 – 63,200 (Level 2)';
            } else if (t.includes('po') || t.includes('probationary')) {
                pay = '₹ 36,000 – 63,800';
            } else if (t.includes('cgl')) {
                pay = '₹ 25,500 – 1,51,100 (Level 4-8)';
            } else if (t.includes('upsc') || t.includes('civil service')) {
                pay = '₹ 56,100 – 2,50,000 (Level 10+)';
            } else {
                pay = 'As per 7th CPC / State Pay Scale';
            }
        }

        return { pay, qual };
    }

    function isJobExpired(j) {
        if (!j) return false;
        if (j.is_expired === true) return true;
        const s = (j.status || '').toLowerCase();
        if (s.includes('closed') || s.includes('expired') || s.includes('last date over') || s.includes('ended')) {
            return true;
        }
        return false;
    }

    // Top Featured 6 Jobs
    function renderFeaturedJobs(items) {
        const container = document.getElementById('latestJobsContainer');
        if (!container) return;

        // Authentic SarkariResult jobs direct from curated home feed
        const displayItems = (items && items.length > 0) ? items.slice(0, 10) : [];

        if (displayItems.length === 0) {
            container.innerHTML = '<div class="py-8 text-center text-neutral-400 text-xs">No active jobs currently available. Check back soon!</div>';
            return;
        }

        container.innerHTML = displayItems.slice(0, 10).map(j => {
            const logo = getRealLogo(j.category_id || j.cat, j.title);
            const slug = j.id || j.slug;
            const title = j.title || 'Government Recruitment';
            const org = j.org || 'Official Conducting Body';
            const dateStr = j.deadline_display ? `Last Date: ${j.deadline_display}` : (j.date ? `Last Date: ${j.date}` : 'Closing Soon');
            const { pay, qual } = getPayAndQual(j);
            const isExp = isJobExpired(j);
            const vacBadge = (j.vac && j.vac !== 'Check Notification' && j.vac !== 'Check Details') ? `<span class="bg-blue-50 text-blue-700 font-bold px-2 py-0.5 rounded-md">${escapeHTML(j.vac)}</span>` : '';
            const payBadge = pay ? `<span class="text-amber-800 dark:text-amber-400 bg-amber-50 dark:bg-amber-950/60 font-bold px-2 py-0.5 rounded-md">${escapeHTML(pay)}</span>` : '';
            const statusBadge = isExp ? `<span class="bg-neutral-100 text-neutral-500 font-bold px-2 py-0.5 rounded-md">Closed</span>` : `<span class="bg-emerald-50 text-emerald-700 font-bold px-2 py-0.5 rounded-md">Active</span>`;

            return `
            <div class="py-3 sm:py-3.5 flex flex-col sm:flex-row sm:items-center justify-between gap-3 hover:bg-neutral-50/80 p-2.5 sm:p-3 rounded-2xl transition-all group border-b border-neutral-100 last:border-0">
                <div class="flex items-start gap-3 flex-1 min-w-0">
                    <img src="${logo}" alt="Logo" loading="lazy" decoding="async" class="w-10 h-10 sm:w-11 sm:h-11 rounded-xl p-1 bg-white border border-neutral-200/90 object-contain shrink-0 shadow-2xs" onerror="this.src='assets/logo-default.svg?v=7'">
                    <div class="min-w-0 flex-1">
                        <div class="flex items-center gap-1.5 mb-1 flex-wrap text-[10px]">
                            ${statusBadge}
                            ${vacBadge}
                            <span class="text-neutral-400 font-medium">${escapeHTML(j.state || 'All India')}</span>
                        </div>
                        <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors leading-snug line-clamp-2">
                            <a href="posts/${slug}.html">${escapeHTML(title)}</a>
                        </h3>
                        <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">${escapeHTML(org)}</p>
                        
                        <div class="flex flex-wrap items-center gap-1.5 mt-1.5 text-[10px] font-semibold text-neutral-600">
                            ${payBadge}
                            <span class="bg-neutral-100 px-2 py-0.5 rounded-md text-neutral-700 font-medium">${escapeHTML(qual)}</span>
                            <span class="${isExp ? 'text-neutral-400 bg-neutral-100' : 'text-rose-600 font-bold bg-rose-50'} px-2 py-0.5 rounded-md font-mono text-[10px]">
                                ${escapeHTML(dateStr)}
                            </span>
                        </div>
                    </div>
                </div>

                <div class="shrink-0 flex items-center gap-1.5 self-start sm:self-center">
                    <button onclick="if(window.sharePostDirectly){window.sharePostDirectly('${slug}', '${escapeHTML(title)}', '${escapeHTML(org)}', event);}" 
                            class="px-2.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold shrink-0 cursor-pointer" 
                            title="Share on WhatsApp">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="posts/${slug}.html" 
                       class="hidden sm:inline-flex text-neutral-700 hover:text-blue-600 font-bold text-xs px-3 py-1.5 rounded-xl border border-neutral-200 hover:border-blue-300 bg-white transition-colors">
                        Details
                    </a>
                    ${isExp ? `
                        <span class="bg-neutral-100 text-neutral-400 font-bold text-xs px-3 py-1.5 rounded-xl cursor-not-allowed">
                            Closed
                        </span>
                    ` : `
                        <a href="${j.apply_url || ('posts/' + slug + '.html')}" target="_blank" rel="noopener noreferrer" 
                           class="inline-flex items-center gap-1 bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs px-3.5 py-1.5 rounded-xl transition-all shadow-2xs whitespace-nowrap">
                            <span>Apply</span>
                            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M9 5l7 7-7 7"/></svg>
                        </a>
                    `}
                </div>
            </div>
            `;
        }).join('');
    }

    function renderAdmitCards(items) {
        const container = document.getElementById('admitCardsContainer');
        if (!container) return;

        const colorClasses = [
            { bg: 'bg-emerald-50 text-emerald-600', icon: 'M10 6H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V8a2 2 0 00-2-2h-5m-4 0V5a2 2 0 114 0v1m-4 0a2 2 0 104 0m-5 8a2 2 0 100-4 2 2 0 000 4zm0 0c1.306 0 2.417.835 2.83 2M9 14a3.001 3.001 0 00-2.83 2M15 11h3m-3 4h2' },
            { bg: 'bg-rose-50 text-rose-600', icon: 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z' },
            { bg: 'bg-blue-50 text-blue-600', icon: 'M15 5v2m0 4v2m0 4v2M5 5a2 2 0 00-2 2v3a2 2 0 110 4v3a2 2 0 002 2h14a2 2 0 002-2v-3a2 2 0 110-4V7a2 2 0 00-2-2H5z' },
            { bg: 'bg-purple-50 text-purple-600', icon: 'M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253' }
        ];

        container.innerHTML = items.slice(0, 6).map((j, idx) => {
            const clr = colorClasses[idx % colorClasses.length];
            return `
            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="posts/${j.id}.html" class="flex items-center gap-3 min-w-0 flex-1">
                    <div class="w-8 h-8 rounded-lg ${clr.bg} flex items-center justify-center shrink-0">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="${clr.icon}"/></svg>
                    </div>
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 truncate">${j.short_title || j.title}</h4>
                        <span class="text-[10px] text-neutral-400">Admit Card Released</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <button onclick="if(window.sharePostDirectly){window.sharePostDirectly('${j.id}', '${escapeHTML(j.title)}', '', event);}" class="px-2 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition-colors flex items-center gap-1 text-[11px] font-bold" title="Share Admit Card Link">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="posts/${j.id}.html" class="p-1 text-neutral-300 group-hover:text-blue-600 transition-colors">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>
            `;
        }).join('');
    }

    function renderResults(items) {
        const container = document.getElementById('resultsContainer');
        if (!container) return;

        const colorClasses = [
            { bg: 'bg-emerald-50 text-emerald-600' },
            { bg: 'bg-blue-50 text-blue-600' },
            { bg: 'bg-rose-50 text-rose-600' },
            { bg: 'bg-amber-50 text-amber-600' }
        ];

        container.innerHTML = items.slice(0, 6).map((j, idx) => {
            const clr = colorClasses[idx % colorClasses.length];
            return `
            <div class="py-3 flex items-center justify-between hover:bg-neutral-50 px-1 rounded-xl transition-colors group">
                <a href="posts/${j.id}.html" class="flex items-center gap-3 min-w-0 flex-1">
                    <div class="w-8 h-8 rounded-lg ${clr.bg} flex items-center justify-center shrink-0">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
                    </div>
                    <div class="min-w-0">
                        <h4 class="text-xs font-bold text-neutral-900 group-hover:text-purple-600 truncate">${j.short_title || j.title}</h4>
                        <span class="text-[10px] text-neutral-400">Result Declared</span>
                    </div>
                </a>
                <div class="flex items-center gap-1 shrink-0 ml-2">
                    <button onclick="if(window.sharePostDirectly){window.sharePostDirectly('${j.id}', '${escapeHTML(j.title)}', '', event);}" class="px-2 py-1 rounded-lg bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 transition-colors flex items-center gap-1 text-[11px] font-bold" title="Share Result Link">
                        <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                        <span>Share</span>
                    </button>
                    <a href="posts/${j.id}.html" class="p-1 text-neutral-300 group-hover:text-purple-600 transition-colors">
                        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                    </a>
                </div>
            </div>
            `;
        }).join('');
    }

    function renderTrending(items) {
        const container = document.getElementById('trendingContainer');
        if (!container) return;

        // Take top 6 trending jobs from scraped data
        const trendList = items.filter(j => j.trend === true);
        const displayList = trendList.length >= 6 ? trendList.slice(0, 6) : items.slice(0, 6);

        function getExamLabel(j) {
            const t = j.title || '';
            if (/ntpc/i.test(t)) return 'RRB NTPC';
            if (/sbi\s*(clerk|junior)/i.test(t)) return 'SBI Clerk';
            if (/sbi\s*po/i.test(t)) return 'SBI PO';
            if (/cgl/i.test(t)) return 'SSC CGL';
            if (/chsl/i.test(t)) return 'SSC CHSL';
            if (/upsc.*cds/i.test(t)) return 'UPSC CDS';
            if (/upsc.*nda/i.test(t)) return 'UPSC NDA';
            if (/upsc.*civil/i.test(t)) return 'UPSC IAS';
            if (/tgc/i.test(t)) return 'Army TGC';
            if (/paramedical/i.test(t)) return 'RRB Medical';
            if (/police|constable/i.test(t)) return 'Police Constable';
            if (/teacher|lt grade/i.test(t)) return 'State Teacher';
            if (/bpsc/i.test(t)) return 'BPSC PCS';
            if (/ibps.*so/i.test(t)) return 'IBPS SO';
            if (/ibps/i.test(t)) return 'IBPS Bank';

            let clean = t.replace(/Recruitment\s*20\d\d.*/i, '')
                         .replace(/Apply Online.*/i, '')
                         .replace(/for\s*\d+\s*Post.*/i, '')
                         .replace(/:.*/, '')
                         .trim();
            if (clean.length > 20) clean = clean.slice(0, 18) + '..';
            return clean || 'Govt Exam';
        }

        container.innerHTML = displayList.map((j, idx) => {
            const label = getExamLabel(j);
            return `
            <a href="posts/${j.id}.html" class="p-2 sm:p-2.5 rounded-xl bg-blue-50/60 hover:bg-blue-100/80 text-blue-900 transition-colors flex items-center gap-1.5 sm:gap-2 group text-[11px] sm:text-xs font-bold" title="${j.title}">
                <span class="w-4 h-4 sm:w-5 sm:h-5 rounded-full bg-blue-500 text-white flex items-center justify-center text-[9px] sm:text-[10px] shrink-0 font-bold">${idx + 1}</span>
                <span class="truncate group-hover:text-blue-700">${label}</span>
            </a>
            `;
        }).join('');
    }

    function renderClosingSoon(items) {
        const container = document.getElementById('closingSoonContainer');
        if (!container) return;

        const today = new Date();
        const todayDateOnly = new Date(today.getFullYear(), today.getMonth(), today.getDate());

        // Find genuine jobs closing within 7 days (0 to 7 days left)
        const closingCandidates = [];

        items.forEach(j => {
            if (isJobExpired(j)) return;
            let dStr = j.deadline;
            if (!dStr && j.date) {
                const m = j.date.match(/(\d{1,2})[\/.-](\d{1,2})[\/.-](\d{4})/);
                if (m) dStr = `${m[3]}-${m[2].padStart(2, '0')}-${m[1].padStart(2, '0')}`;
            }
            if (dStr) {
                const parts = dStr.split('-');
                let diffDays;
                if (parts.length === 3) {
                    const targetDate = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
                    diffDays = Math.round((targetDate.getTime() - todayDateOnly.getTime()) / (1000 * 60 * 60 * 24));
                } else {
                    const dDate = new Date(dStr);
                    if (isNaN(dDate.getTime())) return;
                    diffDays = Math.round((dDate.getTime() - todayDateOnly.getTime()) / (1000 * 60 * 60 * 24));
                }
                if (diffDays >= 0 && diffDays <= 7) {
                    closingCandidates.push({ job: j, diffDays: diffDays, deadlineStr: dStr });
                }
            }
        });

        // Sort ascending: jobs ending in 0, 1, 2 days come first!
        closingCandidates.sort((a, b) => a.diffDays - b.diffDays);

        const displayList = closingCandidates.slice(0, 4);

        if (displayList.length === 0) {
            container.innerHTML = '<div class="py-4 text-center text-xs text-neutral-400">No active applications closing in the next 7 days.</div>';
            return;
        }

        container.innerHTML = displayList.map(({ job: j, diffDays }) => {
            let title = j.title || 'Government Recruitment';
            let rawDate = j.deadline_display || j.date || '';

            let shortTitle = title.replace(/Recruitment\s*20\d\d.*/i, '')
                                 .replace(/Apply Online.*/i, '')
                                 .replace(/for\s*\d+\s*Post.*/i, '')
                                 .replace(/:.*/, '')
                                 .trim();
            if (shortTitle.length > 26) shortTitle = shortTitle.slice(0, 24) + '...';

            let dateDisplay = rawDate || 'Closing Soon';

            let daysText = '';
            let badgeColor = '';
            if (diffDays === 0) {
                daysText = '🚨 Last Day Today!';
                badgeColor = 'bg-rose-100 text-rose-800 border-rose-300 animate-pulse';
            } else if (diffDays === 1) {
                daysText = '🔥 1 Day Left';
                badgeColor = 'bg-rose-50 text-rose-700 border-rose-200';
            } else {
                daysText = `⏳ ${diffDays} Days Left`;
                badgeColor = diffDays <= 3 
                    ? 'bg-rose-50 text-rose-700 border-rose-200' 
                    : 'bg-amber-50 text-amber-700 border-amber-200';
            }

            return `
            <a href="posts/${j.id || j.slug}.html" class="py-2 sm:py-2.5 flex items-center justify-between hover:bg-neutral-50 px-1 rounded transition-colors group" title="${escapeHTML(j.title)}">
                <div class="flex items-center gap-1.5 sm:gap-2 min-w-0 pr-2">
                    <svg class="w-3.5 h-3.5 sm:w-4 sm:h-4 text-rose-500 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                    <span class="font-bold text-[11px] sm:text-xs text-neutral-900 group-hover:text-blue-600 truncate max-w-[130px] sm:max-w-[180px] md:max-w-[220px]">${escapeHTML(shortTitle)}</span>
                </div>
                <div class="flex items-center gap-1.5 sm:gap-2 shrink-0">
                    <span class="text-[9px] sm:text-[10px] text-neutral-400 hidden sm:inline font-mono">Last: ${escapeHTML(dateDisplay)}</span>
                    <span class="px-2 py-0.5 rounded-md text-[9px] sm:text-[10px] font-bold ${badgeColor} border">${daysText}</span>
                </div>
            </a>
            `;
        }).join('');
    }

    function getOrderedItems(items, orderList) {
        if (!orderList || !Array.isArray(orderList) || orderList.length === 0) return items;
        const itemMap = new Map();
        items.forEach(j => {
            const id = j.id || j.slug;
            if (id) itemMap.set(id, j);
        });

        const ordered = [];
        const used = new Set();

        orderList.forEach(slug => {
            if (itemMap.has(slug)) {
                ordered.push(itemMap.get(slug));
                used.add(slug);
            }
        });

        items.forEach(j => {
            const id = j.id || j.slug;
            if (id && !used.has(id)) {
                ordered.push(j);
                used.add(id);
            }
        });

        return ordered;
    }

        function renderTopSections() {
        // Latest Jobs: 1-to-1 exact SarkariResult live sequence
        const latestOrder = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.latest_jobs) || [];
        const baseLatest = (allJobs && allJobs.length > 0)
            ? allJobs
            : (window.BHARAT_HOME_JOBS || []);
        const latestItems = baseLatest.filter(j => {
            const id = j.id || j.slug;
            const t = (j.title || '').toLowerCase();
            const s = (j.status || '').toLowerCase();
            const c = (j.category_id || j.cat || '').toLowerCase();
            if (t.includes('rozgarone') || t.includes('official portal') || (id && id.includes('id1051363935'))) return false;
            if (latestOrder.includes(id)) return true;
            if (s.includes('result') || t.includes('result') || s.includes('admit') || t.includes('admit') || t.includes('answer key')) return false;
            return s.includes('application open') || c === 'latest_jobs' || ['ssc', 'upsc', 'banking', 'railways', 'defence', 'police', 'teaching'].includes(c);
        });
        const sortedLatest = getOrderedItems(latestItems, latestOrder);
        renderFeaturedJobs(sortedLatest);

        // Trending Now: real top high-demand scraped exams
        renderTrending(allJobs);

        // Closing Soon: real scraped posts closing shortly
        renderClosingSoon(allJobs);

        // Admit cards: 1-to-1 exact SarkariResult live sequence
        const admitOrder = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.admit_cards) || [];
        const admitItems = allJobs.filter(j => {
            const id = j.id || j.slug;
            const c = (j.category_id || j.cat || '').toLowerCase();
            const t = (j.title || '').toLowerCase();
            const s = (j.status || '').toLowerCase();
            if (admitOrder.includes(id)) return true;
            if (s.includes('result') || t.includes('result') || t.includes('final result')) return false;
            return c === 'admit_cards' || t.includes('admit') || s.includes('admit') || t.includes('hall ticket');
        });
        const sortedAdmits = getOrderedItems(admitItems, admitOrder);
        renderAdmitCards(sortedAdmits);

        // Results: 1-to-1 exact SarkariResult live sequence
        const resultOrder = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.results) || [];
        const resultItems = allJobs.filter(j => {
            const id = j.id || j.slug;
            const c = (j.category_id || j.cat || '').toLowerCase();
            const t = (j.title || '').toLowerCase();
            const s = (j.status || '').toLowerCase();
            if (resultOrder.includes(id)) return true;
            return s.includes('result') || t.includes('result') || c === 'results' || t.includes('marks') || t.includes('scorecard') || t.includes('merit list');
        });
        const sortedResults = getOrderedItems(resultItems, resultOrder);
        renderResults(sortedResults);
    }

    // ==========================================
    // LIVE NEWSPAPER SECTION WITH REAL PHOTOS & REDIRECT
    // ==========================================
    let newsDisplayCount = 6;

    function initNewspaper() {
        const candidateNews = window.BHARAT_NEWS || window.BHARAT_NEWS_DATA;
        if (candidateNews && candidateNews.categories && candidateNews.categories.top_news && candidateNews.categories.top_news.length > 0) {
            newsData = candidateNews;
            renderNewspaper(currentNewsCategory);
        } else {
            fetch('news.json?v=' + Date.now())
                .then(r => r.json())
                .then(data => {
                    if (data && data.categories && data.categories.top_news && data.categories.top_news.length > 0) {
                        newsData = data;
                        renderNewspaper(currentNewsCategory);
                    }
                })
                .catch(err => {
                    console.error('News fetch error:', err);
                });
        }
    }

    function renderNewspaper(category) {
        currentNewsCategory = category;
        const container = document.getElementById('newspaperListContainer');
        if (!container) return;

        if (!newsData || !newsData.categories || !newsData.categories[category]) {
            container.innerHTML = '<div class="py-6 text-center text-xs text-neutral-400">Loading verified news articles...</div>';
            return;
        }

        const allItems = newsData.categories[category];
        const items = allItems.slice(0, newsDisplayCount);
        if (items.length === 0) {
            container.innerHTML = '<div class="py-6 text-center text-xs text-neutral-400">No news articles found in this category.</div>';
            return;
        }

        const listHtml = items.map(item => {
            const img = item.image || 'assets/news-1.svg';
            return `
            <a href="${item.url}" target="_blank" rel="noopener noreferrer" 
               class="py-3 flex items-start gap-3 hover:bg-neutral-50/90 p-1.5 rounded-xl transition-all group">
                <img src="${img}" alt="News Photo" loading="lazy" decoding="async" class="w-16 h-14 sm:w-20 sm:h-16 rounded-xl object-cover bg-neutral-100 shrink-0 border border-neutral-200 shadow-2xs" onerror="this.src='assets/news-1.svg'">
                <div class="flex-1 min-w-0">
                    <h4 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 line-clamp-2 leading-snug transition-colors">
                        ${item.title}
                    </h4>
                    <div class="flex items-center gap-2 mt-1.5 text-[10px] text-neutral-400 font-medium">
                        <span class="text-blue-600 font-bold bg-blue-50 border border-blue-100 px-2 py-0.5 rounded-md text-[9px] truncate max-w-[120px]">${item.source}</span>
                        <span>&bull;</span>
                        <span>${item.time_ago}</span>
                        <svg class="w-3.5 h-3.5 text-neutral-300 group-hover:text-blue-600 ml-auto shrink-0 transition-colors" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
                    </div>
                </div>
            </a>
            `;
        }).join('');

        const remaining = allItems.length - items.length;
        const loadMoreHtml = `
            <div class="pt-3 pb-1">
                <a href="news.html" class="w-full py-2.5 rounded-xl bg-blue-50 hover:bg-blue-100 text-blue-700 font-bold text-xs border border-blue-200 transition-all flex items-center justify-center gap-1.5 shadow-2xs group">
                    <span>Read All 230+ Articles on Newspaper Page &rarr;</span>
                </a>
            </div>
        `;

        container.innerHTML = listHtml + loadMoreHtml;
    }

    window.loadMoreNews = function () {
        newsDisplayCount += 10;
        renderNewspaper(currentNewsCategory);
    };

    window.filterNews = function (cat) {
        newsDisplayCount = 10;
        document.querySelectorAll('.news-cat-btn').forEach(btn => {
            if (btn.id === `newsBtn_${cat}`) {
                btn.className = 'news-cat-btn active bg-blue-600 text-white rounded-lg px-3 py-1 text-xs shrink-0 shadow-sm';
            } else {
                btn.className = 'news-cat-btn bg-neutral-100 text-neutral-600 hover:bg-neutral-200 rounded-lg px-2.5 py-1 text-xs shrink-0 transition-colors';
            }
        });
        renderNewspaper(cat);
    };

    window.scrollToNewspaper = function () {
        const el = document.getElementById('newspaperSection');
        if (el) {
            el.scrollIntoView({ behavior: 'smooth', block: 'center' });
            el.classList.add('ring-2', 'ring-blue-500', 'transition-all');
            setTimeout(() => el.classList.remove('ring-2', 'ring-blue-500'), 1500);
        }
    };

    // ==========================================
    // ALL JOBS EXPLORER & SMART CATEGORY FILTER
    // ==========================================
    const ITEMS_PER_PAGE = 24;
    let currentExplorerPage = 1;
    let currentCategory = 'all';
    let currentSearchTerm = '';
    let currentStatusFilter = 'active'; // Requirement 1: Hide expired by default
    let currentQualificationFilter = 'all';
    let currentStateFilter = 'all';
    let explorerFilteredJobs = [];

    function initExplorer() {
        explorerFilteredJobs = allJobs;
        currentExplorerPage = 1;

        // URL Parameters support (e.g. ?cat=railways or ?q=ntpc)
        const urlParams = new URLSearchParams(window.location.search);
        const catParam = urlParams.get('cat');
        const qParam = urlParams.get('q');
        if (catParam) {
            currentCategory = catParam.toLowerCase();
            document.querySelectorAll('.exp-cat-btn').forEach(b => {
                const bCat = (b.getAttribute('data-cat') || '').toLowerCase();
                const isActive = bCat === currentCategory;
                b.classList.toggle('active', isActive);
                b.classList.toggle('bg-blue-600', isActive);
                b.classList.toggle('text-white', isActive);
                if (!isActive) {
                    b.classList.add('bg-white', 'text-neutral-700', 'border', 'border-neutral-200');
                } else {
                    b.classList.remove('bg-white', 'text-neutral-700', 'border', 'border-neutral-200');
                }
            });
        }
        if (qParam) {
            currentSearchTerm = qParam.toLowerCase().trim();
            const expInp = document.getElementById('explorerSearchInput');
            if (expInp) expInp.value = qParam;
            const mainInp = document.getElementById('mainSearchInput');
            if (mainInp) mainInp.value = qParam;
        }

        filterExplorerData();
        if (catParam || qParam) {
            setTimeout(() => {
                const el = document.getElementById('allJobsExplorerSection');
                if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }, 300);
        }

        bindExplorerSearch();
    }

    function smartMatchJob(job, rawQuery) {
        if (!rawQuery) return { match: true, score: 0 };
        const q = rawQuery.toLowerCase().trim();
        if (!q) return { match: true, score: 0 };

        const title = (job.title || '').toLowerCase();
        const org = (job.org || '').toLowerCase();
        const slug = (job.slug || job.id || '').toLowerCase().replace(/[-_]/g, ' ');
        const cat = (job.category_id || job.cat || '').toLowerCase();
        const shortInfo = (job.short_info || '').toLowerCase();
        const fullCorpus = title + ' ' + org + ' ' + slug + ' ' + cat + ' ' + shortInfo;

        // Split query into tokens
        const rawTokens = q.split(/[\s,\-_/]+/).filter(Boolean);
        if (rawTokens.length === 0) return { match: true, score: 0 };

        // Filter meta words if meaningful tokens exist
        const metaWords = new Set(['sarkari', 'sarkariresult', 'rozgar', 'rozgarone', 'online', 'portal']);
        let tokens = rawTokens.filter(t => !metaWords.has(t));
        if (tokens.length === 0) tokens = rawTokens;

        // Check if all tokens match anywhere in corpus
        const allFound = tokens.every(t => fullCorpus.includes(t));
        if (!allFound) {
            return { match: false, score: 0 };
        }

        // Calculate relevance score
        let score = 0;
        if (title.includes(q)) {
            score += 250;
        } else if (fullCorpus.includes(q)) {
            score += 120;
        }

        tokens.forEach(t => {
            if (title.includes(t)) score += 35;
            if (org.includes(t)) score += 20;
            if (slug.includes(t)) score += 15;
        });

        // Boost 2026/latest recruitments
        if (title.includes('2026') || slug.includes('2026')) {
            score += 20;
        }

        return { match: true, score };
    }

    function filterExplorerData() {
        const scoredJobs = [];

        (allJobs || []).forEach(j => {
            const c = (j.category_id || j.cat || '').toLowerCase();
            const title = (j.title || '').toLowerCase();
            const org = (j.org || '').toLowerCase();
            const status = (j.status || '').toLowerCase();
            const isExp = isJobExpired(j);
            const qual = (j.qualification || '').toLowerCase();
            const state = (j.state || '').toLowerCase();
            if (title.includes('rozgarone 2026') || title.includes('rozgarone.com') || title.includes('rozgarones')) return;
            
            // Status Filter Check (Active vs All vs Expired)
            if (currentStatusFilter === 'active') {
                // Keep active jobs, or results/admit cards
                if (isExp && !['results', 'admit_cards', 'answer_keys'].includes(c)) {
                    return;
                }
            } else if (currentStatusFilter === 'expired') {
                if (!isExp) {
                    return;
                }
            }

            // Qualification Filter Check
            if (currentQualificationFilter !== 'all') {
                if (currentQualificationFilter === '10th' && !qual.includes('10th') && !qual.includes('matric')) return;
                if (currentQualificationFilter === '12th' && !qual.includes('12th') && !qual.includes('intermediate') && !qual.includes('10+2')) return;
                if (currentQualificationFilter === 'diploma' && !qual.includes('diploma') && !qual.includes('polytechnic') && !qual.includes('iti')) return;
                if (currentQualificationFilter === 'graduate' && !qual.includes('graduate') && !qual.includes('degree') && !qual.includes('b.e') && !qual.includes('b.tech') && !qual.includes('b.sc') && !qual.includes('llb') && !qual.includes('mbbs')) return;
                if (currentQualificationFilter === 'post_graduate' && !qual.includes('post graduate') && !qual.includes('master') && !qual.includes('m.sc') && !qual.includes('m.tech')) return;
            }

            // State Filter Check
            if (currentStateFilter !== 'all') {
                if (!state.includes(currentStateFilter.toLowerCase())) return;
            }

            // Smart Category check
            if (currentCategory !== 'all') {
                if (currentCategory === 'admission' || currentCategory === 'admissions') {
                    if (!(c === 'admission' || c === 'school_board' || title.includes('admission') || title.includes('entrance') || title.includes('neet') || title.includes('cuet') || title.includes('cet') || title.includes('jee'))) {
                        return;
                    }
                } else if (currentCategory === 'state_psc' || currentCategory === 'psc') {
                    const pscKeywords = ['psc', 'bpsc', 'uppsc', 'mppsc', 'rpsc', 'ukpsc', 'jpsc', 'hpsc', 'gpsc', 'wbpsc', 'appsc', 'tspsc', 'kpsc', 'state'];
                    if (!pscKeywords.some(w => title.includes(w) || org.includes(w))) {
                        return;
                    }
                } else if (currentCategory === 'answer_keys' || currentCategory === 'answer_key') {
                    if (!(c === 'answer_keys' || title.includes('answer key') || title.includes('response sheet') || title.includes('objection'))) {
                        return;
                    }
                } else if (currentCategory === 'syllabus') {
                    if (!(c === 'syllabus' || title.includes('syllabus') || title.includes('exam pattern'))) {
                        return;
                    }
                } else if (currentCategory === 'teaching') {
                    const teachKeywords = ['teach', 'tet', 'ctet', 'uptet', 'stet', 'pgt', 'tgt', 'prt', 'professor', 'kvs', 'nvs', 'faculty'];
                    if (!teachKeywords.some(w => title.includes(w) || org.includes(w))) {
                        return;
                    }
                } else if (currentCategory === 'police') {
                    const policeKeywords = ['police', 'constable', 'sub inspector', 'daroga', 'cisf', 'crpf', 'bsf', 'itbp', 'ssb'];
                    if (!(c.includes('police') || policeKeywords.some(w => title.includes(w) || org.includes(w)))) {
                        return;
                    }
                } else if (currentCategory === 'banking') {
                    const bankKeywords = ['bank', 'ibps', 'sbi', 'pnb', 'rbi', 'nabard', 'sebi', 'baroda'];
                    if (!(c === 'banking' || c === 'banking_ibps' || bankKeywords.some(w => title.includes(w) || org.includes(w)))) {
                        return;
                    }
                } else if (currentCategory === 'railways') {
                    const rlyKeywords = ['railway', 'rrb', 'rrc', 'ntpc', 'alp'];
                    if (!(c === 'railways' || rlyKeywords.some(w => title.includes(w) || org.includes(w)))) {
                        return;
                    }
                } else if (currentCategory === 'defence') {
                    const defKeywords = ['defence', 'army', 'navy', 'airforce', 'agniveer', 'nda', 'cds', 'afcat', 'coast guard', 'paramilitary'];
                    if (!(['defence', 'army', 'navy', 'airforce', 'coast_guard', 'paramilitary'].includes(c) || defKeywords.some(w => title.includes(w) || org.includes(w)))) {
                        return;
                    }
                } else if (currentCategory === 'ssc') {
                    if (!(c === 'ssc' || title.includes('ssc') || title.includes('cgl') || title.includes('chsl') || title.includes('mts'))) {
                        return;
                    }
                } else if (currentCategory === 'upsc') {
                    if (!(c === 'upsc' || title.includes('upsc') || title.includes('civil service') || title.includes('ias') || title.includes('ips'))) {
                        return;
                    }
                } else if (currentCategory === 'admit_cards') {
                    if (status.includes('result') || title.includes('result') || title.includes('final result')) {
                        return;
                    }
                    if (!(c === 'admit_cards' || status.includes('admit') || title.includes('admit card') || title.includes('hall ticket') || title.includes('call letter'))) {
                        return;
                    }
                } else if (currentCategory === 'results') {
                    const isSarkariResultSlug = (window.SARKARI_SLUG_ORDER && window.SARKARI_SLUG_ORDER.results && window.SARKARI_SLUG_ORDER.results.includes(j.id || j.slug));
                    if (!isSarkariResultSlug) {
                        if (status.includes('application open') && !title.includes('result') && !title.includes('marks') && !title.includes('scorecard') && !title.includes('merit list')) {
                            return;
                        }
                        if (!(c === 'results' || status.includes('result') || title.includes('result') || title.includes('marks') || title.includes('scorecard') || title.includes('merit list') || title.includes('cut off'))) {
                            return;
                        }
                    }
                } else if (currentCategory === 'latest_jobs') {
                    const isResult = status.includes('result') || title.includes('result');
                    const isAdmit = status.includes('admit') || title.includes('admit card') || title.includes('hall ticket');
                    const isAns = status.includes('answer key') || title.includes('answer key');
                    if (isResult || isAdmit || isAns) {
                        return;
                    }
                    if (!(status.includes('application open') || c === 'latest_jobs' || ['ssc', 'upsc', 'banking', 'railways', 'defence', 'police', 'teaching'].includes(c))) {
                        return;
                    }
                } else if (c !== currentCategory.toLowerCase()) {
                    return;
                }
            }

            // Smart Search Check & Scoring
            if (currentSearchTerm) {
                const matchResult = smartMatchJob(j, currentSearchTerm);
                if (!matchResult.match) {
                    return;
                }
                scoredJobs.push({ job: j, score: matchResult.score });
            } else {
                scoredJobs.push({ job: j, score: 0 });
            }
        });

        // Sort by score if searching, else sort by exact SarkariResult section order
        if (currentSearchTerm) {
            scoredJobs.sort((a, b) => b.score - a.score);
        } else {
            const sarkariOrder = window.SARKARI_SLUG_ORDER || {};
            const curCat = (currentCategory || 'all').toLowerCase();
            let activeOrderList = [];

            if (curCat === 'latest_jobs') {
                activeOrderList = sarkariOrder.latest_jobs || [];
            } else if (curCat === 'admit_cards') {
                activeOrderList = sarkariOrder.admit_cards || [];
            } else if (curCat === 'results') {
                activeOrderList = sarkariOrder.results || [];
            } else if (curCat === 'answer_keys' || curCat === 'answer_key') {
                activeOrderList = sarkariOrder.answer_keys || [];
            } else if (curCat === 'syllabus') {
                activeOrderList = sarkariOrder.syllabus || [];
            } else if (curCat === 'admissions' || curCat === 'admission') {
                activeOrderList = sarkariOrder.admission || [];
            } else {
                // For 'all' tab: order is Latest Jobs (1, 2, 3...) -> Admit Cards (1, 2, 3...) -> Results (1, 2, 3...)
                activeOrderList = (sarkariOrder.latest_jobs || []).concat(sarkariOrder.admit_cards || []).concat(sarkariOrder.results || []);
            }

            scoredJobs.sort((a, b) => {
                const jA = a.job;
                const jB = b.job;
                const idA = jA.id || jA.slug;
                const idB = jB.id || jB.slug;

                const idxA = activeOrderList.indexOf(idA);
                const idxB = activeOrderList.indexOf(idB);

                if (idxA !== -1 && idxB !== -1) return idxA - idxB;
                if (idxA !== -1) return -1;
                if (idxB !== -1) return 1;

                if (curCat !== 'results' && curCat !== 'admit_cards') {
                    const expA = isJobExpired(jA);
                    const expB = isJobExpired(jB);
                    if (expA !== expB) return expA ? 1 : -1;
                }

                const statA = (jA.status || '').toLowerCase();
                const statB = (jB.status || '').toLowerCase();
                const openA = statA.includes('application open');
                const openB = statB.includes('application open');
                if (openA !== openB) return openA ? -1 : 1;

                return 0;
            });
        }
        explorerFilteredJobs = scoredJobs.map(item => item.job);

        currentExplorerPage = 1;
        updateExplorerView();
    }

    function updateExplorerView() {
        const container = document.getElementById('explorerJobsContainer');
        const counter = document.getElementById('totalJobsCounter');
        const rangeText = document.getElementById('pageRangeText');
        const totalText = document.getElementById('totalCountText');
        const paginationContainer = document.getElementById('paginationButtons');

        if (counter) counter.innerText = allJobs.length.toLocaleString();

        const totalItems = explorerFilteredJobs.length;
        const totalPages = Math.ceil(totalItems / ITEMS_PER_PAGE) || 1;

        if (currentExplorerPage > totalPages) currentExplorerPage = totalPages;
        if (currentExplorerPage < 1) currentExplorerPage = 1;

        const startIdx = (currentExplorerPage - 1) * ITEMS_PER_PAGE;
        const endIdx = Math.min(startIdx + ITEMS_PER_PAGE, totalItems);
        const currentSlice = explorerFilteredJobs.slice(startIdx, endIdx);

        if (rangeText) rangeText.innerText = totalItems > 0 ? `${(startIdx + 1).toLocaleString()}–${endIdx.toLocaleString()}` : '0';
        if (totalText) totalText.innerText = totalItems.toLocaleString();

        if (!container) return;

        if (totalItems === 0) {
            container.innerHTML = `
                <div class="col-span-full py-12 text-center bg-white rounded-2xl border border-neutral-200 p-8 shadow-xs">
                    <p class="text-sm font-bold text-neutral-800">No recruitment notices match your search criteria</p>
                    <p class="text-xs text-neutral-400 mt-1">Try clearing filters or search for another board or exam.</p>
                </div>
            `;
            if (paginationContainer) paginationContainer.innerHTML = '';
            return;
        }

        // Render Cards with Verified Data, Expiry Badges & Official Buttons
        container.innerHTML = currentSlice.map(j => {
            const logo = getRealLogo(j.category_id || j.cat, j.title);
            const slug = j.id || j.slug;
            const title = j.title || 'Government Notification';
            const org = j.org || 'Official Conducting Body';
            const cat = (j.category_id || j.cat || 'GOVT').toUpperCase();
            
            const tLower = title.toLowerCase();
            const sLower = (j.status || '').toLowerCase();
            const cLower = (j.category_id || j.cat || '').toLowerCase();

            const isResult = cLower === 'results' || sLower.includes('result') || tLower.includes('result') || tLower.includes('marks') || tLower.includes('scorecard') || tLower.includes('merit list') || tLower.includes('cut off');
            const isAdmit = !isResult && (cLower === 'admit_cards' || sLower.includes('admit') || tLower.includes('admit card') || tLower.includes('hall ticket') || tLower.includes('call letter'));
            const isAnsKey = !isResult && !isAdmit && (cLower.includes('answer') || sLower.includes('answer key') || tLower.includes('answer key'));

            let badgeCategory = cat;
            let statusClass = 'bg-emerald-50 text-emerald-700 border border-emerald-200';
            let statusText = j.status || 'Active';
            let dateStr = '';
            let dateClass = 'text-rose-600 font-bold bg-rose-50';
            let actionBtnText = 'Apply Official';
            let actionBtnClass = 'bg-emerald-600 hover:bg-emerald-700 text-white';
            let isItemClosed = false;

            if (isResult) {
                badgeCategory = 'RESULTS';
                statusClass = 'bg-purple-50 text-purple-700 border border-purple-200';
                statusText = 'Result Declared';
                dateStr = 'Result Declared';
                dateClass = 'text-purple-700 font-bold bg-purple-50';
                actionBtnText = 'Check Result';
                actionBtnClass = 'bg-purple-600 hover:bg-purple-700 text-white';
            } else if (isAdmit) {
                badgeCategory = 'ADMIT CARD';
                statusClass = 'bg-blue-50 text-blue-700 border border-blue-200';
                statusText = 'Admit Card Out';
                dateStr = 'Admit Card Live';
                dateClass = 'text-blue-700 font-bold bg-blue-50';
                actionBtnText = 'Download Admit Card';
                actionBtnClass = 'bg-blue-600 hover:bg-blue-700 text-white';
            } else if (isAnsKey) {
                badgeCategory = 'ANSWER KEY';
                statusClass = 'bg-amber-50 text-amber-700 border border-amber-200';
                statusText = 'Answer Key Out';
                dateStr = 'Answer Key Live';
                dateClass = 'text-amber-700 font-bold bg-amber-50';
                actionBtnText = 'Check Answer Key';
                actionBtnClass = 'bg-amber-600 hover:bg-amber-700 text-white';
            } else {
                const isExp = j.is_expired === true || sLower.includes('closed');
                if (isExp) {
                    isItemClosed = true;
                    statusClass = 'bg-neutral-100 text-neutral-500 border border-neutral-200';
                    statusText = 'Application Closed';
                    dateStr = j.deadline_display ? `Closed: ${j.deadline_display}` : 'Application Closed';
                    dateClass = 'text-neutral-400 bg-neutral-100';
                } else {
                    dateStr = j.deadline_display ? `Last Date: ${j.deadline_display}` : (j.date || 'Active');
                }
            }

            const qual = j.qualification || 'Check Notification';
            const vacBadge = (j.vac && j.vac !== 'Check Notification') ? `<span class="bg-neutral-100 text-neutral-800 font-bold text-[10px] px-2 py-0.5 rounded-md">${escapeHTML(j.vac)}</span>` : '';
            const salaryBadge = j.salary ? `<span class="bg-amber-50 text-amber-800 font-bold text-[10px] px-2 py-0.5 rounded-md">${escapeHTML(j.salary)}</span>` : '';

            return `
            <div class="bg-white border ${isItemClosed ? 'border-neutral-200/80 opacity-90' : 'border-neutral-200/90 hover:border-blue-500'} rounded-2xl p-4 flex flex-col justify-between transition-all hover:shadow-md group">
                <div>
                    <div class="flex items-start justify-between gap-2 mb-2 flex-wrap">
                        <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md bg-neutral-100 text-neutral-700">
                            ${badgeCategory}
                        </span>
                        <span class="text-[10px] font-bold px-2 py-0.5 rounded-md ${statusClass}">
                            ${escapeHTML(statusText)}
                        </span>
                    </div>

                    <div class="flex items-start gap-3 mb-2.5">
                        <img src="${logo}" alt="Logo" loading="lazy" decoding="async" class="w-10 h-10 rounded-xl p-1 bg-neutral-50 border border-neutral-200 object-contain shrink-0" onerror="this.src='assets/logo-default.svg'">
                        <div class="min-w-0 flex-1">
                            <h3 class="text-xs sm:text-sm font-bold text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-2 leading-snug">
                                <a href="posts/${slug}.html">${escapeHTML(title)}</a>
                            </h3>
                            <p class="text-[11px] text-neutral-500 font-medium truncate mt-0.5">${escapeHTML(org)}</p>
                        </div>
                    </div>

                    <div class="flex flex-wrap items-center gap-1.5 mb-3 text-[10px]">
                        ${vacBadge}
                        <span class="bg-blue-50 text-blue-700 font-semibold px-2 py-0.5 rounded-md">${escapeHTML(qual)}</span>
                        ${salaryBadge}
                        <span class="${dateClass} px-2 py-0.5 rounded-md font-mono">
                            ${escapeHTML(dateStr)}
                        </span>
                    </div>
                </div>

                <div class="pt-3 border-t border-neutral-100 flex items-center justify-between mt-auto gap-2">
                    <div class="flex items-center gap-1.5">
                        <button onclick="if(window.sharePostDirectly){window.sharePostDirectly('${slug}', '${escapeHTML(title)}', '${escapeHTML(org)}', event);}" 
                                class="px-2.5 py-1.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 active:scale-95 text-white shadow-xs transition-all flex items-center gap-1.5 text-xs font-bold cursor-pointer" 
                                title="Share on WhatsApp">
                            <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.711 2.598 2.664-.698c.97.531 1.77.813 2.796.814 3.184 0 5.78-2.587 5.781-5.767 0-3.18-2.597-5.766-5.782-5.766zm9.969 5.766c0 5.514-4.486 10-10 10-1.802 0-3.488-.482-4.947-1.325l-5.053 1.325 1.35-4.929c-.933-1.499-1.35-3.21-1.35-5.071 0-5.514 4.486-10 10-10 5.514 0 10 4.486 10 10z"/></svg>
                            <span>Share</span>
                        </button>
                        <a href="posts/${slug}.html" class="text-xs font-bold text-neutral-700 hover:text-blue-600 px-3 py-1.5 rounded-xl border border-neutral-200 hover:border-blue-300 bg-white transition-colors">
                            Details
                        </a>
                    </div>
                    ${isItemClosed ? `
                        <span class="text-[11px] font-bold text-neutral-400 bg-neutral-100 px-3 py-1.5 rounded-xl cursor-not-allowed">
                            Closed
                        </span>
                    ` : `
                        <a href="${j.apply_url || ('posts/' + slug + '.html')}" target="_blank" rel="noopener noreferrer" class="${actionBtnClass} font-bold text-[11px] px-3.5 py-1.5 rounded-xl transition-colors shadow-2xs flex items-center gap-1">
                            <span>${actionBtnText}</span> &rarr;
                        </a>
                    `}
                </div>
            </div>
            `;
        }).join('');

        // Render Pagination Buttons
        if (paginationContainer) {
            let btnsHtml = '';

            btnsHtml += `
                <button onclick="changeExplorerPage(${currentExplorerPage - 1})" 
                        class="px-3 py-1.5 rounded-xl border border-neutral-200 text-xs font-bold text-neutral-700 hover:bg-neutral-50 transition-colors ${currentExplorerPage <= 1 ? 'opacity-40 cursor-not-allowed' : ''}" 
                        ${currentExplorerPage <= 1 ? 'disabled' : ''}>
                    &larr; Prev
                </button>
            `;

            let startP = Math.max(1, currentExplorerPage - 2);
            let endP = Math.min(totalPages, currentExplorerPage + 2);

            if (startP > 1) {
                btnsHtml += `<button onclick="changeExplorerPage(1)" class="w-8 h-8 rounded-xl border border-neutral-200 text-xs font-bold hover:bg-neutral-50">1</button>`;
                if (startP > 2) btnsHtml += `<span class="text-neutral-400 text-xs px-1">...</span>`;
            }

            for (let p = startP; p <= endP; p++) {
                if (p === currentExplorerPage) {
                    btnsHtml += `<button class="w-8 h-8 rounded-xl bg-blue-600 text-white text-xs font-bold shadow-xs">${p}</button>`;
                } else {
                    btnsHtml += `<button onclick="changeExplorerPage(${p})" class="w-8 h-8 rounded-xl border border-neutral-200 text-xs font-bold text-neutral-700 hover:bg-neutral-50">${p}</button>`;
                }
            }

            if (endP < totalPages) {
                if (endP < totalPages - 1) btnsHtml += `<span class="text-neutral-400 text-xs px-1">...</span>`;
                btnsHtml += `<button onclick="changeExplorerPage(${totalPages})" class="w-8 h-8 rounded-xl border border-neutral-200 text-xs font-bold hover:bg-neutral-50">${totalPages}</button>`;
            }

            btnsHtml += `
                <button onclick="changeExplorerPage(${currentExplorerPage + 1})" 
                        class="px-3 py-1.5 rounded-xl border border-neutral-200 text-xs font-bold text-neutral-700 hover:bg-neutral-50 transition-colors ${currentExplorerPage >= totalPages ? 'opacity-40 cursor-not-allowed' : ''}" 
                        ${currentExplorerPage >= totalPages ? 'disabled' : ''}>
                    Next &rarr;
                </button>
            `;

            paginationContainer.innerHTML = btnsHtml;
        }
    }

    window.changeExplorerPage = function (page) {
        const totalPages = Math.ceil(explorerFilteredJobs.length / ITEMS_PER_PAGE) || 1;
        if (page < 1 || page > totalPages) return;
        currentExplorerPage = page;
        updateExplorerView();

        const el = document.getElementById('allJobsExplorerSection');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    };

    
    window.setExplorerStatusFilter = function (status) {
        currentStatusFilter = status;
        document.querySelectorAll('.exp-status-btn').forEach(btn => {
            const bStatus = btn.getAttribute('data-status');
            const isActive = bStatus === status;
            btn.classList.toggle('active', isActive);
            btn.classList.toggle('bg-blue-600', isActive);
            btn.classList.toggle('text-white', isActive);
            if (!isActive) {
                btn.classList.add('bg-white', 'text-neutral-700', 'border', 'border-neutral-200');
            } else {
                btn.classList.remove('bg-white', 'text-neutral-700', 'border', 'border-neutral-200');
            }
        });
        filterExplorerData();
    };

    window.setExplorerQualFilter = function (qual) {
        currentQualificationFilter = qual;
        filterExplorerData();
    };

    window.setExplorerStateFilter = function (state) {
        currentStateFilter = state;
        filterExplorerData();
    };

    window.setExplorerCategory = function (cat) {
        currentCategory = cat;

        document.querySelectorAll('.exp-cat-btn').forEach(btn => {
            if (btn.getAttribute('data-cat') === cat) {
                btn.className = 'exp-cat-btn active bg-blue-600 text-white px-3.5 py-2 rounded-xl transition-all shadow-xs';
            } else {
                btn.className = 'exp-cat-btn bg-white hover:bg-neutral-50 text-neutral-700 border border-neutral-200 px-3.5 py-2 rounded-xl transition-all';
            }
        });

        filterExplorerData();
    };

    function bindExplorerSearch() {
        const inp = document.getElementById('explorerSearchInput');
        if (inp) {
            inp.addEventListener('input', (e) => {
                currentSearchTerm = e.target.value.toLowerCase().trim();
                filterExplorerData();
            });
        }
    }

    window.filterByTab = function (category) {
        setExplorerCategory(category);
        const el = document.getElementById('allJobsExplorerSection');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    };

    window.triggerSearch = function () {
        const input = document.getElementById('mainSearchInput');
        const dropdown = document.getElementById('searchSuggestionsDropdown');
        if (dropdown) dropdown.classList.add('hidden');
        if (!input) return;
        const q = input.value.toLowerCase().trim();
        currentSearchTerm = q;

        // When searching from top hero search bar, reset category to 'all'
        // so the search is NOT constrained by prior category tabs!
        currentCategory = 'all';
        document.querySelectorAll('.exp-cat-btn').forEach(b => {
            const bCat = (b.getAttribute('data-cat') || '').toLowerCase();
            const isActive = bCat === 'all';
            b.classList.toggle('active', isActive);
            b.classList.toggle('bg-blue-600', isActive);
            b.classList.toggle('text-white', isActive);
            if (!isActive) {
                b.classList.add('bg-white', 'text-neutral-700', 'border', 'border-neutral-200');
                b.classList.remove('bg-blue-600', 'text-white');
            } else {
                b.classList.remove('bg-white', 'text-neutral-700', 'border', 'border-neutral-200');
                b.classList.add('bg-blue-600', 'text-white');
            }
        });

        const expInput = document.getElementById('explorerSearchInput');
        if (expInput) expInput.value = q;

        filterExplorerData();

        const el = document.getElementById('allJobsExplorerSection');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    };

    // Live Homepage Weather & AQI Widget
    let currentHomeLat = 28.6139;
    let currentHomeLon = 77.2090;
    let currentHomeCity = 'Delhi';

    window.setHomeWeatherCity = function(city, lat, lon) {
        currentHomeCity = city;
        currentHomeLat = lat;
        currentHomeLon = lon;

        document.querySelectorAll('.home-city-btn').forEach(btn => {
            if (btn.getAttribute('data-city') === city) {
                btn.className = 'home-city-btn px-2.5 py-1 rounded-lg transition-colors bg-sky-600 text-white';
            } else {
                btn.className = 'home-city-btn px-2.5 py-1 rounded-lg transition-colors text-slate-300 hover:text-white';
            }
        });

        const cityEl = document.getElementById('homeWeatherCity');
        if (cityEl) cityEl.textContent = city;

        fetchHomeWeatherLive(lat, lon);
    };

    async function fetchHomeWeatherLive(lat, lon) {
        const syncEl = document.getElementById('homeLiveSyncStatus');
        if (syncEl) syncEl.textContent = 'Syncing...';

        try {
            const [wRes, aRes] = await Promise.all([
                fetch(`https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current=temperature_2m,weather_code&timezone=Asia%2FKolkata`),
                fetch(`https://air-quality-api.open-meteo.com/v1/air-quality?latitude=${lat}&longitude=${lon}&current=pm2_5,pm10&hourly=pm2_5,pm10&past_days=1&timezone=Asia%2FKolkata`)
            ]);

            const w = await wRes.json();
            const a = await aRes.json();

            if (w && w.current) {
                const tempEl = document.getElementById('homeWeatherTemp');
                const condEl = document.getElementById('homeWeatherCond');
                const iconEl = document.getElementById('homeWeatherIcon');

                const t = Math.round(w.current.temperature_2m);
                if (tempEl) tempEl.textContent = `${t}°C`;

                const code = w.current.weather_code;
                let condText = 'Fair Weather';
                let icon = '🌤️';
                if (code === 0) { condText = 'Clear Sky'; icon = '☀️'; }
                else if (code <= 3) { condText = 'Partly Cloudy'; icon = '🌤️'; }
                else if (code === 45 || code === 48) { condText = 'Fog / Mist'; icon = '🌫️'; }
                else if (code >= 51 && code <= 67) { condText = 'Light Rain'; icon = '🌧️'; }
                else if (code >= 71) { condText = 'Precipitation'; icon = '🌨️'; }

                if (condEl) condEl.textContent = condText;
                if (iconEl) iconEl.textContent = icon;
            }

            if (a) {
                const cur = a.current || {};
                const h = a.hourly || {};
                let pm25 = cur.pm2_5;

                if (h.time && h.time.length > 0 && h.pm2_5) {
                    let nowIdx = h.time.length - 1;
                    if (cur.time) {
                        for (let t = h.time.length - 1; t >= 0; t--) {
                            if (h.time[t].startsWith(cur.time.slice(0, 13))) {
                                nowIdx = t;
                                break;
                            }
                        }
                    }
                    const start = Math.max(0, nowIdx - 23);
                    const s25 = h.pm2_5.slice(start, nowIdx + 1).filter(v => v != null && !isNaN(v) && v >= 0);
                    if (s25.length >= 4) pm25 = s25.reduce((x, y) => x + y, 0) / s25.length;
                }

                // CPCB calculation
                let aqi = 50;
                let cat = 'Good';
                let badgeClass = 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30';

                if (pm25 != null) {
                    if (pm25 <= 30) { aqi = Math.round((50/30) * pm25); cat = 'Good'; badgeClass = 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'; }
                    else if (pm25 <= 60) { aqi = Math.round(((100-51)/(60-30.1)) * (pm25-30.1) + 51); cat = 'Satisfactory'; badgeClass = 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'; }
                    else if (pm25 <= 90) { aqi = Math.round(((200-101)/(90-60.1)) * (pm25-60.1) + 101); cat = 'Moderate'; badgeClass = 'bg-yellow-500/20 text-yellow-400 border border-yellow-500/30'; }
                    else if (pm25 <= 120) { aqi = Math.round(((300-201)/(120-90.1)) * (pm25-90.1) + 201); cat = 'Poor'; badgeClass = 'bg-orange-500/20 text-orange-400 border border-orange-500/30'; }
                    else if (pm25 <= 250) { aqi = Math.round(((400-301)/(250-120.1)) * (pm25-120.1) + 301); cat = 'Very Poor'; badgeClass = 'bg-red-500/20 text-red-400 border border-red-500/30'; }
                    else { aqi = Math.min(500, Math.round(((500-401)/(500-250.1)) * (pm25-250.1) + 401)); cat = 'Severe'; badgeClass = 'bg-rose-900/40 text-rose-400 border border-rose-800'; }
                }

                const badgeEl = document.getElementById('homeAqiBadge');
                if (badgeEl) {
                    badgeEl.className = `inline-flex items-center gap-1 text-[10px] font-black uppercase px-2.5 py-0.5 rounded-full ${badgeClass}`;
                    badgeEl.textContent = `CPCB AQI ${aqi} (${cat})`;
                }
            }

            if (syncEl) syncEl.textContent = 'Live Sync';
        } catch (e) {
            console.error('Home weather fetch error:', e);
            if (syncEl) syncEl.textContent = 'Live Sync';
        }
    }

    window.triggerSearch = function () {
        const input = document.getElementById('mainSearchInput');
        const dropdown = document.getElementById('searchSuggestionsDropdown');
        if (dropdown) dropdown.classList.add('hidden');
        if (!input) return;
        const q = input.value.toLowerCase().trim();
        currentSearchTerm = q;

        const expInput = document.getElementById('explorerSearchInput');
        if (expInput) expInput.value = q;

        filterExplorerData();

        const el = document.getElementById('allJobsExplorerSection');
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    };

    function bindSearch() {
        const input = document.getElementById('mainSearchInput');
        const dropdown = document.getElementById('searchSuggestionsDropdown');
        if (!input) return;

        // Voice Search Recognition for Main Search Bar
        const voiceBtn = document.getElementById('mainVoiceSearchBtn');
        if (voiceBtn) {
            const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
            if (SpeechRec) {
                let isListening = false;
                const rec = new SpeechRec();
                rec.continuous = false;
                rec.interimResults = false;
                rec.lang = 'hi-IN'; // Recognizes both Hindi and Indian-accented English exam names

                rec.onstart = () => {
                    isListening = true;
                    voiceBtn.classList.add('text-red-600', 'animate-pulse', 'bg-red-50');
                    voiceBtn.classList.remove('text-neutral-400');
                    input.placeholder = 'बोलिए, सुन रहे हैं (Listening...)...';
                };

                rec.onresult = (event) => {
                    const transcript = event.results?.[0]?.[0]?.transcript?.trim();
                    if (transcript) {
                        input.value = transcript;
                        if (dropdown) dropdown.classList.add('hidden');
                        triggerSearch();
                    }
                };

                rec.onend = () => {
                    isListening = false;
                    voiceBtn.classList.remove('text-red-600', 'animate-pulse', 'bg-red-50');
                    voiceBtn.classList.add('text-neutral-400');
                    input.placeholder = 'Search for jobs, exams, organizations...';
                };

                rec.onerror = (e) => {
                    console.warn('[RozgarOne Voice Search] Error:', e.error);
                    isListening = false;
                    voiceBtn.classList.remove('text-red-600', 'animate-pulse', 'bg-red-50');
                    voiceBtn.classList.add('text-neutral-400');
                    input.placeholder = 'Search for jobs, exams, organizations...';
                };

                voiceBtn.addEventListener('click', () => {
                    if (isListening) {
                        rec.stop();
                    } else {
                        try {
                            rec.start();
                        } catch (err) {
                            console.warn('[RozgarOne Voice Search] Start failed:', err);
                        }
                    }
                });
            } else {
                voiceBtn.addEventListener('click', () => {
                    alert('Aapke browser mein Voice Search support uplabdh nahi hai. Kripya Chrome ya Google browser mein try karein.');
                });
            }
        }


        input.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                if (dropdown) dropdown.classList.add('hidden');
                triggerSearch();
            } else if (e.key === 'Escape') {
                if (dropdown) dropdown.classList.add('hidden');
            }
        });

        // Autocomplete suggestions on input WITHOUT page jumping / glitching
        input.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase().trim();
            if (!dropdown) return;

            if (query.length < 2) {
                dropdown.classList.add('hidden');
                dropdown.innerHTML = '';
                return;
            }

            // Smart multi-token search in allJobs
            const scored = [];
            (allJobs || []).forEach(j => {
                const res = smartMatchJob(j, query);
                if (res.match) {
                    scored.push({ job: j, score: res.score });
                }
            });
            scored.sort((a, b) => b.score - a.score);
            const matches = scored.slice(0, 6).map(s => s.job);

            if (matches.length === 0) {
                dropdown.innerHTML = `
                    <div class="p-4 text-center text-xs text-neutral-400">
                        No matches found for "<span class="font-bold text-neutral-700">${escapeHTML(query)}</span>"
                    </div>
                `;
                dropdown.classList.remove('hidden');
                return;
            }

            dropdown.innerHTML = `
                <div class="p-2 border-b border-neutral-100 flex items-center justify-between text-[11px] font-bold text-neutral-500 bg-neutral-50/80 px-3">
                    <span>⚡ Quick Suggestions (${matches.length})</span>
                    <span class="text-[10px] text-neutral-400">Click to open or Press Enter</span>
                </div>
                <div class="divide-y divide-neutral-100">
                    ${matches.map(j => {
                        const logo = getRealLogo(j.category_id || j.cat, j.title);
                        const slug = j.id || j.slug;
                        const dateStr = j.date ? `Last Date: ${j.date}` : '';
                        return `
                        <a href="posts/${slug}.html" class="flex items-center gap-3 p-3 hover:bg-blue-50/60 transition-colors group">
                            <img src="${logo}" alt="" class="w-8 h-8 rounded-lg p-0.5 border border-neutral-200 bg-white object-contain shrink-0" onerror="this.src='assets/logo-default.svg?v=7'">
                            <div class="flex-1 min-w-0 text-left">
                                <h4 class="text-xs font-bold text-neutral-900 group-hover:text-blue-600 transition-colors line-clamp-1 leading-tight">
                                    ${escapeHTML(j.title)}
                                </h4>
                                <div class="flex items-center gap-2 mt-0.5 text-[10px] text-neutral-500">
                                    <span class="truncate max-w-[140px]">${escapeHTML(j.org || 'Official Body')}</span>
                                    ${dateStr ? `<span>&bull;</span><span class="text-rose-600 font-medium">${dateStr}</span>` : ''}
                                </div>
                            </div>
                            <span class="text-xs font-bold text-blue-600 opacity-0 group-hover:opacity-100 transition-opacity shrink-0">&rarr;</span>
                        </a>
                        `;
                    }).join('')}
                </div>
                <div class="p-2.5 bg-neutral-50 text-center border-t border-neutral-100">
                    <button onclick="triggerSearch()" class="text-xs font-bold text-blue-600 hover:text-blue-700 flex items-center justify-center gap-1 w-full">
                        <span>Search all notices for "<strong>${escapeHTML(query)}</strong>" in Directory</span>
                        <span>&rarr;</span>
                    </button>
                </div>
            `;
            dropdown.classList.remove('hidden');
        });

        // Close dropdown on outside click
        document.addEventListener('click', (e) => {
            if (dropdown && !dropdown.contains(e.target) && e.target !== input) {
                dropdown.classList.add('hidden');
            }
        });
    }

    init();
})();
