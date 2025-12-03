import React, { useState } from 'react';
import './JsonView.css';

interface JsonViewProps {
  data: Record<string, any>;
  title?: string;
}

const JsonView: React.FC<JsonViewProps> = ({ data, title }) => {
  const [isExpanded, setIsExpanded] = useState(true);

  if (!data || Object.keys(data).length === 0) {
    return null;
  }

  const renderValue = (value: any): React.ReactNode => {
    if (value === null || value === undefined) {
      return <span className="json-null">null</span>;
    }

    if (typeof value === 'boolean') {
      return <span className={`json-boolean ${value ? 'json-true' : 'json-false'}`}>{String(value)}</span>;
    }

    if (typeof value === 'number') {
      return <span className="json-number">{value}</span>;
    }

    if (typeof value === 'string') {
      return <span className="json-string">"{value}"</span>;
    }

    if (Array.isArray(value)) {
      return (
        <div className="json-array">
          <span className="json-bracket">[</span>
          <div className="json-array-items">
            {value.map((item, index) => (
              <div key={index} className="json-array-item">
                {renderValue(item)}
                {index < value.length - 1 && <span className="json-comma">,</span>}
              </div>
            ))}
          </div>
          <span className="json-bracket">]</span>
        </div>
      );
    }

    if (typeof value === 'object') {
      return (
        <div className="json-object">
          <span className="json-brace">{'{'}</span>
          <div className="json-object-items">
            {Object.entries(value).map(([key, val], index, entries) => (
              <div key={key} className="json-object-item">
                <span className="json-key">"{key}"</span>
                <span className="json-colon">:</span>
                {renderValue(val)}
                {index < entries.length - 1 && <span className="json-comma">,</span>}
              </div>
            ))}
          </div>
          <span className="json-brace">{'}'}</span>
        </div>
      );
    }

    return <span>{String(value)}</span>;
  };

  return (
    <div className="json-view">
      {title && (
        <div className="json-view-header" onClick={() => setIsExpanded(!isExpanded)}>
          <h4>{title}</h4>
          <span className="json-toggle">{isExpanded ? '−' : '+'}</span>
        </div>
      )}
      {isExpanded && (
        <div className="json-view-content">
          <div className="json-field-list">
            {Object.entries(data).map(([key, value]) => (
              <div key={key} className="json-field">
                <span className="json-field-name">{key}:</span>
                <span className="json-field-value">{renderValue(value)}</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default JsonView;

