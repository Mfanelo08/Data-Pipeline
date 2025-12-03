import React from 'react';
import { format } from 'date-fns';
import JsonView from './JsonView';
import './EventTable.css';

interface EventTableProps {
  events: Array<{
    id: string;
    device: string;
    seq_number: number;
    time_utc: string;
    event_type?: string;
    [key: string]: any;
  }>;
  onDeviceClick?: (deviceId: string) => void;
}

const EventTable: React.FC<EventTableProps> = ({ events, onDeviceClick }) => {
  if (events.length === 0) {
    return <div className="no-events">No events found</div>;
  }

  return (
    <div className="table-container">
      <table className="event-table">
        <thead>
          <tr>
            <th>Time</th>
            <th>Device</th>
            <th>Seq #</th>
            <th>Type</th>
            <th>Data</th>
            <th>Decoded Fields</th>
          </tr>
        </thead>
        <tbody>
          {events.map((event) => (
            <tr key={event.id}>
              <td>{format(new Date(event.time_utc), 'MM/dd/yyyy HH:mm:ss')}</td>
              <td>
                {onDeviceClick ? (
                  <button
                    className="btn-link"
                    onClick={() => onDeviceClick(event.device)}
                  >
                    {event.device}
                  </button>
                ) : (
                  event.device
                )}
              </td>
              <td>{event.seq_number}</td>
              <td>
                <span className={`event-type event-type-${event.event_type || 'unknown'}`}>
                  {event.event_type || 'unknown'}
                </span>
              </td>
              <td>
                {event.raw_data_hex && (
                  <code className="hex-data">{event.raw_data_hex}</code>
                )}
                {event.battery_v !== undefined && (
                  <div>Battery: {event.battery_v}V</div>
                )}
                {event.temperature !== undefined && (
                  <div>Temp: {event.temperature}°C</div>
                )}
                {event.lqi && <div>LQI: {event.lqi}</div>}
              </td>
              <td>
                {event.decoded_json && Object.keys(event.decoded_json).length > 0 && (
                  <JsonView data={event.decoded_json} />
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default EventTable;

