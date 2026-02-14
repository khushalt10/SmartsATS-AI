# specialized questions based on keywords
TECHNICAL_QUESTIONS = {
    "python": [
        "Explain the difference between deep copy and shallow copy.",
        "How does memory management work in Python?",
        "What are decorators and how do you use them?",
        "Explain the Global Interpreter Lock (GIL)."
    ],
    "javascript": [
        "Explain the event loop in JavaScript.",
        "What is the difference between '==' and '==='?",
        "Explain closures and give an example.",
        "What are Promises and how do they differ from callbacks?"
    ],
    "react": [
        "What is the Virtual DOM?",
        "Explain the useEffect hook dependency array.",
        "What is the difference between specific state and global state?",
        "How do you optimize a React application's performance?"
    ],
    "node": [
        "Explain the concept of middleware in Express.",
        "How does Node.js handle concurrency?",
        "Difference between process.nextTick() and setImmediate()?"
    ],
    "sql": [
        "Explain the difference between INNER JOIN and LEFT JOIN.",
        "What is normalization and why is it important?",
        "Explain ACID properties in databases."
    ],
    "docker": [
        "What is the difference between an Image and a Container?",
        "Explain the purpose of Docker Compose.",
        "How do you optimize a Dockerfile size?"
    ],
    "aws": [
        "Explain the difference between S3 and EBS.",
        "What is an IAM role?",
        "Explain the concept of a VPC."
    ]
}

# General behavioral questions (STAR method recommender)
BEHAVIORAL_QUESTIONS = [
    "Tell me about a time you faced a difficult technical challenge. How did you solve it?",
    "Describe a situation where you had a conflict with a team member. How did you resolve it?",
    "Tell me about a project that failed. What did you learn?",
    "Give an example of a goal you reached and tell me how you achieved it.",
    "Describe a time you had to learn a new technology quickly."
]

# Questions for when a user is MISSING a skill found in the JD
MISSING_SKILL_TEMPLATES = [
    "I see this role requires {skill}, but it's not highlighted on your resume. How would you approach learning it?",
    "Have you used {skill} or something similar in a past project?",
    "How does your experience with other tools translate to {skill}?"
]
