import React, { useState, useEffect } from 'react';
import { FiLogOut, FiSettings, FiDownload } from 'react-icons/fi';
import { useNavigate } from 'react-router-dom';
import QueryKeyPoints from '../components/QueryKeyPoints';
import OrderSelector from '../components/OrderSelector';
import OrderDetailsDisplay from '../components/OrderDetailsDisplay';
import { chatAPI } from '../services/api';

const ChatPage = ({ onLogout }) => {
  const [messages, setMessages] = useState([
    { id: 1, type: 'bot', text: 'Hello! 👋 Welcome to our customer support. How can I assist you today?' }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [userId] = useState(() => {
    const stored = localStorage.getItem('userId');
    return stored ? parseInt(stored, 10) : null;
  });
  const [selectedOrder, setSelectedOrder] = useState(null);
  const navigate = useNavigate();

  // Load chat history when userId is available
  useEffect(() => {
    const loadChatHistory = async () => {
      if (!userId) return; // Don't load if userId is null

      try {
        const response = await chatAPI.getHistory(userId);
        if (response.data && response.data.length > 0) {
          const historyMessages = response.data.map((msg, index) => ({
            id: Date.now() + index,
            type: msg.message ? 'user' : 'bot',
            text: msg.message || msg.response,
            timestamp: msg.timestamp,
          }));
          setMessages(historyMessages);
        }
      } catch (error) {
        console.error('Error loading chat history:', error);
        // Don't show error for history loading
      }
    };

    loadChatHistory();
  }, [userId]);

  const handleSendMessage = async (e) => {
    if (e && e.preventDefault) e.preventDefault();
    if (!inputValue.trim()) return;

    // Check if user is logged in
    if (!userId) {
      const errorMessage = {
        id: Date.now(),
        type: 'bot',
        text: '❌ Please log in to start chatting.',
      };
      setMessages((prev) => [...prev, errorMessage]);
      return;
    }

    // Add user message
    const userMessage = { id: Date.now(), type: 'user', text: inputValue };
    setMessages((prev) => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      console.log('Sending message with userId:', userId);
      // Call backend API with the message
      const response = await chatAPI.sendMessage(userId, inputValue);

      console.log('Response:', response.data);
      const botMessage = {
        id: Date.now() + 1,
        type: 'bot',
        text: response.data.response,
        intent: response.data.intent,
        confidence: response.data.confidence,
      };

      setMessages((prev) => [...prev, botMessage]);
      setIsLoading(false);
    } catch (error) {
      setIsLoading(false);
      console.error('Error sending message:', error);
      console.error('Error response:', error.response?.data);
      console.error('Error status:', error.response?.status);

      // Show error message to user
      const errorMessage = {
        id: Date.now() + 1,
        type: 'bot',
        text: `❌ Error: ${error.response?.data?.detail || 'Something went wrong. Please try again.'}`,
      };
      setMessages((prev) => [...prev, errorMessage]);
    }
  };

  const handleSelectQuery = (query) => {
    setInputValue(query);
  };

  const handleLogout = () => {
    onLogout();
    localStorage.removeItem('userId');
    navigate('/login');
  };

  return (
    <div className="flex h-screen bg-gray-100">
      {/* Sidebar */}
      <div className="w-64 bg-white shadow-lg flex flex-col">
        <div className="p-4 border-b">
          <h1 className="text-2xl font-bold text-blue-600">ChatBot</h1>
        </div>
        
        <div className="flex-1 p-4 overflow-y-auto">
          <h3 className="text-sm font-semibold text-gray-600 mb-3">Recent Chats</h3>
          <div className="space-y-2">
            <div className="p-3 bg-blue-50 rounded-lg cursor-pointer hover:bg-blue-100">
              <p className="text-sm font-medium">Current Chat</p>
              <p className="text-xs text-gray-500">Today</p>
            </div>
          </div>
        </div>

        <div className="p-4 border-t space-y-2">
          <button
            onClick={() => navigate('/admin')}
            className="w-full p-2 text-left text-sm text-gray-700 hover:bg-gray-100 rounded-lg flex items-center"
          >
            <FiSettings className="mr-2" /> Admin Panel
          </button>
          <button
            onClick={handleLogout}
            className="w-full p-2 text-left text-sm text-red-600 hover:bg-red-50 rounded-lg flex items-center"
          >
            <FiLogOut className="mr-2" /> Logout
          </button>
        </div>
      </div>

      {/* Chat Area */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <div className="bg-white shadow-sm p-4 flex justify-between items-center">
          <h2 className="text-lg font-semibold">Customer Support Chat</h2>
          <button className="flex items-center gap-2 px-4 py-2 text-sm border rounded-lg hover:bg-gray-50">
            <FiDownload /> Export
          </button>
        </div>

        {/* Query Key Points */}
        <QueryKeyPoints onSelectQuery={handleSelectQuery} isLoading={isLoading} />

        {/* Order Selector */}
        <OrderSelector onSelectOrder={setSelectedOrder} selectedOrder={selectedOrder} />

        {/* Order Details Display */}
        {selectedOrder && <OrderDetailsDisplay order={selectedOrder} onClear={() => setSelectedOrder(null)} />}

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-6 space-y-4">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                  msg.type === 'user'
                    ? 'bg-blue-600 text-white rounded-br-none'
                    : 'bg-gray-200 text-gray-900 rounded-bl-none'
                }`}
              >
                <p>{msg.text}</p>
                {msg.confidence && (
                  <p className="text-xs mt-1 opacity-70">
                    Confidence: {(msg.confidence * 100).toFixed(0)}%
                  </p>
                )}
              </div>
            </div>
          ))}

          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-gray-200 text-gray-900 px-4 py-2 rounded-lg rounded-bl-none">
                <div className="flex gap-1">
                  <div className="w-2 h-2 bg-gray-500 rounded-full typing-dot"></div>
                  <div className="w-2 h-2 bg-gray-500 rounded-full typing-dot"></div>
                  <div className="w-2 h-2 bg-gray-500 rounded-full typing-dot"></div>
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="bg-white shadow-lg p-4 border-t">
          <form onSubmit={handleSendMessage} className="flex gap-2">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="Type your message..."
              disabled={isLoading}
              className="flex-1 px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:bg-gray-100"
            />
            <button
              type="submit"
              disabled={isLoading || !inputValue.trim()}
              className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400"
            >
              Send
            </button>
          </form>
          <p className="text-xs text-gray-500 mt-2">
            💡 Tip: Ask about orders, returns, billing, or any other support questions!
          </p>
        </div>
      </div>
    </div>
  );
};

export default ChatPage;
