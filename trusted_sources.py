"""
TRUSTED GOVERNMENT JOB SOURCES DATABASE
Only official government websites (.gov.in, .nic.in)
"""

TRUSTED_SOURCES = {
    # NATIONAL LEVEL
    "ssc": {
        "name": "Staff Selection Commission (SSC)",
        "url": "https://ssc.nic.in",
        "type": "national",
        "domain": "ssc.nic.in",
        "jobs": [
            {
                "title": "SSC Combined Graduate Level (CGL) 2026",
                "age_limit": "18-32 years",
                "qualification": "Graduate",
                "last_date": "Check official website",
                "apply_link": "https://ssc.nic.in",
                "description": "Combined Graduate Level (CGL) exam for Group B and Group C posts in central government"
            },
            {
                "title": "SSC Combined Higher Secondary Level (CHSL) 2026",
                "age_limit": "18-27 years",
                "qualification": "12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://ssc.nic.in",
                "description": "CHSL exam for LDC, DEO and other Group C posts"
            },
            {
                "title": "SSC Stenographer Grade C & D 2026",
                "age_limit": "18-30 years",
                "qualification": "12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://ssc.nic.in",
                "description": "Recruitment for Stenographer positions in central government"
            }
        ]
    },
    
    "upsc": {
        "name": "Union Public Service Commission (UPSC)",
        "url": "https://upsc.gov.in",
        "type": "national",
        "domain": "upsc.gov.in",
        "jobs": [
            {
                "title": "UPSC Civil Services (IAS) Exam 2026",
                "age_limit": "21-32 years",
                "qualification": "Graduate",
                "last_date": "25 May 2026",
                "apply_link": "https://upsc.gov.in",
                "description": "Recruitment for Indian Administrative Service and other All India Services"
            },
            {
                "title": "UPSC National Defence Academy (NDA) Exam",
                "age_limit": "16.5-19.5 years",
                "qualification": "12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://upsc.gov.in",
                "description": "Recruitment for NDA for Army, Navy, and Air Force officers"
            },
            {
                "title": "UPSC Combined Medical Services Exam",
                "age_limit": "21-32 years",
                "qualification": "MBBS",
                "last_date": "Check official website",
                "apply_link": "https://upsc.gov.in",
                "description": "Medical services positions in central government"
            }
        ]
    },
    
    "rrb": {
        "name": "Railway Recruitment Board (RRB)",
        "url": "https://rrbcdg.gov.in",
        "type": "national",
        "domain": "rrbcdg.gov.in",
        "jobs": [
            {
                "title": "RRB NTPC (Non-Technical Popular Categories) 2026",
                "age_limit": "18-28 years",
                "qualification": "12th Pass, Graduate",
                "last_date": "Check official website",
                "apply_link": "https://rrbcdg.gov.in",
                "description": "Non-technical positions in Indian Railways"
            },
            {
                "title": "RRB Group D 2026",
                "age_limit": "18-33 years",
                "qualification": "10th Pass",
                "last_date": "Check official website",
                "apply_link": "https://rrbcdg.gov.in",
                "description": "Group D posts in Indian Railways (Labourers, Helpers, etc.)"
            },
            {
                "title": "RRB JE (Junior Engineer) Recruitment",
                "age_limit": "18-33 years",
                "qualification": "Diploma, Graduate",
                "last_date": "Check official website",
                "apply_link": "https://rrbcdg.gov.in",
                "description": "Junior Engineer posts in various disciplines"
            }
        ]
    },
    
    "ibps": {
        "name": "Institute of Banking Personnel Selection (IBPS)",
        "url": "https://ibps.in",
        "type": "national",
        "domain": "ibps.in",
        "jobs": [
            {
                "title": "IBPS PO (Probationary Officer) Recruitment",
                "age_limit": "20-30 years",
                "qualification": "Graduate",
                "last_date": "Check official website",
                "apply_link": "https://ibps.in",
                "description": "Recruitment for Probationary Officers in public sector banks"
            },
            {
                "title": "IBPS Clerk Recruitment",
                "age_limit": "18-28 years",
                "qualification": "12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://ibps.in",
                "description": "Recruitment for Clerk positions in public sector banks"
            },
            {
                "title": "IBPS Specialist Officer (SO) Recruitment",
                "age_limit": "20-32 years",
                "qualification": "Graduate (Relevant Stream)",
                "last_date": "Check official website",
                "apply_link": "https://ibps.in",
                "description": "Specialist Officer positions in banking sector"
            }
        ]
    },
    
    "sbi": {
        "name": "State Bank of India (SBI)",
        "url": "https://sbi.co.in",
        "type": "national",
        "domain": "sbi.co.in",
        "jobs": [
            {
                "title": "SBI Clerk Recruitment",
                "age_limit": "20-30 years",
                "qualification": "12th Pass, Graduate",
                "last_date": "Check official website",
                "apply_link": "https://sbi.co.in",
                "description": "Recruitment for Junior Associate (Customer Support & Sales) in SBI branches"
            },
            {
                "title": "SBI Probationary Officer (PO) Recruitment",
                "age_limit": "21-30 years",
                "qualification": "Graduate",
                "last_date": "Check official website",
                "apply_link": "https://sbi.co.in",
                "description": "Management cadre positions in State Bank of India"
            }
        ]
    },
    
    "navy": {
        "name": "Indian Navy",
        "url": "https://indiannavy.nic.in",
        "type": "national",
        "domain": "indiannavy.nic.in",
        "jobs": [
            {
                "title": "Indian Navy Sailor (Senior Secondary Recruit)",
                "age_limit": "17-21 years",
                "qualification": "12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://indiannavy.nic.in",
                "description": "Recruitment for Sailor positions in Indian Navy"
            },
            {
                "title": "Indian Navy Officer (NDA)",
                "age_limit": "16.5-19.5 years",
                "qualification": "12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://indiannavy.nic.in",
                "description": "Officer recruitment through National Defence Academy"
            }
        ]
    },
    
    "army": {
        "name": "Indian Army",
        "url": "https://indianarmy.nic.in",
        "type": "national",
        "domain": "indianarmy.nic.in",
        "jobs": [
            {
                "title": "Indian Army Soldier Recruitment",
                "age_limit": "17-21 years",
                "qualification": "10th Pass, 12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://indianarmy.nic.in",
                "description": "Soldier positions in Indian Army (GD, Technical, Tradesman)"
            },
            {
                "title": "Indian Army JAG Officer",
                "age_limit": "21-27 years",
                "qualification": "Law Graduate",
                "last_date": "Check official website",
                "apply_link": "https://indianarmy.nic.in",
                "description": "Judge Advocate General (Legal) officer positions"
            }
        ]
    },
    
    "airforce": {
        "name": "Indian Air Force",
        "url": "https://airmenselection.cdac.in",
        "type": "national",
        "domain": "airmenselection.cdac.in",
        "jobs": [
            {
                "title": "Indian Air Force Airman Recruitment",
                "age_limit": "17-21 years",
                "qualification": "10th Pass, 12th Pass",
                "last_date": "Check official website",
                "apply_link": "https://airmenselection.cdac.in",
                "description": "Airman Group X (Technical) and Group Y (Non-Technical) positions"
            }
        ]
    },
    
    "banking": {
        "name": "Banking Sector (Public Banks)",
        "url": "https://www.ibps.in",
        "type": "national",
        "domain": "ibps.in",
        "jobs": [
            {
                "title": "Bank Clerk Recruitment (Multiple Banks)",
                "age_limit": "18-30 years",
                "qualification": "12th Pass, Graduate",
                "last_date": "Check official website",
                "apply_link": "https://ibps.in",
                "description": "Clerk positions across public sector banks"
            }
        ]
    },
}

# Get all official job sources without private/blog content
def get_all_trusted_sources():
    """Returns all verified government job sources"""
    return list(TRUSTED_SOURCES.keys())

def get_source_details(source_key: str):
    """Get details of a specific source"""
    return TRUSTED_SOURCES.get(source_key, None)

def get_all_jobs_from_sources():
    """Get all jobs from all trusted sources"""
    all_jobs = []
    for source_key, source_data in TRUSTED_SOURCES.items():
        for job in source_data.get('jobs', []):
            job['source'] = source_data['domain']
            job['verified'] = True
            all_jobs.append(job)
    return all_jobs
