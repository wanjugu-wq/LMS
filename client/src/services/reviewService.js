import api from './api';

export const reviewService = {
  getReviews: (tutorId) => api.get(`/reviews/tutor/${tutorId}`),
  createReview: (reviewData) => api.post('/reviews', reviewData),
  updateReview: (id, reviewData) => api.put(`/reviews/${id}`, reviewData),
  deleteReview: (id) => api.delete(`/reviews/${id}`),
};
