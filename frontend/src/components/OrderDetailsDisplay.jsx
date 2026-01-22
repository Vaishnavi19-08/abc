import React from 'react';
import { FiX } from 'react-icons/fi';

const OrderDetailsDisplay = ({ order, onClear }) => {
  if (!order) return null;

  const getStatusBadgeColor = (status) => {
    switch (status) {
      case 'Delivered':
        return 'bg-green-100 text-green-800';
      case 'Shipped':
        return 'bg-blue-100 text-blue-800';
      case 'Returned':
        return 'bg-orange-100 text-orange-800';
      case 'Cancelled':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'Delivered':
        return '✅';
      case 'Shipped':
        return '📦';
      case 'Returned':
        return '↩️';
      case 'Cancelled':
        return '❌';
      default:
        return '❓';
    }
  };

  return (
    <div className="bg-gradient-to-r from-blue-50 to-indigo-50 p-4 rounded-lg border border-blue-200 mb-4">
      <div className="flex justify-between items-start mb-3">
        <h3 className="font-semibold text-gray-700 text-sm">📋 Selected Order Details</h3>
        <button
          onClick={onClear}
          className="text-gray-400 hover:text-gray-600 transition-colors"
          title="Clear selection"
        >
          <FiX size={18} />
        </button>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-3 text-sm">
        {/* Order ID */}
        <div className="bg-white p-2 rounded border border-gray-200">
          <p className="text-xs text-gray-600 font-semibold">Order ID</p>
          <p className="text-sm font-medium text-gray-900 mt-1">{order.orderId}</p>
        </div>

        {/* Product */}
        <div className="bg-white p-2 rounded border border-gray-200 md:col-span-2">
          <p className="text-xs text-gray-600 font-semibold">Product</p>
          <p className="text-sm font-medium text-gray-900 mt-1 truncate" title={order.productName}>
            {order.productName}
          </p>
        </div>

        {/* Status */}
        <div className="bg-white p-2 rounded border border-gray-200">
          <p className="text-xs text-gray-600 font-semibold">Status</p>
          <div className="mt-1">
            <span className={`inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs font-semibold ${getStatusBadgeColor(order.status)}`}>
              {getStatusIcon(order.status)} {order.status}
            </span>
          </div>
        </div>

        {/* Delivery Date */}
        <div className="bg-white p-2 rounded border border-gray-200">
          <p className="text-xs text-gray-600 font-semibold">Delivery Date</p>
          <p className="text-sm font-medium text-gray-900 mt-1">{order.deliveryDate}</p>
        </div>

        {/* Payment Method */}
        <div className="bg-white p-2 rounded border border-gray-200">
          <p className="text-xs text-gray-600 font-semibold">Payment</p>
          <p className="text-sm font-medium text-gray-900 mt-1">{order.paymentMethod}</p>
        </div>

        {/* Return Eligibility */}
        <div className="bg-white p-2 rounded border border-gray-200">
          <p className="text-xs text-gray-600 font-semibold">Returnable</p>
          <p className="text-sm font-medium text-gray-900 mt-1">
            {order.returnEligible ? '✅ Yes' : '❌ No'}
          </p>
        </div>
      </div>

      <div className="mt-3 p-2 bg-blue-100 rounded border border-blue-200 text-xs text-blue-800">
        💡 <strong>Tip:</strong> Ask any questions about this order using the query options or type your question below.
      </div>
    </div>
  );
};

export default OrderDetailsDisplay;
