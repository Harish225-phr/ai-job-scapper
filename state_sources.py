"""
State-based Government Job Sources
Maps Indian states to their official recruitment websites
"""

STATE_JOB_SOURCES = {
    # Union Territories & National
    "all india": [
        ("SSC", "https://ssc.nic.in"),
        ("UPSC", "https://upsc.gov.in"),
        ("IBPS", "https://ibps.in"),
        ("Indian Railways", "https://indianrailways.gov.in"),
    ],
    
    # Himachal Pradesh
    "himachal pradesh": [
        ("HPPSC", "https://hppsc.hp.gov.in"),
        ("HP Secretariat", "https://himachal.gov.in"),
    ],
    
    # Haryana
    "haryana": [
        ("HPSC", "https://hpsc.gov.in"),
        ("Staff Selection Haryana", "https://hssc.gov.in"),
    ],
    
    # Punjab  
    "punjab": [
        ("Punjab PSC", "https://ppsc.gov.in"),
        ("Punjab Police", "https://punjabpolice.gov.in"),
    ],
    
    # Uttar Pradesh
    "uttar pradesh": [
        ("UPSC", "https://upsc.gov.in"),
        ("BPSC", "https://bpsc.bih.nic.in"),
    ],
    
    # Bihar
    "bihar": [
        ("BPSC", "https://bpsc.bih.nic.in"),
        ("BSSC", "https://bssc.bihar.gov.in"),
    ],
    
    # Madhya Pradesh
    "madhya pradesh": [
        ("MPSC", "https://mpsc.gov.in"),
        ("MP Police", "https://mppolice.gov.in"),
    ],
    
    # Maharashtra
    "maharashtra": [
        ("MPSC", "https://mpsc.maharashtra.gov.in"),
        ("Maharashtra Police", "https://maharashtra.gov.in"),
    ],
    
    # Gujarat
    "gujarat": [
        ("GPSC", "https://gpsc-ojas.gujarat.gov.in"),
        ("Gujarat Police", "https://gujaratpolice.gov.in"),
    ],
    
    # Rajasthan
    "rajasthan": [
        ("RPSC", "https://rpsc.rajasthan.gov.in"),
        ("Raj Police", "https://rajasthanpolice.gov.in"),
    ],
    
    # Tamil Nadu
    "tamil nadu": [
        ("TNPSC", "https://tnpsc.gov.in"),
        ("TN Police", "https://tnpolice.gov.in"),
    ],
    
    # Karnataka
    "karnataka": [
        ("KPSC", "https://kpsc.kar.gov.in"),
        ("KA Police", "https://ksp.gov.in"),
    ],
    
    # Telangana
    "telangana": [
        ("TSPSC", "https://tspsc.gov.in"),
        ("TS Police", "https://tspolice.gov.in"),
    ],
    
    # Andhra Pradesh
    "andhra pradesh": [
        ("APPSC", "https://appsc.gov.in"),
        ("AP Police", "https://appolice.gov.in"),
    ],
    
    # West Bengal
    "west bengal": [
        ("WBPSC", "https://wbpsc.gov.in"),
        ("WB Police", "https://wbpolice.gov.in"),
    ],
    
    # Kerala
    "kerala": [
        ("KPSC", "https://kpsc.kerala.gov.in"),
        ("Shimla", "https://shimla.nic.in"),
    ],
}


def get_sources_for_state(state_name: str) -> list:
    """
    Get all job sources for a given state
    
    Args:
        state_name: Name of state/UT
        
    Returns:
        List of (source_name, url) tuples
    """
    state_lower = state_name.strip().lower()
    
    # Return state-specific sources
    sources = STATE_JOB_SOURCES.get(state_lower, [])
    
    # Always include national sources
    sources.extend(STATE_JOB_SOURCES.get("all india", []))
    
    # Remove duplicates (keep unique URLs)
    unique_sources = {}
    for name, url in sources:
        if url not in unique_sources:
            unique_sources[url] = name
    
    # Return as (name, url) tuples
    return [(name, url) for url, name in unique_sources.items()]


def get_all_states() -> list:
    """Get list of all available states"""
    return sorted([s for s in STATE_JOB_SOURCES.keys() if s != "all india"])
