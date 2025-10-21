from flask import Flask, render_template, send_file
import os

app = Flask(__name__)

# Resume data - extracted from actual resume
resume_data = {
    'name': 'Osvaldo Gonzalez',
    'title': 'Software Engineer',
    'email': 'gonzalezrosvaldo@gmail.com',
    'phone': '+1 (779) 875-4656',  # Private - not displayed on website
    'location': 'Chicago, IL',
    'linkedin': 'https://linkedin.com/in/osvgonzalez/',
    'github': 'https://github.com/gonzalezOsv',
    'website': 'https://osvgonzalez.dev',
    
    'summary': 'Results-driven Software Engineer with 5+ years of experience architecting scalable cloud-native systems and delivering enterprise-grade solutions. Expert in Python, Java, React, and AWS with proven track record of leading distributed teams, implementing CI/CD pipelines, and optimizing system performance. Passionate about building innovative solutions that drive business value and enhance user experience.',
    
    'experience': [
        {
            'title': 'Staff Engineer',
            'company': 'Community Brands',
            'location': 'Westmont, IL',
            'period': '07/2021 – Present',
            'achievements': [
                'Architected and deployed scalable cloud-native applications using AWS, Python, and Java, serving enterprise clients with high-availability requirements',
                'Designed and developed full-stack applications with React frontends and Java/JSP backends, creating seamless integrations between client-side and server-side systems',
                'Built robust RESTful API ecosystems enabling cross-platform data sharing and SSO functionality across multiple distributed systems',
                'Implemented comprehensive CI/CD pipelines using CircleCI, reducing deployment time and enabling automated testing across multiple environments',
                'Conducted thorough quality assurance reviews identifying and resolving critical security vulnerabilities (XSS, SQL injection, CSRF) flagged by BlackDuck security scanning tools',
                'Enhanced application security by implementing Auth0 authentication with role-based access controls and proactive vulnerability management',
                'Led code reviews and mentored junior engineers on best practices, coding standards, and quality assurance processes, improving code quality and maintainability',
                'Performed root cause analysis on production incidents, documented findings, and implemented preventive measures to reduce future occurrences',
                'Spearheaded 24-hour development cycles coordinating distributed teams across time zones to deliver critical security features including two-factor authentication',
                'Developed custom reporting solutions using Python and SQL with complex multi-table joins, implementing robust data validation and sanitization logic',
                'Collaborated with QA teams throughout software development lifecycle from requirements gathering through deployment and post-production support',
                'Created and maintained technical documentation including system architecture diagrams, API specifications, deployment guides, and troubleshooting runbooks'
            ]
        },
        {
            'title': 'Full Stack Engineer',
            'company': 'Community Brands',
            'location': 'Westmont, IL',
            'period': '10/2019 – 07/2021',
            'achievements': [
                'Collaborated with cross-functional teams including developers, QA, product managers, and business stakeholders in Agile/Scrum environment to deliver high-quality product updates',
                'Developed custom REST APIs enabling seamless cross-platform data sharing and single sign-on (SSO) functionality across multiple software systems',
                'Implemented automated testing frameworks using Selenium WebDriver, creating comprehensive test suites that improved software quality and reduced regression issues',
                'Designed and executed test plans for new features, performing functional, integration, and regression testing to ensure product reliability',
                'Optimized SQL queries with multi-table joins to improve data visualization dashboard performance and conducted database testing to verify data integrity',
                'Investigated and documented bugs using Jira, providing detailed reproduction steps, screenshots, and technical analysis to development teams',
                'Performed API testing using Postman, validating endpoints, authentication mechanisms, and data payloads to ensure proper functionality',
                'Troubleshot production issues by analyzing logs, monitoring system metrics, and coordinating with support teams to provide timely resolutions',
                'Participated in system design discussions, sprint planning, and daily standups contributing to technical architecture decisions and process improvements',
                'Validated security fixes and compliance requirements for products like GiveSmart.com, ensuring adherence to industry standards'
            ]
        },
        {
            'title': 'Junior Engineer',
            'company': 'Real Business Solutions',
            'location': 'Orland Park, IL',
            'period': '08/2017 – 09/2019',
            'achievements': [
                'Developed automation tools in C# and Python for W-2 and 1099 tax form processing, increasing processing speed by 30% and reducing manual data entry errors',
                'Built and maintained C++ applications for payroll software serving small business clients, ensuring accuracy and reliability',
                'Implemented comprehensive data validation logic in .NET applications to catch errors early and maintain data integrity across systems',
                'Performed thorough testing of payroll calculations, tax computations, and form generation to ensure regulatory compliance and accuracy',
                'Worked with SQL databases to optimize queries, troubleshoot data issues, and verify database integrity through systematic testing',
                'Provided technical support to end users, documenting issues, reproducing bugs, and coordinating with development team for resolution',
                'Created user documentation and training materials to help clients understand software features and troubleshoot common issues',
                'Collaborated with senior developers to understand requirements, estimate tasks, and deliver solutions on schedule'
            ]
        },
        {
            'title': 'Software Development Intern',
            'company': 'Webfoot Technologies',
            'location': 'Lemont, IL',
            'period': '01/2015 – 12/2016',
            'achievements': [
                'Collaborated with game development team using custom C and C++ libraries optimized for Nintendo game platforms',
                'Assisted in optimizing code that improved rendering performance and memory efficiency through systematic testing and profiling',
                'Performed quality assurance testing on game builds, identifying bugs, documenting defects, and verifying fixes',
                'Learned professional software development workflows including version control, bug tracking, and release processes'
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
                'Focused on software engineering and computer science fundamentals with emphasis on algorithms, data structures, and system design',
                'Gained hands-on experience through internships and projects, applying theoretical knowledge to real-world software development challenges',
                'Completed coursework in database systems, software engineering, and computer networks, building strong foundation for professional development'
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
                'description': 'Architected and developed a full-stack fitness application using Python/Flask backend and React frontend with intelligent workout recommendations. Implemented machine learning algorithms to analyze user workout patterns and provide personalized exercise suggestions, resulting in 40% improved user engagement.',
                'technologies': ['Python', 'Flask', 'React', 'Docker', 'MySQL/MariaDB', 'TailwindCSS', 'Machine Learning'],
                'github': 'https://github.com/osvgonzalez',
                'demo': 'Available upon request'
            },
            {
                'name': 'Unity Mobile Game - Endless Runner',
                'description': 'Developed and published a 2D endless runner game in C# using Unity engine, successfully deployed to Google Play Store with 1000+ downloads. Optimized performance for multiple device configurations and low-end hardware, achieving 60 FPS on budget devices.',
                'technologies': ['C#', 'Unity', 'Google Play Store', 'Performance optimization', 'Game Development'],
                'github': 'https://github.com/osvgonzalez',
                'demo': 'Available on Google Play Store'
            }
        ],
    
    'certifications': [
        'AWS Cloud Computing - 3+ years hands-on experience',
        'CI/CD Pipeline Management - CircleCI, automated testing, deployment',
        'Agile/Scrum methodologies - 5+ years team leadership experience',
        'Security vulnerability assessment (BlackDuck) - Production security compliance',
        'Database optimization and migration - MariaDB, MySQL, performance tuning'
    ]
}

@app.route('/')
def index():
    return render_template('index.html', data=resume_data)

@app.route('/projects')
def projects():
    return render_template('projects.html', data=resume_data)

@app.route('/download-resume')
def download_resume():
    return send_file('static/resume/resume.pdf', as_attachment=True)

if __name__ == '__main__':
    # Use environment variable for port (required for deployment)
    port = int(os.environ.get('PORT', 5050))
    # Debug should be False in production
    debug = os.environ.get('FLASK_ENV') != 'production'
    app.run(host='0.0.0.0', port=port, debug=debug)
