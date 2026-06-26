/**
 * Application constants
 */

export const USER_ROLES = {
  STUDENT: 'student',
  TUTOR: 'tutor',
  ADMIN: 'admin',
};

export const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

export const TOAST_DURATION = 3000;

export const PAGINATION_LIMIT = 10;
