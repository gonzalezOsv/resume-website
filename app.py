from flask import Flask, render_template, send_file
import os

app = Flask(__name__)

# Resume data - extracted from actual resume
resume_data = {
    'name': 'Osvaldo Gonzalez',
    'title': 'Software Engineer',
    'email': 'gonzalezrosvaldo@gmail.com',
    'phone': '+1 (779) 875-4656',
    'location': 'Romeoville, IL',
    'linkedin': 'https://linkedin.com/in/osvgonzalez/',
    'github': 'https://github.com/osvgonzalez',
    'website': 'https://osvgonzalez.dev',
    
    'summary': 'Results-driven Software Engineer with 5+ years of experience in database development, business intelligence solutions, and full-stack development. Proven expertise in SQL programming, CI/CD pipeline management, and cross-functional collaboration. Experienced in developing custom reporting solutions and data visualization systems for enterprise clients.',
    
    'experience': [
        {
            'title': 'Staff Engineer (R&D)',
            'company': 'Community Brands',
            'location': 'Westmont, IL',
            'period': '07/2021 – 12/2024',
            'achievements': [
                'Architected and deployed scalable cloud-native systems using AWS, Python, and modern infrastructure patterns, serving enterprise clients with high-availability requirements',
                'Implemented comprehensive CI/CD pipelines using CircleCI and infrastructure-as-code principles, enabling automated testing, deployment, and monitoring across multiple environments',
                'Built customer-centric features using Python, Java, and React, collaborating with product management, QA, and DevOps teams to deliver end-to-end solutions from requirements to production',
                'Designed and implemented RESTful APIs enabling seamless cross-platform data integration, including user authentication, data synchronization, and third-party service integration (Twilio, Apple Pay, Google Pay)',
                'Led 24-hour development cycle with distributed team across time zones to deliver two-factor authentication system, demonstrating ability to navigate ambiguity and deliver under pressure',
                'Managed database migrations to MariaDB and optimized system performance through efficient data modeling and query optimization'
            ]
        },
        {
            'title': 'Full Stack Engineer (DevOps)',
            'company': 'Community Brands',
            'location': 'Westmont, IL',
            'period': '10/2019 – 07/2021',
            'achievements': [
                'Collaborated with cross-functional teams using Agile/Scrum methodologies to deliver product updates and bug fixes using Java, JavaScript, SQL, and modern frameworks',
                'Built custom APIs and SSO solutions enabling seamless data sharing across multiple platforms, translating business requirements into scalable technical solutions',
                'Created optimized SQL queries and data visualization dashboards, improving system performance and user experience',
                'Resolved critical vulnerabilities (XSS, injection attacks) identified through automated security scanning (BlackDuck), ensuring robust, production-ready code'
            ]
        },
        {
            'title': 'Junior Engineer',
            'company': 'Real Business Solutions',
            'location': 'Orland Park, IL',
            'period': '08/2017 – 09/2019',
            'achievements': [
                'Developed custom automation tools in C# and Python for W-2 and 1099 processing, reducing manual errors',
                'Built and maintained C# applications for payroll software serving small businesses',
                'Implemented data validation and business logic in .NET applications',
                'Worked with SQL databases to optimize queries and ensure data integrity'
            ]
        },
        {
            'title': 'Software Engineering Intern',
            'company': 'Webfoot Technologies',
            'location': 'Lemont, IL',
            'period': '05/2015 – 08/2016',
            'achievements': [
                'Collaborated with game developers using custom C and C++ libraries for Nintendo game development'
            ]
        }
    ],
    
    'education': [
        {
            'degree': 'Bachelor of Science in Computer Science',
            'school': 'Lewis University',
            'location': 'Romeoville, IL',
            'period': '08/2012 – 12/2016',
            'gpa': 'Not specified',
            'achievements': [
                'Focused on software engineering and computer science fundamentals',
                'Gained hands-on experience through internships and projects'
            ]
        }
    ],
    
    'skills': {
        'programming': ['Python', 'C#', 'Java', 'JavaScript', 'C++', 'SQL', 'HTML/CSS'],
        'cloud_devops': ['AWS', 'CI/CD pipelines (CircleCI)', 'Git', 'Docker', 'SSH', 'Automated testing', 'Agile/Scrum'],
        'frameworks_tools': ['React', 'Flask', 'jQuery', 'Bootstrap', 'TailwindCSS', 'RESTful APIs', 'Postman'],
        'development_practices': ['Unit/integration testing', 'Code reviews', 'Selenium', 'Version control (Git, BitBucket)'],
        'security_monitoring': ['BlackDuck', 'Vulnerability scanning', 'Auth0', 'Secure coding practices', 'Logging/instrumentation'],
        'databases': ['SQL', 'MySQL', 'MariaDB', 'Query optimization'],
        'collaboration': ['Jira', 'Agile methodologies', 'Cross-functional team coordination']
    },
    
    'projects': [
        {
            'name': 'AI-Powered Fitness Web Application',
            'description': 'Built full-stack web app using Python/Flask backend and React frontend with intelligent workout recommendations. Implemented algorithm-driven insights analyzing user workout patterns to provide personalized exercise suggestions based on goals and training history.',
            'technologies': ['Python', 'Flask', 'React', 'Docker', 'MySQL/MariaDB', 'TailwindCSS'],
            'github': 'https://github.com/osvgonzalez',
            'demo': 'Available upon request'
        },
        {
            'name': 'Unity Mobile Game',
            'description': 'Developed 2D endless runner game in C# using Unity engine, deployed to Google Play Store. Optimized performance for multiple device configurations and low-end hardware.',
            'technologies': ['C#', 'Unity', 'Google Play Store', 'Performance optimization'],
            'github': 'https://github.com/osvgonzalez',
            'demo': 'Available on Google Play Store'
        }
    ],
    
    'certifications': [
        'AWS Cloud Computing experience',
        'CI/CD Pipeline Management',
        'Agile/Scrum methodologies',
        'Security vulnerability assessment (BlackDuck)',
        'Database optimization and migration'
    ]
}

@app.route('/')
def index():
    return render_template('index.html', data=resume_data)

@app.route('/download-resume')
def download_resume():
    return send_file('static/resume/resume.pdf', as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True, port=5050)
