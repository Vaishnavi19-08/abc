import { useState, useCallback } from 'react';

export const useChat = () => {
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const addMessage = useCallback((message, type = 'user') => {
    setMessages((prev) => [...prev, { id: Date.now(), text: message, type, timestamp: new Date() }]);
  }, []);

  const clearMessages = useCallback(() => {
    setMessages([]);
  }, []);

  const setIsLoadingState = useCallback((loading) => {
    setIsLoading(loading);
  }, []);

  const setErrorMessage = useCallback((err) => {
    setError(err);
  }, []);

  return {
    messages,
    isLoading,
    error,
    addMessage,
    clearMessages,
    setIsLoadingState,
    setErrorMessage,
  };
};
