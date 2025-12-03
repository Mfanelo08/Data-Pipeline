import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';
import { format } from 'date-fns';

interface TrendChartProps {
  data: Array<{
    time: string | Date;
    value: number;
    name?: string;
  }>;
  title: string;
  dataKey: string;
  color?: string;
}

const TrendChart: React.FC<TrendChartProps> = ({
  data,
  title,
  dataKey,
  color = '#3498db',
}) => {
  const chartData = data.map((item) => ({
    ...item,
    time: typeof item.time === 'string' ? format(new Date(item.time), 'MM/dd HH:mm') : format(item.time, 'MM/dd HH:mm'),
  }));

  return (
    <div className="chart-container">
      <h3>{title}</h3>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="time" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Line
            type="monotone"
            dataKey={dataKey}
            stroke={color}
            strokeWidth={2}
            dot={{ r: 3 }}
            activeDot={{ r: 5 }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default TrendChart;

