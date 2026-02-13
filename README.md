# Resume_Scorer
Lightweight NLP prototype to score resumes


This project implements a lightweight NLP prototype that:

1. Takes raw resume text as input  
2. Identifies which behavioral traits are most represented  
3. Outputs:
   - A normalized score distribution across four behavioral categories  
   - A rewritten resume summary aligned to the dominant behavioral orientation  
4. Automatically saves the results to `output.txt` after execution  

The system prioritizes interpretability and clarity over complex modeling.


The resume is analyzed across four behavioral orientations commonly observed in technical and leadership roles:

 Category        - Core Orientation 

Builder        System design, architecture, innovation 
Executor       Performance, measurable results, delivery 
Collaborator   Mentorship, teamwork, alignment 
Stabilizer     Reliability, quality, operational robustness 

These categories are not psychological labels, they are behavioral signals inferred from resume language.


Keywords were selected based on commonly observed patterns in engineering, AI/ML, and technical leadership resumes.

The selection process was guided by:

- Common action verbs used in resumes
- Signals of ownership vs execution
- Language associated with measurable impact
- Indicators of collaboration or operational stability
- Real-world phrasing found in technical job descriptions

Each keyword group reflects a distinct behavioral signal.


Builder: These terms indicate:
- System creation from scratch
- Architectural ownership
- Long-term thinking
- Research-to-implementation capability
- Structural problem solving

Executor: These terms indicate:
- Measurable outcomes
- Performance improvements
- Quantified impact
- Delivery to production environments
- Results-oriented execution

Collaborator: These terms signal:
- Leadership and mentorship
- Cross-team influence
- Standardization and alignment
- Process communication
- Supporting collective success

Stabilizer:These terms reflect:
- Operational robustness
- System reliability
- Quality assurance
- Error prevention
- Maintenance mindset


The scoring approach is intentionally simple and transparent:

1. Convert resume text to lowercase.
2. Count occurrences of predefined keywords for each category.
3. Normalize scores by total keyword matches.
4. Identify the dominant behavioral orientation.
5. Generate a summary rewrite aligned with the dominant orientation.
6. Save output to `output.txt`.

This method ensures interpretability and ease of reasoning.
