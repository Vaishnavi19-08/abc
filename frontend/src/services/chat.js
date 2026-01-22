/**
 * Chat Service - Business logic for chat operations
 */

export const chatService = {
  /**
   * Format timestamp for display
   */
  formatTime: (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  },

  /**
   * Format date for display
   */
  formatDate: (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleDateString();
  },

  /**
   * Check if response requires escalation
   */
  shouldEscalate: (confidence) => {
    return confidence < 0.5;
  },

  /**
   * Get intent label for display
   */
  getIntentLabel: (intent) => {
    const labels = {
      greeting: '👋 Greeting',
      order_status: '📦 Order Status',
      complaint: '⚠️ Complaint',
      refund_return: '🔄 Return/Refund',
      faq: '❓ FAQ',
      billing: '💳 Billing',
      technical_support: '🔧 Technical',
      general_inquiry: '❓ General',
      goodbye: '👋 Goodbye'
    };
    return labels[intent] || intent;
  },

  /**
   * Build context for multi-turn conversations
   */
  buildContext: (messages) => {
    const recentMessages = messages.slice(-5);
    return recentMessages.map(m => `${m.type}: ${m.text}`).join('\n');
  },

  /**
   * Parse bot response for special actions
   */
  parseResponse: (response) => {
    const actions = {
      showOrder: response.includes('order'),
      showFAQ: response.includes('FAQ'),
      showTicket: response.includes('ticket'),
      escalate: response.includes('agent')
    };
    return actions;
  },
};

export default chatService;
