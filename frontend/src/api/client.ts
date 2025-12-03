import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export interface AdvancedEvent {
  id: string;
  device: string;
  seq_number: number;
  time_unix: number;
  time_utc: string;
  lqi?: string;
  raw_data_hex?: string;
  decoded_json: Record<string, any>;
  created_at: string;
}

export interface HeartbeatEvent {
  id: string;
  device: string;
  seq_number: number;
  time_unix: number;
  time_utc: string;
  battery_v?: number;
  temperature?: number;
  decoded_json: Record<string, any>;
  created_at: string;
}

export interface HealthMonitorEvent {
  id: string;
  device: string;
  seq_number: number;
  time_unix: number;
  time_utc: string;
  raw_data_hex?: string;
  decoded_json: Record<string, any>;
  created_at: string;
}

export interface Device {
  device: string;
  first_seen: string;
  last_seen: string;
  event_counts: {
    advanced: number;
    heartbeat: number;
    uj: number;
  };
  metadata: Record<string, any>;
}

export interface TimelineEvent {
  id: string;
  event_type: 'advanced' | 'heartbeat' | 'uj';
  device: string;
  seq_number: number;
  time_unix: number;
  time_utc: string;
  data: Record<string, any>;
  created_at: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  has_next: boolean;
  has_prev: boolean;
}

export const api = {
  health: async () => {
    const response = await client.get('/api/health');
    return response.data;
  },

  getAdvancedEvents: async (params?: {
    device?: string;
    from?: string;
    to?: string;
    limit?: number;
    page?: number;
    fields?: string[];
  }) => {
    const response = await client.get<PaginatedResponse<AdvancedEvent>>(
      '/api/events/advanced',
      { params }
    );
    return response.data;
  },

  getHeartbeatEvents: async (params?: {
    device?: string;
    from?: string;
    to?: string;
    limit?: number;
    page?: number;
    fields?: string[];
  }) => {
    const response = await client.get<PaginatedResponse<HeartbeatEvent>>(
      '/api/events/heartbeat',
      { params }
    );
    return response.data;
  },

  getHealthMonitorEvents: async (params?: {
    device?: string;
    from?: string;
    to?: string;
    limit?: number;
    page?: number;
    fields?: string[];
  }) => {
    const response = await client.get<PaginatedResponse<HealthMonitorEvent>>(
      '/api/events/health_monitor',
      { params }
    );
    return response.data;
  },

  getDevices: async () => {
    const response = await client.get<Device[]>('/api/devices');
    return response.data;
  },

  getDevice: async (deviceId: string) => {
    const response = await client.get<Device>(`/api/devices/${deviceId}`);
    return response.data;
  },

  getDeviceTimeline: async (
    deviceId: string,
    params?: {
      from?: string;
      to?: string;
      limit?: number;
      page?: number;
    }
  ) => {
    const response = await client.get<PaginatedResponse<TimelineEvent>>(
      `/api/devices/${deviceId}/timeline`,
      { params }
    );
    return response.data;
  },
};

export default api;

