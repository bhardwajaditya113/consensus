"""
Storage Time Analysis for 10 Billion Profiles
Calculates time required to collect and store ~5PB of data
"""

import math
from datetime import timedelta

def format_time(seconds):
    """Format seconds into human-readable time"""
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        years = seconds / 31536000
        return f"{years:.2f} years"

def calculate_collection_time():
    """Calculate time required for different scenarios"""
    
    print("=" * 80)
    print("STORAGE TIME ANALYSIS: 10 BILLION PROFILES (~5PB)")
    print("=" * 80)
    
    # Constants
    TOTAL_PROFILES = 10_000_000_000  # 10 billion
    TOTAL_STORAGE_PB = 5  # Petabytes
    TOTAL_STORAGE_TB = TOTAL_STORAGE_PB * 1024  # Terabytes
    TOTAL_STORAGE_GB = TOTAL_STORAGE_TB * 1024  # Gigabytes
    TOTAL_STORAGE_BYTES = TOTAL_STORAGE_GB * (1024 ** 3)  # Bytes
    
    AVG_PROFILE_SIZE_KB = 500  # Average profile size in KB (with all data points)
    AVG_PROFILE_SIZE_BYTES = AVG_PROFILE_SIZE_KB * 1024
    
    print(f"\nTarget: {TOTAL_PROFILES:,} profiles")
    print(f"Storage: {TOTAL_STORAGE_PB} PB ({TOTAL_STORAGE_TB:,} TB)")
    print(f"Average Profile Size: {AVG_PROFILE_SIZE_KB} KB")
    print()
    
    # Scenario 1: Single-threaded collection
    print("=" * 80)
    print("SCENARIO 1: SINGLE-THREADED COLLECTION")
    print("=" * 80)
    
    profiles_per_second = 1  # Very conservative
    time_seconds = TOTAL_PROFILES / profiles_per_second
    print(f"Rate: {profiles_per_second} profile/second")
    print(f"Time: {format_time(time_seconds)}")
    print(f"Time: {time_seconds / 31536000:.2f} years")
    
    profiles_per_second = 10
    time_seconds = TOTAL_PROFILES / profiles_per_second
    print(f"\nRate: {profiles_per_second} profiles/second")
    print(f"Time: {format_time(time_seconds)}")
    print(f"Time: {time_seconds / 31536000:.2f} years")
    
    profiles_per_second = 100
    time_seconds = TOTAL_PROFILES / profiles_per_second
    print(f"\nRate: {profiles_per_second} profiles/second")
    print(f"Time: {format_time(time_seconds)}")
    print(f"Time: {time_seconds / 31536000:.2f} years")
    
    # Scenario 2: Parallel collection with API limits
    print("\n" + "=" * 80)
    print("SCENARIO 2: PARALLEL COLLECTION (API RATE LIMITS)")
    print("=" * 80)
    
    # API rate limits (requests per second)
    api_limits = {
        "LinkedIn": 100,  # requests/second (with enterprise)
        "Crunchbase": 50,
        "Twitter": 300,
        "GitHub": 5000,  # authenticated
        "Google Places": 50,
        "Hunter.io": 100,
        "Clearbit": 200,
        "OpenCorporates": 100,
    }
    
    total_api_capacity = sum(api_limits.values())
    profiles_per_second = total_api_capacity / 10  # Assume 10 API calls per profile
    time_seconds = TOTAL_PROFILES / profiles_per_second
    
    print(f"Total API Capacity: {total_api_capacity:,} requests/second")
    print(f"Estimated Profiles/Second: {profiles_per_second:.0f}")
    print(f"Time: {format_time(time_seconds)}")
    print(f"Time: {time_seconds / 31536000:.2f} years")
    
    # Scenario 3: Distributed collection (1000 nodes)
    print("\n" + "=" * 80)
    print("SCENARIO 3: DISTRIBUTED COLLECTION (1000 NODES)")
    print("=" * 80)
    
    nodes = 1000
    profiles_per_second_per_node = 10
    total_profiles_per_second = nodes * profiles_per_second_per_node
    time_seconds = TOTAL_PROFILES / total_profiles_per_second
    
    print(f"Nodes: {nodes:,}")
    print(f"Profiles/Second/Node: {profiles_per_second_per_node}")
    print(f"Total Profiles/Second: {total_profiles_per_second:,}")
    print(f"Time: {format_time(time_seconds)}")
    print(f"Time: {time_seconds / 86400:.2f} days")
    print(f"Time: {time_seconds / 31536000:.2f} years")
    
    # Scenario 4: Large-scale distributed (10,000 nodes)
    print("\n" + "=" * 80)
    print("SCENARIO 4: LARGE-SCALE DISTRIBUTED (10,000 NODES)")
    print("=" * 80)
    
    nodes = 10000
    profiles_per_second_per_node = 10
    total_profiles_per_second = nodes * profiles_per_second_per_node
    time_seconds = TOTAL_PROFILES / total_profiles_per_second
    
    print(f"Nodes: {nodes:,}")
    print(f"Profiles/Second/Node: {profiles_per_second_per_node}")
    print(f"Total Profiles/Second: {total_profiles_per_second:,}")
    print(f"Time: {format_time(time_seconds)}")
    print(f"Time: {time_seconds / 86400:.2f} days")
    print(f"Time: {time_seconds / 3600:.2f} hours")
    
    # Scenario 5: Storage write speed
    print("\n" + "=" * 80)
    print("SCENARIO 5: STORAGE WRITE SPEED LIMITATIONS")
    print("=" * 80)
    
    # Storage write speeds
    storage_speeds = {
        "HDD (Single)": 150 * (1024**2),  # 150 MB/s
        "SSD (Single)": 500 * (1024**2),  # 500 MB/s
        "NVMe (Single)": 3000 * (1024**2),  # 3 GB/s
        "Cloud Storage (Single)": 100 * (1024**2),  # 100 MB/s
        "Distributed Storage (100 nodes)": 100 * (1024**2) * 100,  # 10 GB/s
        "Distributed Storage (1000 nodes)": 100 * (1024**2) * 1000,  # 100 GB/s
    }
    
    for storage_type, speed_bytes_per_sec in storage_speeds.items():
        time_seconds = TOTAL_STORAGE_BYTES / speed_bytes_per_sec
        print(f"\n{storage_type}:")
        print(f"  Speed: {speed_bytes_per_sec / (1024**3):.2f} GB/s")
        print(f"  Time: {format_time(time_seconds)}")
        if time_seconds < 31536000:
            print(f"  Time: {time_seconds / 86400:.2f} days")
        else:
            print(f"  Time: {time_seconds / 31536000:.2f} years")
    
    # Scenario 6: Network bandwidth
    print("\n" + "=" * 80)
    print("SCENARIO 6: NETWORK BANDWIDTH LIMITATIONS")
    print("=" * 80)
    
    network_speeds = {
        "1 Gbps": 1 * (1024**3) / 8,  # 1 Gbps in bytes/sec
        "10 Gbps": 10 * (1024**3) / 8,
        "100 Gbps": 100 * (1024**3) / 8,
        "1 Tbps": 1 * (1024**4) / 8,
    }
    
    for network_type, speed_bytes_per_sec in network_speeds.items():
        time_seconds = TOTAL_STORAGE_BYTES / speed_bytes_per_sec
        print(f"\n{network_type}:")
        print(f"  Speed: {speed_bytes_per_sec / (1024**3):.2f} GB/s")
        print(f"  Time: {format_time(time_seconds)}")
        if time_seconds < 31536000:
            print(f"  Time: {time_seconds / 86400:.2f} days")
        else:
            print(f"  Time: {time_seconds / 31536000:.2f} years")
    
    # Realistic scenario
    print("\n" + "=" * 80)
    print("REALISTIC SCENARIO: OPTIMIZED COLLECTION")
    print("=" * 80)
    
    # Assumptions:
    # - 10,000 collection nodes
    # - 50 profiles/second per node (with caching, batching)
    # - Distributed storage (1000 nodes, 1 GB/s each = 1 TB/s)
    # - 1 Gbps network per node
    
    nodes = 10000
    profiles_per_second_per_node = 50
    total_profiles_per_second = nodes * profiles_per_second_per_node
    
    collection_time = TOTAL_PROFILES / total_profiles_per_second
    
    storage_nodes = 1000
    storage_speed_per_node = 1 * (1024**3)  # 1 GB/s per node
    total_storage_speed = storage_nodes * storage_speed_per_node
    storage_time = TOTAL_STORAGE_BYTES / total_storage_speed
    
    # Network bandwidth
    network_bandwidth = nodes * (1 * (1024**3) / 8)  # 1 Gbps per node
    network_time = TOTAL_STORAGE_BYTES / network_bandwidth
    
    bottleneck_time = max(collection_time, storage_time, network_time)
    
    print(f"Collection Nodes: {nodes:,}")
    print(f"Profiles/Second/Node: {profiles_per_second_per_node}")
    print(f"Total Profiles/Second: {total_profiles_per_second:,}")
    print(f"\nCollection Time: {format_time(collection_time)} ({collection_time / 86400:.2f} days)")
    print(f"Storage Write Time: {format_time(storage_time)} ({storage_time / 86400:.2f} days)")
    print(f"Network Transfer Time: {format_time(network_time)} ({network_time / 86400:.2f} days)")
    print(f"\nBottleneck Time: {format_time(bottleneck_time)} ({bottleneck_time / 86400:.2f} days)")
    print(f"Bottleneck Time: {bottleneck_time / 31536000:.2f} years")
    
    # Phased approach
    print("\n" + "=" * 80)
    print("PHASED APPROACH (MORE REALISTIC)")
    print("=" * 80)
    
    phases = [
        {"name": "Phase 1: Investors", "profiles": 2_000_000, "duration_days": 30},
        {"name": "Phase 2: Professionals", "profiles": 500_000_000, "duration_days": 365},
        {"name": "Phase 3: Academics", "profiles": 300_000_000, "duration_days": 180},
        {"name": "Phase 4: General (Year 1)", "profiles": 2_000_000_000, "duration_days": 365},
        {"name": "Phase 5: General (Year 2)", "profiles": 2_000_000_000, "duration_days": 365},
        {"name": "Phase 6: General (Year 3)", "profiles": 2_000_000_000, "duration_days": 365},
        {"name": "Phase 7: Remaining", "profiles": 3_198_000_000, "duration_days": 730},
    ]
    
    total_days = 0
    total_profiles_collected = 0
    
    for phase in phases:
        total_days += phase["duration_days"]
        total_profiles_collected += phase["profiles"]
        print(f"\n{phase['name']}:")
        print(f"  Profiles: {phase['profiles']:,}")
        print(f"  Duration: {phase['duration_days']} days ({phase['duration_days']/30:.1f} months)")
        print(f"  Rate: {phase['profiles'] / (phase['duration_days'] * 86400):.0f} profiles/second")
        print(f"  Cumulative: {total_profiles_collected:,} profiles in {total_days} days ({total_days/365:.1f} years)")
    
    print(f"\n{'='*80}")
    print(f"TOTAL TIME: {total_days} days ({total_days/365:.2f} years)")
    print(f"TOTAL PROFILES: {total_profiles_collected:,}")
    print(f"{'='*80}")
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY & RECOMMENDATIONS")
    print("=" * 80)
    print("""
Key Factors:
1. API Rate Limits: Major bottleneck (LinkedIn, Crunchbase, etc.)
2. Storage Write Speed: Can be parallelized with distributed storage
3. Network Bandwidth: Requires high-bandwidth infrastructure
4. Data Processing: Profile matching, deduplication adds overhead

Realistic Timeline:
- Phase 1 (Investors): 1 month
- Phase 2-3 (Professionals/Academics): 1.5 years
- Phase 4-7 (General Population): 3-5 years
- Total: 5-7 years for full 10B profiles

Optimization Strategies:
1. Use distributed collection (10,000+ nodes)
2. Implement caching and batching
3. Use distributed storage (1000+ nodes)
4. Prioritize high-value profiles first
5. Continuous collection (not one-time)
6. Leverage multiple data sources in parallel
7. Use CDN and edge storage for faster writes

Cost Considerations:
- Infrastructure: $50K-200K/month
- API Costs: $20K-100K/month
- Storage: $10K-50K/month
- Total: $80K-350K/month
    """)

if __name__ == "__main__":
    calculate_collection_time()





