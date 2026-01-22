/**
 * Storage Service - Manages local and session storage
 */

export const storageService = {
  // Local Storage
  setItem: (key, value) => {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (error) {
      console.error('Storage error:', error);
    }
  },

  getItem: (key) => {
    try {
      const item = localStorage.getItem(key);
      return item ? JSON.parse(item) : null;
    } catch (error) {
      console.error('Storage error:', error);
      return null;
    }
  },

  removeItem: (key) => {
    try {
      localStorage.removeItem(key);
    } catch (error) {
      console.error('Storage error:', error);
    }
  },

  clear: () => {
    try {
      localStorage.clear();
    } catch (error) {
      console.error('Storage error:', error);
    }
  },

  // Specific storage helpers
  saveChat: (userId, messages) => {
    storageService.setItem(`chat_${userId}`, messages);
  },

  getChat: (userId) => {
    return storageService.getItem(`chat_${userId}`) || [];
  },

  saveUserPreferences: (userId, preferences) => {
    storageService.setItem(`prefs_${userId}`, preferences);
  },

  getUserPreferences: (userId) => {
    return storageService.getItem(`prefs_${userId}`) || {};
  },
};

export default storageService;
