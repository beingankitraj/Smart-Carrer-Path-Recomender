from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
import numpy as np
from typing import List
from models import StudentProfile, CareerPath, Course, RecommendationResponse
from database import CAREERS_DB, COURSES_DB

class RecommenderEngine:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self._prepare_career_vectors()

    def _prepare_career_vectors(self):
        # Create a text representation for each career
        self.career_texts = []
        for career in CAREERS_DB:
            text = f"{career.title} {career.description} {' '.join(career.required_skills)}"
            self.career_texts.append(text)
        
        # Fit the vectorizer on career texts
        self.career_vectors = self.vectorizer.fit_transform(self.career_texts)

    def recommend(self, profile: StudentProfile) -> RecommendationResponse:
        # Create a text representation for the student
        student_text = f"{' '.join(profile.skills)} {' '.join(profile.interests)}"
        
        # Transform student text to vector
        student_vector = self.vectorizer.transform([student_text])
        
        # Calculate cosine similarity
        similarities = cosine_similarity(student_vector, self.career_vectors).flatten()
        
        # Get top 3 matches
        top_indices = similarities.argsort()[-3:][::-1]
        
        recommended_careers = []
        all_skill_gaps = set()
        
        for idx in top_indices:
            career = CAREERS_DB[idx]
            recommended_careers.append(career)
            
            # Identify skill gaps
            career_skills = set(s.lower() for s in career.required_skills)
            student_skills = set(s.lower() for s in profile.skills)
            gaps = career_skills - student_skills
            all_skill_gaps.update(gaps)

        # Recommend courses based on skill gaps
        recommended_courses = []
        for course in COURSES_DB:
            course_skills = set(s.lower() for s in course.skills_covered)
            if not course_skills.isdisjoint(all_skill_gaps):
                recommended_courses.append(course)
        
        # Deduplicate and limit courses
        recommended_courses = recommended_courses[:5]

        return RecommendationResponse(
            student_name=profile.name,
            recommended_careers=recommended_careers,
            skill_gaps=list(all_skill_gaps),
            recommended_courses=recommended_courses
        )

# Singleton instance
engine = RecommenderEngine()

def get_recommendations(profile: StudentProfile) -> RecommendationResponse:
    return engine.recommend(profile)
