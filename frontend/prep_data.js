/**
 * RozgarOne - Prep Zone (Study Hub) Data
 * Contains Current Affairs PDF Capsules and Interactive CBT Mock Tests
 */

window.ROZGAR_PREP_DATA = {
    pdfs: [
        {
            id: "ssc-ca-oct-2026",
            title: "SSC CGL & CHSL 2026: October Monthly Current Affairs Capsule",
            category: "SSC",
            tags: ["SSC CGL", "SSC CHSL", "Current Affairs", "October 2026"],
            date: "October 2026",
            pages: 38,
            file_size: "3.2 MB",
            downloads: 2480,
            featured: true,
            pdf_url: "assets/pdfs/ssc_current_affairs_oct_2026.pdf",
            highlights: [
                "Complete National & International Summits of October 2026",
                "New Government Appointments & Constitutional Portfolios",
                "Awards, Honors & Sports Milestones (Cricket, Chess, Athletics)",
                "Union Budget & Economic Indices revision for SSC exams",
                "150+ High-Yield One-Liner Practice Questions with Solutions"
            ]
        },
        {
            id: "ssc-gk-static-2026",
            title: "SSC Tier-1 General Awareness: Most Repeated 500 MCQs & Formulas",
            category: "SSC",
            tags: ["SSC CGL", "SSC GD", "Static GK", "Revision Notes"],
            date: "October 2026",
            pages: 52,
            file_size: "4.5 MB",
            downloads: 3820,
            featured: false,
            pdf_url: "assets/pdfs/ssc_gk_booster_500.pdf",
            highlights: [
                "Indian Polity: Articles, Amendments & Fundamental Rights",
                "Modern Indian History: Freedom Movement & Timeline Tables",
                "Physical & Indian Geography: Rivers, National Parks, Biospheres",
                "General Science: High-frequency Physics, Chemistry & Biology points"
            ]
        },
        {
            id: "rrb-ca-speedy-2026",
            title: "Railway RRB NTPC & Group D: 6 Months Current Affairs Booster",
            category: "Railway",
            tags: ["RRB NTPC", "Railway Group D", "Current Affairs"],
            date: "October 2026",
            pages: 44,
            file_size: "3.8 MB",
            downloads: 3150,
            featured: true,
            pdf_url: "assets/pdfs/rrb_current_affairs_booster.pdf",
            highlights: [
                "Indian Railways Mega Projects, Vande Bharat & Bullet Train updates",
                "Science & Technology, ISRO Launches & Defense Exercises",
                "Brand Ambassadors, Books & Authors (2026 Edition)",
                "State Government Schemes & Welfare Portals"
            ]
        },
        {
            id: "bank-ca-economy-2026",
            title: "Banking & Financial Awareness: SBI Clerk & PO Special Capsule",
            category: "Banking",
            tags: ["SBI Clerk", "IBPS PO", "Banking Awareness", "RBI Policies"],
            date: "October 2026",
            pages: 36,
            file_size: "2.9 MB",
            downloads: 1940,
            featured: false,
            pdf_url: "assets/pdfs/banking_awareness_capsule.pdf",
            highlights: [
                "RBI Bi-Monthly Monetary Policy Rates & Guidelines",
                "Important Mergers, Banking Abbreviations & Tech Initiatives",
                "GDP Growth Projections (IMF, World Bank, RBI, CRISIL)",
                "Government Financial Inclusion Schemes (PMJDY, PMSBY, PMJJBY)"
            ]
        }
    ],

    mock_tests: [
        {
            id: "ssc-ca-test-1",
            title: "SSC CGL / CHSL 2026: Live Current Affairs Mock Test #01",
            category: "SSC",
            exam_name: "Staff Selection Commission (SSC)",
            duration_minutes: 15,
            total_marks: 30,
            marks_per_question: 2,
            negative_marking: 0.5,
            attempts: 5420,
            difficulty: "Moderate",
            instructions: "Each question carries 2 marks. There is a penalty of 0.50 marks for every wrong answer. You can mark questions for review and review answers before final submission.",
            questions: [
                {
                    id: 1,
                    q: "Who was appointed as the Chairperson and Chief Executive Officer (CEO) of the Railway Board in 2026?",
                    options: ["Satish Kumar", "Anil Kumar Lahoti", "Suneet Sharma", "Vinod Kumar Yadav"],
                    ans: 0,
                    explanation: "Satish Kumar was appointed as the Chairman and CEO of the Railway Board, succeeding Jaya Varma Sinha."
                },
                {
                    id: 2,
                    q: "Which state government launched the 'Mukhyamantri Yuva Sambal Yojana' for competitive exam aspirants in 2026?",
                    options: ["Uttar Pradesh", "Rajasthan", "Madhya Pradesh", "Bihar"],
                    ans: 1,
                    explanation: "Rajasthan Government expanded and renewed the Mukhyamantri Yuva Sambal Yojana to provide monthly unemployment allowance and free coaching access to unemployed youth."
                },
                {
                    id: 3,
                    q: "In which city was the Global AI & Digital Governance Summit 2026 hosted in India?",
                    options: ["Bengaluru", "New Delhi", "Hyderabad", "Pune"],
                    ans: 1,
                    explanation: "The summit was organized at the Bharat Mandapam in New Delhi, focusing on safe AI deployment and public digital infrastructure."
                },
                {
                    id: 4,
                    q: "Which Indian Naval Ship (INS) successfully completed the historic maritime deployment under 'Operation Samudra Setu 2026'?",
                    options: ["INS Vikrant", "INS Tabar", "INS Kolkata", "INS Mormugao"],
                    ans: 1,
                    explanation: "INS Tabar returned to Indian waters after conducting goodwill visits and maritime security drills across Mediterranean and European nations."
                },
                {
                    id: 5,
                    q: "What is the primary objective of the PM Surya Ghar: Muft Bijli Yojana?",
                    options: ["Subsidized EV charging stations", "Free rooftop solar systems for up to 300 units free electricity", "Free LPG gas cylinder refills", "Solar pump subsidies for large corporate farming"],
                    ans: 1,
                    explanation: "PM Surya Ghar Muft Bijli Yojana aims to provide free electricity up to 300 units every month for 1 crore households by installing rooftop solar systems."
                },
                {
                    id: 6,
                    q: "Who won the Men's Singles title at the US Open 2026 Tennis Championship?",
                    options: ["Jannik Sinner", "Carlos Alcaraz", "Novak Djokovic", "Alexander Zverev"],
                    ans: 0,
                    explanation: "Jannik Sinner defeated Taylor Fritz in straight sets to clinch the US Open Men's Singles Grand Slam title."
                },
                {
                    id: 7,
                    q: "Which Indian airport was awarded the 'Best Regional Airport in South Asia' by Skytrax World Airport Awards?",
                    options: ["GMR Hyderabad International Airport", "Kempegowda International Airport Bengaluru", "Indira Gandhi International Airport Delhi", "Cochin International Airport"],
                    ans: 0,
                    explanation: "GMR Hyderabad International Airport (RGIA) received the prestigious Skytrax award for best regional airport and passenger service excellence."
                },
                {
                    id: 8,
                    q: "What is India's GDP growth rate projected at by the Reserve Bank of India (RBI) for Fiscal Year 2026-27?",
                    options: ["6.2%", "7.0%", "7.2%", "8.1%"],
                    ans: 2,
                    explanation: "The RBI Monetary Policy Committee retained India's real GDP growth projection at 7.2% citing resilient domestic consumption and robust capital expenditure."
                },
                {
                    id: 9,
                    q: "Which organization launched the 'NIRYAT MITRA 2.0' mobile app to support Indian MSME exporters?",
                    options: ["NITI Aayog", "Federation of Indian Export Organisations (FIEO)", "Ministry of Finance", "Reserve Bank of India"],
                    ans: 1,
                    explanation: "FIEO launched the upgraded Niryat Mitra app to provide digital trade data, tariff rates, and export-import compliance for Indian small enterprises."
                },
                {
                    id: 10,
                    q: "Which Indian wildlife sanctuary was officially declared as the 57th Tiger Reserve of India?",
                    options: ["Ratapani Tiger Reserve (Madhya Pradesh)", "Ramgarh Vishdhari (Rajasthan)", "Guru Ghasidas (Chhattisgarh)", "Dholpur-Karauli (Rajasthan)"],
                    ans: 0,
                    explanation: "The National Tiger Conservation Authority (NTCA) approved the declaration of Ratapani Wildlife Sanctuary in MP as a dedicated Tiger Reserve."
                },
                {
                    id: 11,
                    q: "Under which Article of the Indian Constitution is the Union Public Service Commission (UPSC) established?",
                    options: ["Article 280", "Article 315", "Article 324", "Article 352"],
                    ans: 1,
                    explanation: "Article 315 of the Constitution of India provides for the establishment of a Public Service Commission for the Union and a Public Service Commission for each State."
                },
                {
                    id: 12,
                    q: "Who was awarded the 58th Jnanpith Award for lifetime contribution to Indian literature?",
                    options: ["Gulzar and Jagadguru Rambhadracharya", "Damodar Mauzo", "Amitav Ghosh", "Akkitham Achuthan Namboothiri"],
                    ans: 0,
                    explanation: "Renowned Urdu poet and lyricist Gulzar and Sanskrit scholar Jagadguru Rambhadracharya were jointly named recipients of the 58th Jnanpith Award."
                },
                {
                    id: 13,
                    q: "Which Indian state launched the 'Arogya Maitri' Disaster Management Health Cubes in tribal districts?",
                    options: ["Odisha", "Jharkhand", "Chhattisgarh", "Gujarat"],
                    ans: 0,
                    explanation: "Odisha deployed the indigenous portable emergency hospital cubes developed under Project BHISHM for fast medical aid during disasters."
                },
                {
                    id: 14,
                    q: "Which country hosted the 16th BRICS Summit in October 2026?",
                    options: ["Russia", "Brazil", "South Africa", "India"],
                    ans: 0,
                    explanation: "The 16th BRICS Summit was hosted in Kazan, Russia, focusing on global multi-polarity and non-dollar trade settlements."
                },
                {
                    id: 15,
                    q: "What is the theme of World Mental Health Day observed on 10th October?",
                    options: ["Mental Health at Work", "Mental Health is a Universal Human Right", "Make Mental Health a Global Priority", "Healthy Minds, Strong Nations"],
                    ans: 0,
                    explanation: "The official theme designated by the World Federation for Mental Health was 'Mental Health at Work', highlighting workplace wellbeing."
                }
            ]
        },
        {
            id: "ssc-static-gk-test-2",
            title: "SSC CGL / CHSL: Top 15 Indian Polity & Constitutional MCQs",
            category: "SSC",
            exam_name: "Staff Selection Commission (SSC)",
            duration_minutes: 12,
            total_marks: 30,
            marks_per_question: 2,
            negative_marking: 0.5,
            attempts: 3890,
            difficulty: "Easy to Moderate",
            instructions: "Standard SSC CBT rules apply. 2 marks per correct response, 0.5 marks deduction for wrong response.",
            questions: [
                {
                    id: 1,
                    q: "Which Schedule of the Indian Constitution contains the list of 22 Official Languages recognized by India?",
                    options: ["Seventh Schedule", "Eighth Schedule", "Ninth Schedule", "Tenth Schedule"],
                    ans: 1,
                    explanation: "The Eighth Schedule contains the list of 22 recognized official languages of the Republic of India."
                },
                {
                    id: 2,
                    q: "Which Fundamental Right cannot be suspended even during a National Emergency proclaimed under Article 352?",
                    options: ["Right to Freedom of Speech (Article 19)", "Right to Life and Personal Liberty (Article 20 & 21)", "Right to Equality (Article 14)", "Right to Constitutional Remedies (Article 32)"],
                    ans: 1,
                    explanation: "Following the 44th Constitutional Amendment Act 1978, Articles 20 and 21 cannot be suspended under any emergency."
                },
                {
                    id: 3,
                    q: "Who presides over the Joint Sitting of both Houses of Parliament in India?",
                    options: ["President of India", "Vice President (Chairman of Rajya Sabha)", "Speaker of the Lok Sabha", "Chief Justice of India"],
                    ans: 2,
                    explanation: "Article 118(4) stipulates that the Speaker of the Lok Sabha presides over a joint sitting summoned by the President."
                }
            ]
        }
    ]
};
