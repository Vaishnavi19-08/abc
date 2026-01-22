import React from 'react';
import { FiChevronDown } from 'react-icons/fi';

const QueryKeyPoints = ({ onSelectQuery, isLoading }) => {
  const [isOpen, setIsOpen] = React.useState(false);

  const keyPoints = [
    { id: 1, label: '📦 Track Order', query: 'I would like to track my order' },
    { id: 2, label: '↩️ Return Item', query: 'I want to return an item' },
    { id: 3, label: '💳 Billing Issue', query: 'I have a billing question' },
    { id: 4, label: '🚚 Shipping Info', query: 'Can you help with shipping?' },
    { id: 5, label: '❓ Product Info', query: 'Tell me about your products' },
    { id: 6, label: '💰 Refund Status', query: 'Where is my refund?' },
    { id: 7, label: '🔐 Account Help', query: 'I need help with my account' },
    { id: 8, label: '❌ Cancel Order', query: 'I want to cancel my order' },
  ];

  const handleSelectQuery = (query) => {
    onSelectQuery(query);
    setIsOpen(false);
  };

  return (
    <div className="bg-white shadow-md p-4 border-b">
      <div className="flex items-center justify-between mb-3">
        <label className="text-sm font-semibold text-gray-700">Quick Query Options:</label>
        <button
          onClick={() => setIsOpen(!isOpen)}
          disabled={isLoading}
          className="flex items-center gap-1 px-3 py-1 text-sm bg-blue-50 text-blue-600 hover:bg-blue-100 rounded-lg disabled:opacity-50 transition-colors"
        >
          {isOpen ? 'Hide' : 'Show'} Options
          <FiChevronDown className={`transition-transform ${isOpen ? 'rotate-180' : ''}`} />
        </button>
      </div>

      {isOpen && (
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-2">
          {keyPoints.map((point) => (
            <button
              key={point.id}
              onClick={() => handleSelectQuery(point.query)}
              disabled={isLoading}
              className="p-3 text-left text-sm font-medium bg-gradient-to-br from-blue-50 to-indigo-50 text-gray-700 hover:from-blue-100 hover:to-indigo-100 border border-blue-200 rounded-lg transition-all duration-200 hover:shadow-md disabled:opacity-50 hover:scale-105 transform"
              title={point.query}
            >
              {point.label}
            </button>
          ))}
        </div>
      )}
    </div>
  );
};

export default QueryKeyPoints;
