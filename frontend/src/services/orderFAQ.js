// FAQ templates and matching logic for order queries
const OrderFAQTemplates = {
  whereIsOrder: {
    keywords: ['where', 'order', 'location', 'tracking', 'status'],
    answer: (order) => {
      if (order.status === 'Delivered') {
        return `Your order for "${order.productName}" was ${order.status.toLowerCase()} successfully on ${order.deliveryDate}. You should have received it already.`;
      } else if (order.status === 'Shipped') {
        return `Your order for "${order.productName}" is ${order.status.toLowerCase()} and on its way to you. Expected delivery by ${order.deliveryDate}.`;
      } else if (order.status === 'Returned') {
        return `Your order for "${order.productName}" has been returned. We've processed the return and initiated your refund.`;
      } else if (order.status === 'Cancelled') {
        return `Your order for "${order.productName}" has been cancelled. If you have any questions, please contact our support team.`;
      }
      return `Your order for "${order.productName}" status is: ${order.status}`;
    }
  },

  deliveryDate: {
    keywords: ['when', 'deliver', 'delivery', 'receive', 'arrive'],
    answer: (order) => {
      if (order.status === 'Delivered') {
        return `Your order for "${order.productName}" was delivered on ${order.deliveryDate}.`;
      }
      return `Your order for "${order.productName}" is expected to be delivered by ${order.deliveryDate}.`;
    }
  },

  returnOrCancel: {
    keywords: ['return', 'cancel', 'refund', 'eligible', 'undo'],
    answer: (order) => {
      const returnEligible = order.returnEligible ? 'Yes, you can return this order' : 'No, this order is not eligible for return';
      return `${returnEligible}. ${order.status === 'Cancelled' ? 'This order is already cancelled.' : 'Your order for "' + order.productName + '" - ' + returnEligible + '.'}`;
    }
  },

  paymentMethod: {
    keywords: ['payment', 'paid', 'method', 'card', 'upi', 'cash'],
    answer: (order) => {
      return `Your order for "${order.productName}" was paid using: ${order.paymentMethod}.`;
    }
  },

  orderDelayed: {
    keywords: ['delay', 'late', 'slow', 'taking', 'long'],
    answer: (order) => {
      if (order.status === 'Delivered') {
        return `Your order for "${order.productName}" was delivered on ${order.deliveryDate}. It has reached you successfully.`;
      }
      return `Your order for "${order.productName}" is on the way. We apologize for any delay. Expected delivery by ${order.deliveryDate}. Contact support if it's significantly delayed.`;
    }
  },

  contactSeller: {
    keywords: ['contact', 'seller', 'support', 'help', 'seller support'],
    answer: (order) => {
      return `For your order "${order.productName}", you can reach our support team via email at support@chatbot.com or call us at 1-800-SUPPORT. Order ID: ${order.orderId}`;
    }
  },

  refund: {
    keywords: ['refund', 'money back', 'returned', 'reimbursement'],
    answer: (order) => {
      if (order.status === 'Returned') {
        return `Your return for "${order.productName}" has been processed. Refund should appear in your ${order.paymentMethod} account within 5-7 business days.`;
      }
      return `To get a refund, your order must be eligible for return. Your order "${order.productName}" can be ${order.returnEligible ? 'returned' : 'not returned'}. Please contact support for assistance.`;
    }
  },

  changeAddress: {
    keywords: ['change', 'address', 'delivery', 'location', 'update'],
    answer: (order) => {
      if (order.status === 'Delivered' || order.status === 'Shipped') {
        return `Unfortunately, your order for "${order.productName}" is already in transit. You cannot change the delivery address now. Please contact our support team to explore options.`;
      }
      return `Your order for "${order.productName}" - delivery address changes can only be made before shipment. Please contact support at support@chatbot.com`;
    }
  },

  gstInvoice: {
    keywords: ['gst', 'invoice', 'tax', 'bill', 'receipt'],
    answer: (order) => {
      return `Your GST invoice for "${order.productName}" (Order ID: ${order.orderId}) will be available in your account or can be requested by contacting support@chatbot.com.`;
    }
  },

  orderDetails: {
    keywords: ['order id', 'details', 'product', 'price', 'quantity'],
    answer: (order) => {
      return `Order Details - ID: ${order.orderId} | Product: ${order.productName} | Status: ${order.status} | Delivery: ${order.deliveryDate} | Payment: ${order.paymentMethod}`;
    }
  }
};

// Function to find matching FAQ based on user query
export const findMatchingFAQ = (userQuery, order) => {
  if (!order || !order.orderId) {
    return null;
  }

  const queryLower = userQuery.toLowerCase();
  
  for (const [faqKey, faqData] of Object.entries(OrderFAQTemplates)) {
    const keywords = faqData.keywords;
    const hasMatch = keywords.some(keyword => queryLower.includes(keyword));
    
    if (hasMatch) {
      return faqData.answer(order);
    }
  }

  return null;
};

// Function to generate a default response if no FAQ matches
export const generateDefaultResponse = (order) => {
  return `I'm here to help with your order "${order.productName}" (ID: ${order.orderId}). Please ask about delivery status, returns, refunds, or any other order-related questions!`;
};

// All FAQ topics for display
export const getFAQTopics = () => {
  return [
    'Where is my order?',
    'When was my order delivered?',
    'Can I return or cancel this order?',
    'What is the payment method used?',
    'Why is my order delayed?',
    'How can I contact the seller?',
    'How do I get a refund?',
    'Can I change my delivery address?',
    'Can I get GST invoice details?'
  ];
};

export default OrderFAQTemplates;
