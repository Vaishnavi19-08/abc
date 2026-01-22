import React from 'react';

const TypingIndicator = () => {
  return (
    <div className="flex gap-1">
      <div className="w-2 h-2 bg-gray-500 rounded-full typing-dot"></div>
      <div className="w-2 h-2 bg-gray-500 rounded-full typing-dot"></div>
      <div className="w-2 h-2 bg-gray-500 rounded-full typing-dot"></div>
    </div>
  );
};

export default TypingIndicator;
