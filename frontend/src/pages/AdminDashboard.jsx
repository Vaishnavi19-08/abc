import React, { useState, useEffect } from 'react';
import { FiLogOut, FiBarChart2, FiAlertCircle, FiBook, FiTrendingUp } from 'react-icons/fi';
import { useNavigate } from 'react-router-dom';

const AdminDashboard = ({ onLogout }) => {
  const [activeTab, setActiveTab] = useState('analytics');
  const [analytics, setAnalytics] = useState({
    total_users: 1245,
    total_conversations: 5678,
    total_tickets: 234,
    resolved_tickets: 189,
    avg_response_time_seconds: 2.3,
    top_intents: [
      { intent: 'order_status', count: 1200 },
      { intent: 'complaint', count: 450 },
      { intent: 'faq', count: 890 },
    ],
    top_questions: [
      { question: 'How do I track my order?', count: 560 },
      { question: 'What is your return policy?', count: 340 },
    ]
  });
  const navigate = useNavigate();

  const handleLogout = () => {
    onLogout();
    localStorage.removeItem('userId');
    navigate('/login');
  };

  return (
    <div className="min-h-screen bg-gray-100">
      {/* Header */}
      <div className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-900">Admin Dashboard</h1>
          <button
            onClick={handleLogout}
            className="px-4 py-2 text-sm text-red-600 hover:bg-red-50 rounded-lg flex items-center gap-2"
          >
            <FiLogOut /> Logout
          </button>
        </div>
      </div>

      <div className="max-w-7xl mx-auto p-4">
        {/* Tabs */}
        <div className="flex gap-4 mb-6">
          <button
            onClick={() => setActiveTab('analytics')}
            className={`px-4 py-2 rounded-lg font-medium ${
              activeTab === 'analytics'
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 border'
            }`}
          >
            <FiBarChart2 className="inline mr-2" /> Analytics
          </button>
          <button
            onClick={() => setActiveTab('unresolved')}
            className={`px-4 py-2 rounded-lg font-medium ${
              activeTab === 'unresolved'
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 border'
            }`}
          >
            <FiAlertCircle className="inline mr-2" /> Unresolved
          </button>
          <button
            onClick={() => setActiveTab('faqs')}
            className={`px-4 py-2 rounded-lg font-medium ${
              activeTab === 'faqs'
                ? 'bg-blue-600 text-white'
                : 'bg-white text-gray-700 border'
            }`}
          >
            <FiBook className="inline mr-2" /> FAQs
          </button>
        </div>

        {/* Analytics Tab */}
        {activeTab === 'analytics' && (
          <div className="space-y-6">
            {/* Key Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="bg-white p-6 rounded-lg shadow">
                <p className="text-gray-600 text-sm font-medium">Total Users</p>
                <p className="text-3xl font-bold mt-2">{analytics.total_users}</p>
              </div>
              <div className="bg-white p-6 rounded-lg shadow">
                <p className="text-gray-600 text-sm font-medium">Total Conversations</p>
                <p className="text-3xl font-bold mt-2">{analytics.total_conversations}</p>
              </div>
              <div className="bg-white p-6 rounded-lg shadow">
                <p className="text-gray-600 text-sm font-medium">Open Tickets</p>
                <p className="text-3xl font-bold mt-2 text-orange-600">
                  {analytics.total_tickets - analytics.resolved_tickets}
                </p>
              </div>
              <div className="bg-white p-6 rounded-lg shadow">
                <p className="text-gray-600 text-sm font-medium">Resolution Rate</p>
                <p className="text-3xl font-bold mt-2 text-green-600">
                  {((analytics.resolved_tickets / analytics.total_tickets) * 100).toFixed(0)}%
                </p>
              </div>
            </div>

            {/* Top Intents */}
            <div className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
                <FiTrendingUp /> Top User Intents
              </h3>
              <div className="space-y-3">
                {analytics.top_intents.map((item, index) => (
                  <div key={index} className="flex justify-between items-center">
                    <span className="text-gray-700 font-medium">{item.intent}</span>
                    <div className="flex items-center gap-2">
                      <div className="w-32 bg-gray-200 rounded-full h-2">
                        <div
                          className="bg-blue-600 h-2 rounded-full"
                          style={{ width: `${(item.count / analytics.total_conversations) * 100}%` }}
                        ></div>
                      </div>
                      <span className="text-gray-600 text-sm">{item.count}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Top Questions */}
            <div className="bg-white p-6 rounded-lg shadow">
              <h3 className="text-lg font-semibold mb-4">Most Asked Questions</h3>
              <div className="space-y-3">
                {analytics.top_questions.map((item, index) => (
                  <div key={index} className="p-3 bg-gray-50 rounded-lg">
                    <p className="font-medium text-gray-900">{item.question}</p>
                    <p className="text-sm text-gray-600 mt-1">Asked {item.count} times</p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Unresolved Tab */}
        {activeTab === 'unresolved' && (
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold mb-4">Unresolved Queries & Tickets</h3>
            <div className="space-y-2">
              <p className="text-gray-600">Pending tickets that need attention...</p>
              <p className="text-2xl font-bold text-orange-600">
                {analytics.total_tickets - analytics.resolved_tickets} tickets
              </p>
            </div>
          </div>
        )}

        {/* FAQs Tab */}
        {activeTab === 'faqs' && (
          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold mb-4">FAQ Management</h3>
            <p className="text-gray-600 mb-4">Add, edit, or manage FAQs to improve bot responses...</p>
            <button className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
              Add New FAQ
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default AdminDashboard;
