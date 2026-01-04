"""
Monitoring System - Prometheus Metrics + Custom Metrics
Open-source monitoring for collection system
"""

from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response
from fastapi.responses import PlainTextResponse
from typing import Dict
import time
from datetime import datetime

# Prometheus Metrics
collection_requests_total = Counter(
    'collection_requests_total',
    'Total collection requests',
    ['source', 'country', 'status']
)

collection_duration_seconds = Histogram(
    'collection_duration_seconds',
    'Collection duration in seconds',
    ['source', 'country']
)

profiles_collected_total = Counter(
    'profiles_collected_total',
    'Total profiles collected',
    ['source', 'country']
)

api_calls_total = Counter(
    'api_calls_total',
    'Total API calls',
    ['service', 'status']
)

collection_errors_total = Counter(
    'collection_errors_total',
    'Total collection errors',
    ['source', 'error_type']
)

active_collections = Gauge(
    'active_collections',
    'Number of active collections',
    ['source']
)

profiles_per_second = Gauge(
    'profiles_per_second',
    'Profiles collected per second',
    ['source']
)

database_size = Gauge(
    'database_size_profiles',
    'Total profiles in database'
)

database_size_companies = Gauge(
    'database_size_companies',
    'Total companies in database'
)

# Custom Metrics Store
class MetricsStore:
    """In-memory metrics store for real-time monitoring"""
    
    def __init__(self):
        self.metrics = {
            'collection_stats': {
                'total_requests': 0,
                'total_profiles': 0,
                'total_errors': 0,
                'active_collections': 0,
                'profiles_per_second': 0.0,
                'avg_duration': 0.0,
                'by_source': {},
                'by_country': {},
                'recent_activity': []
            },
            'api_stats': {
                'total_calls': 0,
                'by_service': {},
                'errors': 0,
                'rate_limits': 0
            },
            'system_stats': {
                'uptime_seconds': 0,
                'start_time': datetime.now().isoformat(),
                'database_size': 0,
                'last_update': datetime.now().isoformat()
            }
        }
        self.start_time = time.time()
    
    def record_collection(self, source: str, country: str, profiles: int, duration: float, status: str = 'success'):
        """Record a collection event"""
        # Update Prometheus metrics
        collection_requests_total.labels(source=source, country=country, status=status).inc()
        collection_duration_seconds.labels(source=source, country=country).observe(duration)
        profiles_collected_total.labels(source=source, country=country).inc(profiles)
        
        # Update custom metrics
        self.metrics['collection_stats']['total_requests'] += 1
        self.metrics['collection_stats']['total_profiles'] += profiles
        
        if status != 'success':
            self.metrics['collection_stats']['total_errors'] += 1
            collection_errors_total.labels(source=source, error_type=status).inc()
        
        # Update by source
        if source not in self.metrics['collection_stats']['by_source']:
            self.metrics['collection_stats']['by_source'][source] = {
                'requests': 0,
                'profiles': 0,
                'errors': 0,
                'avg_duration': 0.0
            }
        
        src_stats = self.metrics['collection_stats']['by_source'][source]
        src_stats['requests'] += 1
        src_stats['profiles'] += profiles
        if status != 'success':
            src_stats['errors'] += 1
        
        # Update average duration
        total_duration = src_stats['avg_duration'] * (src_stats['requests'] - 1) + duration
        src_stats['avg_duration'] = total_duration / src_stats['requests']
        
        # Update by country
        if country not in self.metrics['collection_stats']['by_country']:
            self.metrics['collection_stats']['by_country'][country] = 0
        self.metrics['collection_stats']['by_country'][country] += profiles
        
        # Add to recent activity
        self.metrics['collection_stats']['recent_activity'].append({
            'timestamp': datetime.now().isoformat(),
            'source': source,
            'country': country,
            'profiles': profiles,
            'duration': duration,
            'status': status
        })
        
        # Keep only last 100 activities
        if len(self.metrics['collection_stats']['recent_activity']) > 100:
            self.metrics['collection_stats']['recent_activity'] = \
                self.metrics['collection_stats']['recent_activity'][-100:]
        
        # Update profiles per second
        elapsed = time.time() - self.start_time
        if elapsed > 0:
            self.metrics['collection_stats']['profiles_per_second'] = \
                self.metrics['collection_stats']['total_profiles'] / elapsed
            profiles_per_second.labels(source=source).set(
                self.metrics['collection_stats']['profiles_per_second']
            )
    
    def record_api_call(self, service: str, status: str = 'success'):
        """Record an API call"""
        api_calls_total.labels(service=service, status=status).inc()
        
        self.metrics['api_stats']['total_calls'] += 1
        
        if service not in self.metrics['api_stats']['by_service']:
            self.metrics['api_stats']['by_service'][service] = {
                'calls': 0,
                'errors': 0,
                'rate_limits': 0
            }
        
        svc_stats = self.metrics['api_stats']['by_service'][service]
        svc_stats['calls'] += 1
        
        if status == 'error':
            self.metrics['api_stats']['errors'] += 1
            svc_stats['errors'] += 1
        elif status == 'rate_limit':
            self.metrics['api_stats']['rate_limits'] += 1
            svc_stats['rate_limits'] += 1
    
    def set_active_collections(self, source: str, count: int):
        """Set number of active collections"""
        active_collections.labels(source=source).set(count)
        self.metrics['collection_stats']['active_collections'] = count
    
    def update_database_size(self, profiles: int, companies: int):
        """Update database size metrics"""
        database_size.set(profiles)
        database_size_companies.set(companies)
        self.metrics['system_stats']['database_size'] = profiles
    
    def get_metrics(self, people_db=None, company_db=None) -> Dict:
        """Get all metrics"""
        # Update uptime
        self.metrics['system_stats']['uptime_seconds'] = int(time.time() - self.start_time)
        self.metrics['system_stats']['last_update'] = datetime.now().isoformat()
        
        # Update database size from actual database if provided
        if people_db:
            try:
                db_stats = people_db.get_statistics()
                total_profiles = db_stats.get('total_profiles', 0)
                self.metrics['system_stats']['database_size'] = total_profiles
                self.metrics['collection_stats']['total_profiles'] = total_profiles
                database_size.set(total_profiles)
            except:
                pass
        
        if company_db:
            try:
                company_stats = company_db.get_statistics()
                total_companies = company_stats.get('total_companies', 0)
                database_size_companies.set(total_companies)
            except:
                pass
        
        return self.metrics
    
    def get_prometheus_metrics(self) -> str:
        """Get Prometheus metrics in text format"""
        return generate_latest().decode('utf-8')


# Global metrics store
metrics_store = MetricsStore()


def get_metrics_endpoint():
    """FastAPI endpoint for Prometheus metrics"""
    return PlainTextResponse(
        content=metrics_store.get_prometheus_metrics(),
        media_type=CONTENT_TYPE_LATEST
    )


def get_custom_metrics_endpoint():
    """FastAPI endpoint for custom metrics (JSON)"""
    return metrics_store.get_metrics()

