"""
Run with: python manage.py shell < seed_data.py
OR it is automatically run when you do: python manage.py shell < seed_data.py
"""
import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'businessai.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Service, Project, Article, Event, Feedback, Inquiry
from django.utils import timezone
from datetime import timedelta

print("Seeding database...")

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@businessai.com', 'Admin@1234')
    print("  ✓ Superuser: admin / Admin@1234")

services = [
    ('AI Virtual Assistants', 'ai-virtual-assistants', 'Deploy intelligent chatbots that resolve queries 24/7.', 'Full AI assistant suite with NLP, CRM integration, and human handoff.', 'robot', True, 1),
    ('Process Automation', 'process-automation', 'Automate workflows to cut costs and eliminate errors.', 'RPA combined with AI for complex, decision-heavy processes end-to-end.', 'gears', True, 2),
    ('Predictive Analytics', 'predictive-analytics', 'ML models to forecast demand and uncover opportunities.', 'Historical data transformed into forward-looking business intelligence.', 'chart-line', True, 3),
    ('Natural Language Processing', 'nlp-solutions', 'Extract meaning from text at enterprise scale.', 'Sentiment analysis, entity extraction, classification and intelligent search.', 'brain', True, 4),
    ('AI Security', 'ai-security', 'AI-powered threat detection and anomaly analysis.', 'Continuous monitoring of network and user behaviour with real-time alerting.', 'shield-halved', True, 5),
    ('Computer Vision', 'computer-vision', 'Automate visual inspection with deep learning.', 'Quality control, defect detection, OCR and object recognition pipelines.', 'eye', False, 6),
]
for t, s, sd, fd, ic, fe, o in services:
    Service.objects.get_or_create(slug=s, defaults={'title':t,'short_description':sd,'full_description':fd,'icon':ic,'is_featured':fe,'order':o})
print(f"  ✓ Services: {Service.objects.count()}")

projects = [
    ('AI Customer Support for Barclays', 'barclays-ai-support', 'Barclays UK', 'finance',
     'Deployed a virtual assistant handling 85% of tier-1 queries autonomously across web, mobile and telephony.',
     'Barclays needed to reduce contact centre load while maintaining CSAT scores.', 
     'Multi-channel AI assistant with intent classification and core banking API integration.',
     'Agent headcount -40%, CSAT 71%→89%, 2.3M interactions in year one.',
     'Python, TensorFlow, Azure Bot Framework', 2023, True),
    ('Predictive Maintenance for Siemens', 'siemens-predictive-maintenance', 'Siemens Energy', 'manufacturing',
     'ML platform predicting equipment failures 48 hours in advance, reducing downtime by 67%.',
     'Unplanned downtime costing €12M annually; threshold monitoring was insufficient.',
     'Real-time IoT pipeline with ensemble ML models trained on 5 years of failure data.',
     'Downtime -67%, annual savings €8.2M, ROI in 7 months.',
     'Python, Apache Kafka, Scikit-learn, Grafana', 2023, True),
    ('Document Processing for NHS England', 'nhs-document-processing', 'NHS England', 'healthcare',
     'Automated processing of 40,000 patient referral letters monthly using computer vision and NLP.',
     'Manual processing of handwritten referrals causing 3-day delays and clinical errors.',
     'OCR + handwriting recognition + NLP pipeline to extract, classify and route referrals.',
     'Processing time 3 days → 4 hours, 97.3% accuracy, staff freed for patient care.',
     'Python, PyTorch, Tesseract OCR, spaCy', 2022, True),
]
for t, s, c, i, sd, ch, so, ou, te, y, fe in projects:
    Project.objects.get_or_create(slug=s, defaults={'title':t,'client_name':c,'industry':i,'short_description':sd,'full_description':sd,'challenge':ch,'solution':so,'outcome':ou,'technologies':te,'year':y,'is_featured':fe})
print(f"  ✓ Projects: {Project.objects.count()}")

