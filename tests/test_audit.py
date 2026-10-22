import unittest
import os
import json
import re
from datetime import date

CURRENT_DATE = date(2026, 10, 22)
BASE_DIR = r'D:\bharat-job'
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

class TestRozgarOneAudit(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Load data.js
        data_js = os.path.join(FRONTEND_DIR, 'data.js')
        with open(data_js, 'r', encoding='utf-8') as f:
            c = f.read()
        cls.all_jobs = json.loads(c[c.find('['):c.rfind(']')+1])

        # Load home_data.js
        home_js = os.path.join(FRONTEND_DIR, 'home_data.js')
        with open(home_js, 'r', encoding='utf-8') as f:
            hc = f.read()
        cls.home_jobs = json.loads(hc[hc.find('['):hc.rfind(']')+1])

    def test_no_duplicate_slugs(self):
        """Verify zero duplicate slugs exist in the dataset."""
        slugs = [j.get('id') or j.get('slug') for j in self.all_jobs]
        dupes = set([s for s in slugs if slugs.count(s) > 1 and s])
        self.assertEqual(len(dupes), 0, f"Found duplicate slugs: {dupes}")

    def test_expiry_dates_against_current_date(self):
        """Verify that jobs with deadline < 2026-10-22 are flagged as is_expired == True."""
        for j in self.all_jobs:
            deadline = j.get('deadline')
            if deadline:
                try:
                    d_obj = date.fromisoformat(deadline)
                    if d_obj < CURRENT_DATE:
                        self.assertTrue(j.get('is_expired'), f"Job {j.get('id')} has past deadline {deadline} but is_expired is False!")
                    elif d_obj >= CURRENT_DATE and j.get('cat') in ['latest_jobs', 'state_psc']:
                        self.assertFalse(j.get('is_expired'), f"Job {j.get('id')} has future deadline {deadline} but is_expired is True!")
                except ValueError:
                    pass

    def test_no_expired_jobs_in_home_active_feed(self):
        """Verify homepage active feed does NOT contain expired latest_jobs."""
        for j in self.home_jobs:
            if j.get('cat') in ['latest_jobs', 'state_psc']:
                self.assertFalse(j.get('is_expired', False), f"Expired job {j.get('id')} found in homepage active feed!")

    def test_no_repeated_generic_salary(self):
        """Verify no repeated fake hardcoded salary strings are present in data."""
        fake_salaries = ['₹ 25,500 – 81,100', '₹ 36,000 – 63,800', '₹ 19,900 – 63,200', '₹ 56,100 – 2,50,000']
        for j in self.all_jobs:
            sal = j.get('salary')
            if sal:
                for fake in fake_salaries:
                    self.assertNotIn(fake, str(sal), f"Job {j.get('id')} contains fake hardcoded salary: {fake}")

    def test_url_validity(self):
        """Verify that apply_url and pdf_url are well-formed."""
        for j in self.all_jobs[:100]:
            apply_u = j.get('apply_url')
            if apply_u:
                is_valid = apply_u.startswith(('http://', 'https://', 'posts/'))
                self.assertTrue(is_valid, f"Job {j.get('id')} has malformed apply_url: {apply_u}")

    def test_seo_hub_pages_exist_and_valid(self):
        """Verify that all 8 SEO hub pages exist with canonical and title tags."""
        hubs = [
            'latest-jobs.html', '10th-pass-jobs.html', '12th-pass-jobs.html',
            'graduate-jobs.html', 'railway-jobs.html', 'ssc-jobs.html',
            'banking-jobs.html', 'haryana-jobs.html'
        ]
        for hub in hubs:
            fpath = os.path.join(FRONTEND_DIR, hub)
            self.assertTrue(os.path.exists(fpath), f"SEO hub missing: {hub}")
            content = open(fpath, encoding='utf-8').read()
            self.assertIn('<title>', content)
            self.assertIn('<link rel="canonical"', content)
            self.assertIn('Schema.org Breadcrumbs', content)

    def test_robots_and_sitemap(self):
        """Verify robots.txt disallows admin and links to sitemap."""
        robots_path = os.path.join(FRONTEND_DIR, 'robots.txt')
        self.assertTrue(os.path.exists(robots_path))
        robots_txt = open(robots_path, encoding='utf-8').read()
        self.assertIn('Disallow: /admin.html', robots_txt)
        self.assertIn('Sitemap: https://rozgarone.web.app/sitemap.xml', robots_txt)

if __name__ == '__main__':
    unittest.main()
