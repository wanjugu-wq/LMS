import api from './api';

export const chatService = {
  getMessages: (conversationId) => api.get(`/messages/${conversationId}`),
  sendMessage: (messageData) => api.post('/messages', messageData),
  getConversations: () => api.get('/conversations'),
};
