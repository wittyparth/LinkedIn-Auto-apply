'''
Author:     Sai Vignesh Golla
LinkedIn:   https://www.linkedin.com/in/saivigneshgolla/

Copyright (C) 2024 Sai Vignesh Golla

License:    GNU Affero General Public License
            https://www.gnu.org/licenses/agpl-3.0.en.html
            
GitHub:     https://github.com/GodsScion/Auto_job_applier_linkedIn

version:    24.12.29.12.30
'''


###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "all resumes/default/resume.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = "5"          # A number in quotes Eg: "0","1","2","3","4", etc.

# Do you need visa sponsorship now or in future?
require_visa = "No"               # "Yes" or "No"

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = "https://parthasaradhi.vercel.app"                        # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = "https://www.linkedin.com/in/partha-saradhi-munakala/"       # "https://www.linkedin.com/in/example" or "" and so on...

# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Non-citizen seeking work authorization"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 1200000          # 80000, 90000, 100000 or 120000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 800000            # 800000, 900000, 1000000 or 1200000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 30                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Software Engineer @ Pursuit Software | Grinding programming | IIT Dhandbad 25" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
I build software that ships, scales, and solves real problems.

Right now, I’m working across backend engineering, AI systems, and product development — turning ideas into deployed applications with reliable performance, clean architecture, and measurable results.

I’ve built and deployed:

An ML Model Serving Platform (FastAPI, Redis, Docker, PostgreSQL) with sub-50ms inference latency, automated model versioning, async batch processing, rate limiting, and EvidentlyAI drift monitoring.

FitAI — an AI-powered fitness platform (Next.js, Express, MongoDB, Redis, Vertex AI, Gemini) with authentication, RBAC, real-time tracking, 50+ REST endpoints, CI/CD automation, caching layers, and a scalable backend architecture.

Professionally, I’ve engineered API integration systems, designed offline-first data sync, optimized network and database performance, and worked across distributed systems — improving performance, reliability, and usability at scale.

Beyond frameworks and acronyms, I care about:

• Clean system design
• Real-world performance
• Maintainable code and observability
• AI that actually works in production
• Learning fast and improving constantly

Some extra context:

📍 IIT Dhanbad — B.Tech Electrical Engineering
🏗️ Software Engineer at Pursuit Software
⚔️ Competitive Programming — LeetCode peak 1887 (Top ~5%)

If you’re building backend systems, AI-powered products, or infrastructure that needs to be reliable at scale — I’d love to connect, learn from your work, or collaborate on something meaningful.

📩 Open to engineer roles — backend, software, or AI engineering.
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Dear Hiring Manager,

I am excited to apply for the Backend Engineer position at your organization. With hands-on experience designing and deploying high-performance backend systems that serve thousands of users daily, I am confident in my ability to architect scalable solutions that drive business value.

My current role at Pursuit Software has been instrumental in developing my backend engineering expertise. I designed a comprehensive REST API integration layer with robust authentication, error handling, and retry logic that ensures reliable communication between mobile applications and Salesforce backends. I also engineered a database schema managing 10,000+ records with efficient CRUD operations and implemented background job processing for seamless data synchronization.

My portfolio demonstrates a deep commitment to backend excellence. FitAI, my flagship project, features 50+ REST API endpoints that process over 100,000 sessions daily while maintaining sub-100ms response times. I achieved this through strategic MongoDB query optimization with indexing, reducing execution time by 60%. The system incorporates JWT authentication with bcrypt hashing, role-based access control, and Redis session management—securing 50,000+ users with enterprise-grade security practices.

In my ML Model Serving Platform, I reduced prediction latency by 80% through intelligent Redis caching, achieving sub-50ms response times. I built async batch processing endpoints capable of handling 100+ concurrent predictions with proper rate limiting and authentication. The platform supports automated model versioning with zero-downtime rollback capabilities—critical for production ML systems.

My technical stack spans FastAPI, Node.js, Express.js, Django, and GraphQL, complemented by expertise in PostgreSQL, MongoDB, and Redis. I'm proficient in containerization with Docker, cloud services (AWS EC2, S3, Lambda), and implementing CI/CD pipelines that ensure code quality and rapid iteration.

I thrive in environments where performance, scalability, and reliability are paramount. My competitive programming background has honed my ability to design efficient algorithms and optimize system performance—skills I apply daily in architecting backend solutions.

I would be thrilled to bring my backend engineering expertise to your team and contribute to building systems that scale seamlessly and perform flawlessly.
"""
##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all =""" 
Dear Hiring Manager,

I am excited to apply for the Backend Engineer position at your organization. With hands-on experience designing and deploying high-performance backend systems that serve thousands of users daily, I am confident in my ability to architect scalable solutions that drive business value.

My current role at Pursuit Software has been instrumental in developing my backend engineering expertise. I designed a comprehensive REST API integration layer with robust authentication, error handling, and retry logic that ensures reliable communication between mobile applications and Salesforce backends. I also engineered a database schema managing 10,000+ records with efficient CRUD operations and implemented background job processing for seamless data synchronization.

My portfolio demonstrates a deep commitment to backend excellence. FitAI, my flagship project, features 50+ REST API endpoints that process over 100,000 sessions daily while maintaining sub-100ms response times. I achieved this through strategic MongoDB query optimization with indexing, reducing execution time by 60%. The system incorporates JWT authentication with bcrypt hashing, role-based access control, and Redis session management—securing 50,000+ users with enterprise-grade security practices.

In my ML Model Serving Platform, I reduced prediction latency by 80% through intelligent Redis caching, achieving sub-50ms response times. I built async batch processing endpoints capable of handling 100+ concurrent predictions with proper rate limiting and authentication. The platform supports automated model versioning with zero-downtime rollback capabilities—critical for production ML systems.

My technical stack spans FastAPI, Node.js, Express.js, Django, and GraphQL, complemented by expertise in PostgreSQL, MongoDB, and Redis. I'm proficient in containerization with Docker, cloud services (AWS EC2, S3, Lambda), and implementing CI/CD pipelines that ensure code quality and rapid iteration.

I thrive in environments where performance, scalability, and reliability are paramount. My competitive programming background has honed my ability to design efficient algorithms and optimize system performance—skills I apply daily in architecting backend solutions.

I would be thrilled to bring my backend engineering expertise to your team and contribute to building systems that scale seamlessly and perform flawlessly.
"""
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "Pursuit Software" # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "9"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive







############################################################################################################
'''
THANK YOU for using my tool 😊! Wishing you the best in your job hunt 🙌🏻!

Sharing is caring! If you found this tool helpful, please share it with your peers 🥺. Your support keeps this project alive.

Support my work on <PATREON_LINK>. Together, we can help more job seekers.

As an independent developer, I pour my heart and soul into creating tools like this, driven by the genuine desire to make a positive impact.

Your support, whether through donations big or small or simply spreading the word, means the world to me and helps keep this project alive and thriving.

Gratefully yours 🙏🏻,
Sai Vignesh Golla
'''
############################################################################################################