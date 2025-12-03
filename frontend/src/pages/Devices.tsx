import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api, { Device } from '../api/client';
import { format } from 'date-fns';

const Devices: React.FC = () => {
  const navigate = useNavigate();
  const [devices, setDevices] = useState<Device[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadDevices();
  }, []);

  const loadDevices = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await api.getDevices();
      setDevices(data);
    } catch (err: any) {
      setError(err.message || 'Failed to load devices');
    } finally {
      setLoading(false);
    }
  };

  const handleDeviceClick = (deviceId: string) => {
    navigate(`/devices/${deviceId}`);
  };

  if (loading) {
    return <div className="loading">Loading devices...</div>;
  }

  if (error) {
    return <div className="error">Error: {error}</div>;
  }

  return (
    <div>
      <div className="page-header">
        <h1>Devices</h1>
        <p>All registered Sigfox repeater devices</p>
      </div>

      <div className="card">
        <h2>Device List</h2>
        {devices.length === 0 ? (
          <div className="no-events">No devices found</div>
        ) : (
          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>Device ID</th>
                  <th>First Seen</th>
                  <th>Last Seen</th>
                  <th>Advanced Events</th>
                  <th>Heartbeat Events</th>
                  <th>UJ Events</th>
                  <th>Total Events</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {devices.map((device) => {
                  const total =
                    device.event_counts.advanced +
                    device.event_counts.heartbeat +
                    device.event_counts.uj;
                  return (
                    <tr key={device.device}>
                      <td>
                        <button
                          className="btn-link"
                          onClick={() => handleDeviceClick(device.device)}
                        >
                          {device.device}
                        </button>
                      </td>
                      <td>{format(new Date(device.first_seen), 'MM/dd/yyyy HH:mm:ss')}</td>
                      <td>{format(new Date(device.last_seen), 'MM/dd/yyyy HH:mm:ss')}</td>
                      <td>{device.event_counts.advanced}</td>
                      <td>{device.event_counts.heartbeat}</td>
                      <td>{device.event_counts.uj}</td>
                      <td>
                        <strong>{total}</strong>
                      </td>
                      <td>
                        <button
                          className="btn btn-primary"
                          onClick={() => handleDeviceClick(device.device)}
                        >
                          View Details
                        </button>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};

export default Devices;

