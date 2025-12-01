def skill_gap_analysis(student_skills, internship_skills):
    student_set = set([s.strip().lower() for s in student_skills.split(',') if s.strip()])
    internship_set = set([s.strip().lower() for s in internship_skills.split(',') if s.strip()])
    gap = internship_set - student_set
    return list(gap)
