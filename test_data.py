test_cases = [
    {
        "intent": "Follow up after meeting",
        "facts": [
            "Meeting on Monday",
            "Discussed AI automation",
            "Waiting for feedback"
        ],
        "tone": "professional",
        "reference": """Subject: Follow-Up on Our Meeting

Dear [Recipient],

I hope you are doing well. I wanted to follow up on our meeting held on Monday, where we discussed AI automation opportunities.

I would appreciate your feedback on the discussed points at your convenience.

Looking forward to your response.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Request for project update",
        "facts": [
            "Deadline next week",
            "Client waiting",
            "Need progress summary"
        ],
        "tone": "urgent",
        "reference": """Subject: Urgent: Request for Project Update

Dear Team,

I hope you are doing well. As the project deadline is approaching next week and the client is awaiting an update, I kindly request a brief progress summary.

Please share the details at the earliest convenience.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Apology for delay",
        "facts": [
            "Missed deadline",
            "Technical issue",
            "Will deliver tomorrow"
        ],
        "tone": "empathetic",
        "reference": """Subject: Apology for Delay

Dear [Recipient],

I sincerely apologize for missing the deadline due to an unexpected technical issue.

We are actively working on resolving it and will ensure delivery by tomorrow.

Thank you for your understanding and patience.

Warm regards,  
[Your Name]"""
    },

    {
        "intent": "Schedule a meeting",
        "facts": [
            "Available Thursday",
            "Discuss roadmap",
            "30 minutes"
        ],
        "tone": "professional",
        "reference": """Subject: Meeting Request

Dear [Recipient],

I hope you are doing well. I would like to schedule a 30-minute meeting on Thursday to discuss the project roadmap.

Please let me know if the time works for you.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Thank a client",
        "facts": [
            "Successful project",
            "Appreciate support",
            "Future collaboration"
        ],
        "tone": "friendly",
        "reference": """Subject: Thank You for Your Support

Dear [Recipient],

I would like to sincerely thank you for your support throughout the successful completion of our project.

We truly appreciate the collaboration and look forward to working together again in the future.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Send proposal",
        "facts": [
            "Attached proposal",
            "Pricing included",
            "Valid for 30 days"
        ],
        "tone": "formal",
        "reference": """Subject: Proposal Submission

Dear [Recipient],

Please find attached the proposal, which includes detailed pricing information. Kindly note that the proposal is valid for 30 days.

Please feel free to reach out for any clarifications.

Sincerely,  
[Your Name]"""
    },

    {
        "intent": "Reschedule meeting",
        "facts": [
            "Conflict Monday",
            "Request Tuesday",
            "Same time"
        ],
        "tone": "polite",
        "reference": """Subject: Request to Reschedule Meeting

Dear [Recipient],

I hope you are doing well. Due to a scheduling conflict on Monday, I would like to request rescheduling the meeting to Tuesday at the same time.

Please let me know if this works for you.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Onboard employee",
        "facts": [
            "Start Monday",
            "Documents required",
            "HR contact"
        ],
        "tone": "welcoming",
        "reference": """Subject: Welcome Aboard!

Dear [Employee Name],

We are excited to welcome you starting Monday. Please ensure you bring the required documents for onboarding.

For any assistance, feel free to reach out to our HR team.

Looking forward to having you on board.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Payment reminder",
        "facts": [
            "Invoice overdue",
            "Amount $500",
            "Due last week"
        ],
        "tone": "firm",
        "reference": """Subject: Payment Reminder

Dear [Recipient],

This is a reminder that the invoice amount of $500, which was due last week, is currently overdue.

We kindly request you to process the payment at your earliest convenience.

Best regards,  
[Your Name]"""
    },

    {
        "intent": "Team update",
        "facts": [
            "Project 80% complete",
            "Testing ongoing",
            "Launch next week"
        ],
        "tone": "informal",
        "reference": """Subject: Quick Team Update

Hi Team,

Just a quick update — the project is about 80% complete, and testing is currently ongoing.

We are on track for launch next week.

Great work everyone!

Thanks,  
[Your Name]"""
    }
]