articles = [
    ('Why 87% of AI Projects Fail Before Launch', 'why-ai-projects-fail', 'Industry Insights',
     'The gap between AI ambition and deployment is wider than most executives realise. Here is what separates successful implementations from costly failures.',
     'After working on 40+ enterprise AI deployments, we have identified the patterns that separate success from failure.\n\nThe most common failure mode is starting with a solution and working backwards to a problem. Successful AI projects start with a clearly defined business problem, a measurable success metric, and executive sponsorship.\n\nData readiness is non-negotiable. Budget 60-70% of total project time for data work. And treat change management as a technical requirement — the best model in the world delivers zero value if people do not trust or use it.',
     'Dr. Sarah Chen', 7, True),
    ('Practical Guide to AI Virtual Assistants in 2025', 'ai-virtual-assistants-guide', 'Technical Guides',
     'Architecture decisions, conversation design principles, and integration patterns that drive real-world performance.',
     'Building a successful AI assistant requires more than connecting an LLM to a chat widget.\n\nThe most reliable assistants use a hybrid architecture: a fast intent classifier for common queries, an LLM for complex requests, and a rules engine for compliance-sensitive interactions.\n\nGreat conversation design starts with humility — design for graceful failure, with clear acknowledgement of limitations and smooth handoff to human agents.\n\nAn assistant that cannot access your systems is a glorified FAQ. Deep CRM and ticketing integration is what enables genuine self-service resolution.',
     'James Mitchell', 5, True),
    ('Measuring the Real ROI of Enterprise AI', 'roi-enterprise-ai', 'Business Strategy',
     'Moving beyond vanity metrics to build a rigorous business case that stands up to CFO scrutiny.',
     'Measuring AI ROI requires a more nuanced approach than traditional IT projects.\n\nDirect cost reduction is the most straightforward: labour hours saved, error rates reduced, processing time cut. Quantify these with actual before/after measurements.\n\nRevenue impact — improved retention, faster time-to-market, new capabilities — is harder to attribute but often larger. Build models with conservative and optimistic scenarios.\n\nDo not forget risk reduction: AI-driven fraud detection and compliance monitoring reduce the probability and cost of adverse events. These belong in every ROI calculation.',
     'Michael Torres', 6, True),
]
for t, s, c, ex, co, a, r, p in articles:
    Article.objects.get_or_create(slug=s, defaults={'title':t,'category':c,'excerpt':ex,'content':co,'author':a,'read_time':r,'is_published':p})
print(f"  ✓ Articles: {Article.objects.count()}")

events = [
    ('AI Innovation Summit 2025', 'ExCeL London, Royal Docks', timezone.now()+timedelta(days=45), True,
     'Our annual flagship conference: 500+ attendees, keynotes, workshops, and live demos across two days.'),
    ('Webinar: LLMs in Regulated Industries', 'Online — Zoom', timezone.now()+timedelta(days=14), True,
     'Practical 90-minute session on compliance, security and governance when deploying LLMs in finance and healthcare.'),
    ('AI for Manufacturing Workshop', 'Sunderland Software City', timezone.now()-timedelta(days=60), False,
     'Full-day intensive on predictive maintenance, quality control and supply chain optimisation.'),
    ('Digital Transformation Conference 2024', 'Manchester Central', timezone.now()-timedelta(days=120), False,
     'Business AI Solutions presented two sessions and hosted a demo booth attracting 200+ prospect conversations.'),
]
for t, l, d, u, desc in events:
    Event.objects.get_or_create(title=t, defaults={'description':desc,'location':l,'event_date':d,'is_upcoming':u})
print(f"  ✓ Events: {Event.objects.count()}")

feedbacks = [
    ('Sarah Thompson','Barclays UK','Head of Digital Operations',5,'The AI virtual assistant has transformed our contact centre. Query resolution time dropped 60% and customers are genuinely impressed by how natural the conversations feel.'),
    ('Dr Marcus Webb','NHS England','Director of Digital Innovation',5,'Their team understood the unique constraints of working within the NHS. The document processing system has given clinical staff back hours every week.'),
    ('Elena Kowalski','Siemens Energy','VP of Operations Technology',5,'We were sceptical about the ROI projections — we should not have been. The platform paid for itself in under eight months.'),
    ('James Okafor','Unilever EMEA','Chief Technology Officer',4,'Professional, technically excellent, and genuinely collaborative. They pushed back constructively when requirements were unclear, saving us significant rework.'),
    ('Priya Sharma','Lloyds Banking Group','AI Programme Lead',5,'What sets them apart is their focus on adoption, not just delivery. They stayed engaged through rollout and the result is a system people actually trust and use.'),
    ('Thomas Brennan','DHL Express Europe','Head of Automation',4,'The process automation for our parcel routing exceeded expectations. Solid technical team who understood our business, not just our code.'),
]
for n, c, r, ra, rv in feedbacks:
    Feedback.objects.get_or_create(client_name=n, company=c, defaults={'role':r,'rating':ra,'review':rv,'is_featured':True})
print(f"  ✓ Feedbacks: {Feedback.objects.count()}")

if not Inquiry.objects.exists():
    Inquiry.objects.create(name='John Smith', email='john.smith@techcorp.com', phone='+44 7700 900123',
        company='TechCorp Ltd', country='United Kingdom', job_title='Head of Innovation',
        job_details='Exploring AI virtual assistant solutions for internal helpdesk. Need to handle IT support queries, HR FAQs, and escalate complex issues. ~2,000 employees.')
    print("  ✓ Sample inquiry created")

print("\nDone! Visit http://127.0.0.1:8000")
print("Admin: http://127.0.0.1:8000/admin-panel/login/  (admin / Admin@1234)")
