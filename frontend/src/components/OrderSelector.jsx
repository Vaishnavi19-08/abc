import React, { useState } from 'react';
import { FiChevronDown } from 'react-icons/fi';

const OrderSelector = ({ onSelectOrder, selectedOrder }) => {
  const [isOpen, setIsOpen] = useState(false);

  // Sample order data - can be replaced with API call
  const sampleOrders = [
    {
      orderId: 'ORD-001',
      productName: 'VeBNoR Solid Men Polo',
      status: 'Delivered',
      deliveryDate: 'Dec 05, 2025',
      paymentMethod: 'Credit Card',
      returnEligible: true
    },
    {
      orderId: 'ORD-002',
      productName: 'Wireless Bluetooth Headphones',
      status: 'Shipped',
      deliveryDate: 'Jan 25, 2026',
      paymentMethod: 'UPI',
      returnEligible: true
    },
    {
      orderId: 'ORD-003',
      productName: 'USB Type-C Cable 2M',
      status: 'Delivered',
      deliveryDate: 'Jan 15, 2026',
      paymentMethod: 'Debit Card',
      returnEligible: false
    },
    {
      orderId: 'ORD-004',
      productName: 'Laptop Stand Aluminum',
      status: 'Cancelled',
      deliveryDate: 'N/A',
      paymentMethod: 'Google Pay',
      returnEligible: false
    },
    {
      orderId: 'ORD-005',
      productName: 'Mobile Phone Case',
      status: 'Returned',
      deliveryDate: 'Jan 10, 2026',
      paymentMethod: 'Credit Card',
      returnEligible: false
    }
  ];

  const getStatusColor = (status) => {
    switch (status) {
      case 'Delivered':
        return 'bg-green-50 border-green-200 text-green-700';
      case 'Shipped':
        return 'bg-blue-50 border-blue-200 text-blue-700';
      case 'Returned':
        return 'bg-orange-50 border-orange-200 text-orange-700';
      case 'Cancelled':
        return 'bg-red-50 border-red-200 text-red-700';
      default:
        return 'bg-gray-50 border-gray-200 text-gray-700';
    }
  };

  const handleSelectOrder = (order) => {
    onSelectOrder(order);
    setIsOpen(false);
  };

  return (
    <div className="bg-white shadow-md p-4 border-b">
      <div className="flex items-center justify-between mb-3">
        <label className="text-sm font-semibold text-gray-700">
          📦 Select an Order:
        </label>
        <button
          onClick={() => setIsOpen(!isOpen)}
          className="flex items-center gap-1 px-3 py-1 text-sm bg-blue-50 text-blue-600 hover:bg-blue-100 rounded-lg transition-colors"
        >
          {selectedOrder ? 'Change Order' : 'Choose Order'}
          <FiChevronDown className={`transition-transform ${isOpen ? 'rotate-180' : ''}`} />
        </button>
      </div>

      {selectedOrder && (
        <div className={`mb-3 p-3 rounded-lg border-2 ${getStatusColor(selectedOrder.status)}`}>
          <div className="flex justify-between items-start">
            <div>
              <p className="font-medium text-sm">{selectedOrder.productName}</p>
              <p className="text-xs text-gray-600">ID: {selectedOrder.orderId}</p>
            </div>
            <span className={`px-2 py-1 text-xs font-semibold rounded-full ${getStatusColor(selectedOrder.status)}`}>
              {selectedOrder.status}
            </span>
          </div>
        </div>
      )}

      {isOpen && (
        <div className="space-y-2 bg-gray-50 p-3 rounded-lg max-h-80 overflow-y-auto">
          {sampleOrders.map((order) => (
            <button
              key={order.orderId}
              onClick={() => handleSelectOrder(order)}
              className={`w-full p-3 text-left rounded-lg border-2 transition-all hover:shadow-md ${getStatusColor(order.status)}`}
            >
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <p className="font-medium text-sm">{order.productName}</p>
                  <p className="text-xs text-gray-600 mt-1">
                    Order ID: {order.orderId} | {order.deliveryDate}
                  </p>
                </div>
                <span className="text-xs font-semibold bg-white px-2 py-1 rounded ml-2">
                  {order.status}
                </span>
              </div>
            </button>
          ))}
        </div>
      )}
    </div>
  );
};

export default OrderSelector;
