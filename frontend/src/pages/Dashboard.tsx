import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api, { AdvancedEvent, HeartbeatEvent, HealthMonitorEvent } from '../api/client';
import EventTable from '../components/EventTable';
import TrendChart from '../components/TrendChart';
import { format, subDays } from 'date-fns';

const Dashboard: React.FC = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [stats, setStats] = useState({
    advanced: 0,
    heartbeat: 0,
    uj: 0,
    total: 0,
  });
  const [latestEvents, setLatestEvents] = useState<any[]>([]);
  const [trendData, setTrendData] = useState<any[]>([]);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Fetch recent events from each type
      const [advancedRes, heartbeatRes, healthRes] = await Promise.all([
        api.getAdvancedEvents({ limit: 10, page: 1 }),
        api.getHeartbeatEvents({ limit: 10, page: 1 }),
        api.getHealthMonitorEvents({ limit: 10, page: 1 }),
      ]);

      // Calculate stats
      const advancedCount = advancedRes.total;
      const heartbeatCount = heartbeatRes.total;
      const ujCount = healthRes.total;
      const total = advancedCount + heartbeatCount + ujCount;

      setStats({
        advanced: advancedCount,
        heartbeat: heartbeatCount,
        uj: ujCount,
        total,
      });

      // Combine latest events
      const combined = [
        ...advancedRes.items.map((e) => ({ ...e, event_type: 'advanced' })),
        ...heartbeatRes.items.map((e) => ({ ...e, event_type: 'heartbeat' })),
        ...healthRes.items.map((e) => ({ ...e, event_type: 'uj' })),
      ]
        .sort((a, b) => new Date(b.time_utc).getTime() - new Date(a.time_utc).getTime())
        .slice(0, 20);

      setLatestEvents(combined);

      // Load trend data (last 24 hours)
      const fromTime = subDays(new Date(), 1).toISOString();
      const [advancedTrend, heartbeatTrend] = await Promise.all([
        api.getAdvancedEvents({ from: fromTime, limit: 100 }),
        api.getHeartbeatEvents({ from: fromTime, limit: 100 }),
      ]);

      // Prepare trend data for event rate
      const trendMap = new Map<string, number>();
      [...advancedTrend.items, ...heartbeatTrend.items].forEach((event) => {
        const hour = format(new Date(event.time_utc), 'yyyy-MM-dd HH:00');
        trendMap.set(hour, (trendMap.get(hour) || 0) + 1);
      });

      const trendArray = Array.from(trendMap.entries())
        .map(([time, count]) => ({
          time,
          value: count,
        }))
        .sort((a, b) => a.time.localeCompare(b.time));

      setTrendData(trendArray);
    } catch (err: any) {
      setError(err.message || 'Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const handleDeviceClick = (deviceId: string) => {
    navigate(`/devices/${deviceId}`);
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  if (error) {
    return <div className="error">Error: {error}</div>;
  }

  return (
    <div>
      <div className="page-header">
        <h1>Dashboard</h1>
        <p>Overview of Sigfox Repeater Data Pipeline</p>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Events</h3>
          <div className="value">{stats.total.toLocaleString()}</div>
        </div>
        <div className="stat-card">
          <h3>Advanced Events</h3>
          <div className="value">{stats.advanced.toLocaleString()}</div>
        </div>
        <div className="stat-card">
          <h3>Heartbeat Events</h3>
          <div className="value">{stats.heartbeat.toLocaleString()}</div>
        </div>
        <div className="stat-card">
          <h3>UJ Health Events</h3>
          <div className="value">{stats.uj.toLocaleString()}</div>
        </div>
      </div>

      {trendData.length > 0 && (
        <TrendChart
          data={trendData}
          title="Event Rate (Last 24 Hours)"
          dataKey="value"
          color="#3498db"
        />
      )}

      <div className="card">
        <h2>Latest Events</h2>
        <EventTable events={latestEvents} onDeviceClick={handleDeviceClick} />
      </div>
    </div>
  );
};

export default Dashboard;

