-- Create database schema for Sigfox Repeater Data Pipeline

-- Table: sf_repeater_events_advanced
CREATE TABLE IF NOT EXISTS sf_repeater_events_advanced (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    device TEXT NOT NULL,
    seq_number INTEGER NOT NULL,
    time_unix BIGINT NOT NULL,
    time_utc TIMESTAMPTZ NOT NULL,
    lqi TEXT,
    raw_data_hex TEXT,
    decoded_json JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Table: sf_repeater_events_heartbeat
CREATE TABLE IF NOT EXISTS sf_repeater_events_heartbeat (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    device TEXT NOT NULL,
    seq_number INTEGER NOT NULL,
    time_unix BIGINT NOT NULL,
    time_utc TIMESTAMPTZ NOT NULL,
    battery_v NUMERIC,
    temperature NUMERIC,
    decoded_json JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Table: sf_repeater_events_health_monitor
CREATE TABLE IF NOT EXISTS sf_repeater_events_health_monitor (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    device TEXT NOT NULL,
    seq_number INTEGER NOT NULL,
    time_unix BIGINT NOT NULL,
    time_utc TIMESTAMPTZ NOT NULL,
    raw_data_hex TEXT,
    decoded_json JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Table: devices
CREATE TABLE IF NOT EXISTS devices (
    device TEXT PRIMARY KEY,
    first_seen TIMESTAMPTZ NOT NULL,
    last_seen TIMESTAMPTZ NOT NULL,
    event_counts JSONB DEFAULT '{"advanced": 0, "heartbeat": 0, "uj": 0}'::jsonb,
    metadata JSONB DEFAULT '{}'::jsonb
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_advanced_device ON sf_repeater_events_advanced(device);
CREATE INDEX IF NOT EXISTS idx_advanced_time ON sf_repeater_events_advanced(time_utc);
CREATE INDEX IF NOT EXISTS idx_advanced_seq ON sf_repeater_events_advanced(device, seq_number);

CREATE INDEX IF NOT EXISTS idx_heartbeat_device ON sf_repeater_events_heartbeat(device);
CREATE INDEX IF NOT EXISTS idx_heartbeat_time ON sf_repeater_events_heartbeat(time_utc);
CREATE INDEX IF NOT EXISTS idx_heartbeat_seq ON sf_repeater_events_heartbeat(device, seq_number);

CREATE INDEX IF NOT EXISTS idx_health_device ON sf_repeater_events_health_monitor(device);
CREATE INDEX IF NOT EXISTS idx_health_time ON sf_repeater_events_health_monitor(time_utc);
CREATE INDEX IF NOT EXISTS idx_health_seq ON sf_repeater_events_health_monitor(device, seq_number);

-- Create GIN indexes for JSONB fields to enable efficient queries
CREATE INDEX IF NOT EXISTS idx_advanced_decoded ON sf_repeater_events_advanced USING GIN (decoded_json);
CREATE INDEX IF NOT EXISTS idx_heartbeat_decoded ON sf_repeater_events_heartbeat USING GIN (decoded_json);
CREATE INDEX IF NOT EXISTS idx_health_decoded ON sf_repeater_events_health_monitor USING GIN (decoded_json);

-- Function to upsert device information
CREATE OR REPLACE FUNCTION upsert_device(
    p_device TEXT,
    p_event_type TEXT,
    p_time_utc TIMESTAMPTZ
) RETURNS VOID AS $$
BEGIN
    INSERT INTO devices (device, first_seen, last_seen, event_counts)
    VALUES (
        p_device,
        p_time_utc,
        p_time_utc,
        jsonb_build_object(
            'advanced', CASE WHEN p_event_type = 'advanced' THEN 1 ELSE 0 END,
            'heartbeat', CASE WHEN p_event_type = 'heartbeat' THEN 1 ELSE 0 END,
            'uj', CASE WHEN p_event_type = 'uj' THEN 1 ELSE 0 END
        )
    )
    ON CONFLICT (device) DO UPDATE
    SET
        last_seen = GREATEST(devices.last_seen, p_time_utc),
        event_counts = jsonb_set(
            jsonb_set(
                jsonb_set(
                    devices.event_counts,
                    '{advanced}',
                    to_jsonb((devices.event_counts->>'advanced')::int + CASE WHEN p_event_type = 'advanced' THEN 1 ELSE 0 END)
                ),
                '{heartbeat}',
                to_jsonb((devices.event_counts->>'heartbeat')::int + CASE WHEN p_event_type = 'heartbeat' THEN 1 ELSE 0 END)
            ),
            '{uj}',
            to_jsonb((devices.event_counts->>'uj')::int + CASE WHEN p_event_type = 'uj' THEN 1 ELSE 0 END)
        );
END;
$$ LANGUAGE plpgsql;

