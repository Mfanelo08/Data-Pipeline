import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import api, { Device, TimelineEvent } from '../api/client';
import EventTable from '../components/EventTable';
import TrendChart from '../components/TrendChart';
import { format, subDays } from 'date-fns';

const DeviceDetail: React.FC = () => {
  const { deviceId } = useParams<{ deviceId: string }>();
  const navigate = useNavigate();
  const [device, setDevice] = useState<Device | null>(null);
  const [timeline, setTimeline] = useState<TimelineEvent[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [batteryData, setBatteryData] = useState<any[]>([]);
  const [temperatureData, setTemperatureData] = useState<any[]>([]);

  useEffect(() => {
    if (deviceId) {
      loadDeviceData();
    }
  }, [deviceId]);

  const loadDeviceData = async () => {
    if (!deviceId) return;

    try {
      setLoading(true);
      setError(null);

      // Load device info and timeline
      const [deviceData, timelineData] = await Promise.all([
        api.getDevice(deviceId),
        api.getDeviceTimeline(deviceId, { limit: 100 }),
      ]);

      setDevice(deviceData);
      setTimeline(timelineData.items);

      // Load trend data for battery and temperature
      const fromTime = subDays(new Date(), 7).toISOString();
      const heartbeatEvents = await api.getHeartbeatEvents({
        device: deviceId,
        from: fromTime,
        limit: 200,
      });

      // Prepare battery and temperature trend data
      const battery = heartbeatEvents.items
        .filter((e) => e.battery_v !== undefined && e.battery_v !== null)
        .map((e) => ({
          time: e.time_utc,
          value: e.battery_v,
        }))
        .sort((a, b) => new Date(a.time).getTime() - new Date(b.time).getTime());

      const temperature = heartbeatEvents.items
        .filter((e) => e.temperature !== undefined && e.temperature !== null)
        .map((e) => ({
          time: e.time_utc,
          value: e.temperature,
        }))
        .sort((a, b) => new Date(a.time).getTime() - new Date(b.time).getTime());

      setBatteryData(battery);
      setTemperatureData(temperature);
    } catch (err: any) {
      setError(err.message || 'Failed to load device data');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading device details...</div>;
  }

  if (error) {
    return (
      <div>
        <div className="error">Error: {error}</div>
        <button className="btn btn-primary" onClick={() => navigate('/devices')}>
          Back to Devices
        </button>
      </div>
    );
  }

  if (!device) {
    return (
      <div>
        <div className="error">Device not found</div>
        <button className="btn btn-primary" onClick={() => navigate('/devices')}>
          Back to Devices
        </button>
      </div>
    );
  }

  const totalEvents =
    device.event_counts.advanced + device.event_counts.heartbeat + device.event_counts.uj;

  return (
    <div>
      <div className="page-header">
        <button className="btn btn-primary" onClick={() => navigate('/devices')}>
          ← Back to Devices
        </button>
        <h1>Device: {device.device}</h1>
        <p>
          First seen: {format(new Date(device.first_seen), 'MM/dd/yyyy HH:mm:ss')} | Last seen:{' '}
          {format(new Date(device.last_seen), 'MM/dd/yyyy HH:mm:ss')}
        </p>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Events</h3>
          <div className="value">{totalEvents}</div>
        </div>
        <div className="stat-card">
          <h3>Advanced Events</h3>
          <div className="value">{device.event_counts.advanced}</div>
        </div>
        <div className="stat-card">
          <h3>Heartbeat Events</h3>
          <div className="value">{device.event_counts.heartbeat}</div>
        </div>
        <div className="stat-card">
          <h3>UJ Health Events</h3>
          <div className="value">{device.event_counts.uj}</div>
        </div>
      </div>

      {batteryData.length > 0 && (
        <TrendChart
          data={batteryData}
          title="Battery Voltage Trend (Last 7 Days)"
          dataKey="value"
          color="#27ae60"
        />
      )}

      {temperatureData.length > 0 && (
        <TrendChart
          data={temperatureData}
          title="Temperature Trend (Last 7 Days)"
          dataKey="value"
          color="#e74c3c"
        />
      )}

      <div className="card">
        <h2>Device Timeline</h2>
        <EventTable
          events={timeline.map((e) => ({
            ...e,
            decoded_json: e.data,
            event_type: e.event_type,
          }))}
        />
      </div>
    </div>
  );
};

export default DeviceDetail;

