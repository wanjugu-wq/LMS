/**
 * General utility functions
 */

export const formatDate = (date) => {
  return new Date(date).toLocaleDateString('en-US');
};

export const truncateText = (text, length = 100) => {
  return text.length > length ? text.substring(0, length) + '...' : text;
};