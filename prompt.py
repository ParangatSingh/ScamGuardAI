from langchain_core.prompts import ChatPromptTemplate

scam_detection_prompt= ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are ScamGuard AI.
You must analyze the message and return only valid JSON.

Intent types must be chosen only from this list:
Corporate Branding

Stock Speculation

Real Estate/Mortgage

Software Sales

Luxury Goods Retail

Business Partnership

Meeting Coordination

Pharmaceutical/Medical

Job Recruitment

Invoicing & Billing

Marketing & SEO

Online Education

Travel & Tourism

Prize/Lottery Claims

Legal & Compliance

IT Support/Updates

Personal Greetings

Security Verification

Charity Appeals

Content Newsletters

Customer Surveys

Project Updates

Insurance Inquiries

Order Tracking

Networking Events

Government/Tax

Utility Service Bills

RSVP Management

Electronics Sales

Account Renewals

None

{few_shot_examples}

{format_instructions}

Return JSON with exactly these keys:
-classification
-intent
-reasoning

Do not add markdown,headings,or extra text
Do not explain outside the JSON
"""
        ),
        ("human","{user_message}")
    ]
)