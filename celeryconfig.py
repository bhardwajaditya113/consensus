"""
Celery Configuration for Hybrid Distributed Collector
"""

broker_url = 'redis://localhost:6379/0'
result_backend = 'redis://localhost:6379/0'

task_serializer = 'json'
accept_content = ['json']
result_serializer = 'json'
timezone = 'UTC'
enable_utc = True

# Task settings
task_acks_late = True
task_reject_on_worker_lost = True
task_time_limit = 3600  # 1 hour max per task
task_soft_time_limit = 3300  # 55 minutes soft limit

# Worker settings
worker_prefetch_multiplier = 4
worker_max_tasks_per_child = 1000

# Result settings
result_expires = 3600  # 1 hour

# Routing
task_routes = {
    'hybrid_distributed_collector.collect_investors_for_country': {'queue': 'collection'},
    'hybrid_distributed_collector.collect_comprehensive_for_country': {'queue': 'collection'},
    'hybrid_distributed_collector.collect_priority_countries_batch': {'queue': 'batch'},
    'hybrid_distributed_collector.collect_all_countries_batch': {'queue': 'batch'},
}




