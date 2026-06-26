import React from 'react';

export default function CourseList({ courses }) {
  return (
    <div className="course-list">
      {courses?.map((course) => (
        <div key={course.id} className="course-item">
          {course.title}
        </div>
      ))}
    </div>
  );
}
