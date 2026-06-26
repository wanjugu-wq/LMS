import React from 'react';

export default function ReviewCard({ review }) {
  return (
    <div className="review-card">
      <p>Rating: {review?.rating}/5</p>
      <p>{review?.comment}</p>
    </div>
  );
}
