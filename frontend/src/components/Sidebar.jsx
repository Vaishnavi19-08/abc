import React from 'react';

const Sidebar = ({ chats, onSelectChat, onNewChat, onLogout, onAdmin }) => {
  return (
    <div className="w-64 bg-white shadow-lg border-r border-gray-200 flex flex-col">
      {/* Header */}
      <div className="p-4 border-b">
        <h1 className="text-2xl font-bold text-blue-600">💬 ChatBot</h1>
        <p className="text-xs text-gray-500 mt-1">24/7 Support</p>
      </div>

      {/* New Chat Button */}
      <div className="p-4">
        <button
          onClick={onNewChat}
          className="w-full py-2 px-4 bg-blue-600 text-white rounded-lg hover:bg-blue-700 font-medium"
        >
          + New Chat
        </button>
      </div>

      {/* Chats List */}
      <div className="flex-1 overflow-y-auto p-2">
        <div className="text-xs font-semibold text-gray-600 px-3 py-2">Recent Chats</div>
        {chats.map((chat) => (
          <button
            key={chat.id}
            onClick={() => onSelectChat(chat.id)}
            className="w-full text-left p-3 rounded-lg hover:bg-gray-100 text-sm mb-1"
          >
            <p className="font-medium text-gray-900 truncate">{chat.title}</p>
            <p className="text-xs text-gray-500 truncate">{chat.preview}</p>
          </button>
        ))}
      </div>

      {/* Footer */}
      <div className="border-t p-3 space-y-2">
        <button
          onClick={onAdmin}
          className="w-full text-left px-3 py-2 text-sm text-gray-700 hover:bg-gray-100 rounded-lg"
        >
          ⚙️ Admin Panel
        </button>
        <button
          onClick={onLogout}
          className="w-full text-left px-3 py-2 text-sm text-red-600 hover:bg-red-50 rounded-lg"
        >
          🚪 Logout
        </button>
      </div>
    </div>
  );
};

export default Sidebar;
