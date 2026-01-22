import React from 'react';
import { FiSend, FiPaperclip } from 'react-icons/fi';

const ChatInput = ({ value, onChange, onSend, isLoading, placeholder }) => {
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      onSend();
    }
  };

  return (
    <div className="border-t border-gray-200 bg-white p-4">
      <div className="flex gap-2">
        <button className="text-gray-500 hover:text-gray-700">
          <FiPaperclip size={20} />
        </button>
        <input
          type="text"
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder={placeholder || "Type your message..."}
          disabled={isLoading}
          className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:bg-gray-100"
        />
        <button
          onClick={onSend}
          disabled={isLoading || !value.trim()}
          className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400 flex items-center gap-2"
        >
          <FiSend size={18} />
          Send
        </button>
      </div>
    </div>
  );
};

export default ChatInput;
