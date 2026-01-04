# Monitoring System Setup - Open Source Tools

## Overview

Integrated **Prometheus** + **Grafana** + **Custom Dashboard** for comprehensive collection monitoring.

---

## ✅ What's Integrated

### 1. Prometheus Metrics
- **Endpoint**: `/metrics` (Prometheus format)
- **Custom Endpoint**: `/api/monitoring/metrics` (JSON format)
- **Metrics Tracked**:
  - Collection requests (by source, country, status)
  - Profiles collected (by source, country)
  - API calls (by service, status)
  - Collection duration
  - Errors and rate limits
  - Active collections
  - Database size
  - Profiles per second

### 2. Custom Monitoring Dashboard
- **UI Component**: `/monitoring` page
- **Features**:
  - Real-time metrics
  - Auto-refresh (5s, 10s, 30s, 1m)
  - Charts and graphs
  - Source statistics
  - Country statistics
  - API statistics
  - Prometheus metrics display

### 3. Grafana Dashboard (Optional)
- **Configuration**: `grafana_dashboard.json`
- **Panels**: 8 monitoring panels
- **Metrics**: All Prometheus metrics

---

## 🚀 Quick Start

### Option 1: Use Built-in Dashboard (Easiest)

1. **Access**: http://localhost:3000/monitoring
2. **Features**: All metrics visible in UI
3. **No setup required**: Works immediately

### Option 2: Prometheus + Grafana (Advanced)

#### Step 1: Install Prometheus

```bash
# Download Prometheus
wget https://github.com/prometheus/prometheus/releases/download/v2.45.0/prometheus-2.45.0.linux-amd64.tar.gz
tar xvfz prometheus-*.tar.gz
cd prometheus-*

# Start Prometheus
./prometheus --config.file=../prometheus.yml
```

**Prometheus will be available at**: http://localhost:9090

#### Step 2: Install Grafana

```bash
# Ubuntu/Debian
sudo apt-get install -y software-properties-common
sudo add-apt-repository "deb https://packages.grafana.com/oss/deb stable main"
sudo apt-get update
sudo apt-get install grafana

# Start Grafana
sudo systemctl start grafana-server
sudo systemctl enable grafana-server
```

**Grafana will be available at**: http://localhost:3001

#### Step 3: Configure Grafana

1. **Login**: http://localhost:3001
   - Username: `admin`
   - Password: `admin` (change on first login)

2. **Add Prometheus Data Source**:
   - Configuration → Data Sources → Add data source
   - Select Prometheus
   - URL: `http://localhost:9090`
   - Save & Test

3. **Import Dashboard**:
   - Dashboards → Import
   - Upload `grafana_dashboard.json`
   - Select Prometheus data source
   - Import

---

## 📊 Available Metrics

### Collection Metrics

- `collection_requests_total` - Total collection requests
- `profiles_collected_total` - Total profiles collected
- `collection_duration_seconds` - Collection duration histogram
- `collection_errors_total` - Total errors
- `active_collections` - Active collections gauge
- `profiles_per_second` - Collection rate

### API Metrics

- `api_calls_total` - Total API calls
- Rate limits
- Errors by service

### System Metrics

- `database_size_profiles` - Total profiles in database
- `database_size_companies` - Total companies in database
- Uptime
- Last update time

---

## 🎯 Monitoring Dashboard Features

### Real-time Metrics
- ✅ Total profiles collected
- ✅ Collection rate (profiles/second)
- ✅ Active collections
- ✅ API calls and errors
- ✅ System uptime

### Charts
- ✅ Recent activity timeline
- ✅ Top sources (bar chart)
- ✅ Top countries (bar chart)
- ✅ Source statistics table
- ✅ API statistics table

### Prometheus Integration
- ✅ Prometheus metrics display
- ✅ Export to Prometheus
- ✅ Compatible with Grafana

---

## 🔧 Configuration

### Prometheus Config (`prometheus.yml`)

```yaml
scrape_configs:
  - job_name: 'consensus-backend'
    static_configs:
      - targets: ['localhost:8000']
    metrics_path: '/metrics'
    scrape_interval: 5s
```

### Auto-refresh Settings

In the UI, you can set:
- 5 seconds (default)
- 10 seconds
- 30 seconds
- 1 minute

---

## 📈 Metrics Endpoints

### Prometheus Format
```bash
curl http://localhost:8000/metrics
```

### JSON Format (Custom)
```bash
curl http://localhost:8000/api/monitoring/metrics \
  -H "X-API-Key: demo-api-key-12345"
```

---

## 🎨 Grafana Dashboard Panels

1. **Profiles Collected Over Time** - Line chart
2. **Collection Requests by Source** - Pie chart
3. **API Calls by Service** - Bar chart
4. **Collection Errors** - Line chart
5. **Database Size** - Stat panel
6. **Active Collections** - Stat panel
7. **Profiles per Second** - Stat panel
8. **Collection Duration** - Histogram

---

## ✅ Integration Status

- ✅ **Prometheus Metrics**: Integrated
- ✅ **Custom Dashboard**: Available at `/monitoring`
- ✅ **Real-time Updates**: Auto-refresh enabled
- ✅ **Grafana Config**: Ready to import
- ✅ **Metrics Recording**: Automatic

---

## 🚀 Usage

### Access Monitoring

1. **UI Dashboard**: http://localhost:3000/monitoring
2. **Prometheus**: http://localhost:9090 (if installed)
3. **Grafana**: http://localhost:3001 (if installed)

### View Metrics

**In UI**:
- Navigate to "Monitoring" in sidebar
- View real-time metrics
- Adjust refresh interval
- Export data

**Via API**:
```bash
# Prometheus format
curl http://localhost:8000/metrics

# JSON format
curl http://localhost:8000/api/monitoring/metrics \
  -H "X-API-Key: demo-api-key-12345"
```

---

## 📖 Documentation

- **Prometheus**: https://prometheus.io/docs/
- **Grafana**: https://grafana.com/docs/
- **Custom Dashboard**: See `/monitoring` page

---

## ✅ Ready to Monitor!

**Monitoring is fully integrated and ready to use!**

1. ✅ Prometheus metrics: Available
2. ✅ Custom dashboard: Available at `/monitoring`
3. ✅ Grafana config: Ready to import
4. ✅ Real-time updates: Enabled

**Access monitoring at**: http://localhost:3000/monitoring




