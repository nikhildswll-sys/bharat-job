path = r"D:\bharat-job\scripts\generate_all_reliance_jobs.py"
with open(path, "r", encoding="utf-8") as f:
    code = f.read()

# Replace the PDF link in create_corporate_post_page
old_row = """                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Download Official Notification &amp; Job Handout (PDF)
                            </td>
                            <td class="py-3 px-4 text-rose-600 font-semibold">Official PDF / Docs</td>
                            <td class="py-3 px-4 text-right">
                                <a href="{official_apply_url}" target="_blank" rel="noopener noreferrer" class="px-3 py-1 bg-rose-50 dark:bg-rose-950 text-rose-700 dark:text-rose-300 hover:bg-rose-100 font-bold rounded-xl inline-flex items-center gap-1 transition-colors border border-rose-200 dark:border-rose-800">
                                    <span>Download PDF</span>
                                    <span>&darr;</span>
                                </a>
                            </td>
                        </tr>"""

new_row = """                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-4 font-bold text-slate-900 dark:text-white">
                                Download Official Notification &amp; Job Handout (PDF)
                            </td>
                            <td class="py-3 px-4 text-rose-600 font-semibold">Official PDF / Docs</td>
                            <td class="py-3 px-4 text-right">
                                <a href="../assets/docs/{pdf_file}" target="_blank" download class="px-3 py-1 bg-rose-50 dark:bg-rose-950 text-rose-700 dark:text-rose-300 hover:bg-rose-100 font-bold rounded-xl inline-flex items-center gap-1 transition-colors border border-rose-200 dark:border-rose-800 shadow-xs">
                                    <span>Download PDF</span>
                                    <span>&darr;</span>
                                </a>
                            </td>
                        </tr>"""

code = code.replace(old_row, new_row)
code = code.replace('logo_file = job.get("logo_file", "logo-jio.svg")', 'logo_file = job.get("logo_file", "logo-jio.svg")\n    pdf_file = job["slug"].replace(".html", ".pdf")')

with open(path, "w", encoding="utf-8") as f:
    f.write(code)

print("Updated generate_all_reliance_jobs.py with direct PDF download link!")
