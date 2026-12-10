# GHL Architects: service catalogue.
# Built from research of GoHighLevel service listings (Fiverr, Upwork, Contra) and GHL agencies
# (e.g. GHL Scale Up, E2M, Ecosire). Copy is our own.

CATS = [
    ("build", "Build & setup", "Get your account set up properly the first time."),
    ("ai", "AI & conversations", "Answer every call, chat and message, day or night."),
    ("agency", "Agency & SaaS", "Run GoHighLevel as your own branded platform."),
    ("deliver", "Messaging & deliverability", "Make sure your texts and emails actually arrive."),
    ("connect", "Integrations & migration", "Connect your tools and move everything into one place."),
    ("support", "Ongoing support", "Keep your system running and growing every month."),
]

S = []
def svc(**k): S.append(k)

# ---------------- BUILD ----------------
svc(slug="gohighlevel-sub-account-setup", cat="build", icon="settings", name="GoHighLevel Sub-Account Setup",
    short="A complete, ready-to-use sub-account: settings, phone, email, users, pipelines and the basics wired together.",
    h1="GoHighLevel sub-account setup, done properly from day one",
    intro="Most sub-accounts are half set up: a few pages, a broken form and no follow-up. We configure the whole sub-account so every lead is captured, tracked and followed up from the first day it goes live.",
    pains=[("The sub-account was never finished", "The tools are there, but nothing is connected and leads still slip through."),
           ("Settings are scattered and confusing", "Business profile, phone, email, domains, users and permissions all live in different places."),
           ("You're not sure what's actually working", "Forms submit, but nobody knows where the lead went or who follows up.")],
    includes=["Business profile, time zone and branding", "Phone number and call settings", "Sending email and domain connection", "Users, roles and permissions", "Custom fields, tags and custom values", "Pipelines and opportunity stages", "Lead capture forms and a booking calendar", "Core follow-up workflows, tested end to end"],
    who=["Business owners new to GoHighLevel", "Teams whose sub-account setup stalled", "Agencies setting up a new client sub-account"],
    faqs=[("Do I need my own GoHighLevel account?", "You need a sub-account, either from your own agency account or from the agency that provides your GoHighLevel. Everything we build stays in it."),
          ("Can you start from a sub-account I've already partly set up?", "Yes. We review what's there, keep what works and rebuild what doesn't.")])

svc(slug="crm-pipeline-setup", cat="build", icon="kanban", name="CRM & Pipeline Setup",
    short="Pipelines, stages, tags and custom fields that match how you actually sell.",
    h1="A CRM and pipeline that matches how you sell",
    intro="Your pipeline should show at a glance where every deal stands. We design stages, fields and tags around your sales process, then automate the moves between them so your team stops updating things by hand.",
    pains=[("Leads sit in one long list", "No stages, no owners, no way to see what needs attention today."),
           ("Your team tracks deals in spreadsheets", "The CRM is out of date the moment someone forgets to update it."),
           ("Nothing moves automatically", "Every stage change, task and reminder depends on someone remembering.")],
    includes=["Sales process mapping", "Pipelines and stages for each offer", "Custom fields, tags and smart lists", "Lead source tracking", "Automatic stage moves and task creation", "Round-robin and owner assignment", "Opportunity values and win/loss reasons", "Team walkthrough recording"],
    who=["Sales teams of any size", "Service businesses with several offers", "Agencies standardising client CRMs"],
    faqs=[("Can you import my existing contacts?", "Yes. We clean and map your CSV or export into the right fields, tags and pipeline stages."),
          ("Can different team members see different pipelines?", "Yes. We set user permissions so each person sees what they need.")])

svc(slug="workflow-automation", cat="build", icon="workflow", name="Workflow Automation",
    short="Follow-up, nurture, reminders and internal alerts that run on their own.",
    h1="GoHighLevel workflow automation that runs without you",
    intro="Workflows are where GoHighLevel earns its keep. We build the follow-up, nurture, reminder and internal-alert automations your business needs, with clean triggers and logic, and we test every path before it goes live.",
    pains=[("Leads go cold because follow-up is manual", "By the time someone calls back, the lead has booked with a competitor."),
           ("Your workflows are a tangle", "Duplicate triggers, broken waits and messages sent twice."),
           ("You don't know which automations are firing", "Nothing is named, documented or tested.")],
    includes=["Speed-to-lead follow-up (SMS, email, call)", "Missed-call text-back", "Long-term nurture sequences", "Appointment confirmations and reminders", "No-show and re-booking flows", "Internal notifications and task assignment", "If/else logic, goals and wait steps", "End-to-end testing and a naming system"],
    who=["Any business that follows up with leads", "Teams with messy, inherited automations", "Agencies building repeatable client systems"],
    faqs=[("Can you fix workflows I already have?", "Yes. We audit them, remove duplicates and broken steps, and rebuild them cleanly."),
          ("Do you write the email and SMS copy too?", "Yes, we can write the messages, or use yours.")])

svc(slug="funnels-landing-pages", cat="build", icon="funnel", name="Funnels & Landing Pages",
    short="Lead, booking, sales and webinar funnels designed around one clear goal.",
    h1="GoHighLevel funnels and landing pages built to convert",
    intro="We design and build funnels inside GoHighLevel that move a visitor towards one clear action, whether that's a booked call, a form or a sale. Every funnel is mobile-ready and connected to your CRM and follow-up.",
    pains=[("Your pages look dated or break on mobile", "Visitors leave before they even read the offer."),
           ("Funnels aren't connected to anything", "Leads land in GoHighLevel with no follow-up and no tracking."),
           ("You keep rebuilding the same pages", "Every campaign starts from a blank page.")],
    includes=["Lead-capture and opt-in funnels", "Booking and application funnels", "Sales pages with order forms, bumps and upsells", "Webinar and event registration", "Thank-you and confirmation pages", "Mobile-first design and speed checks", "Pixel and conversion tracking", "Connected forms, tags and follow-up"],
    who=["Coaches, consultants and course creators", "Local and service businesses", "Agencies needing funnels for clients"],
    faqs=[("Can you copy a design I like?", "We can match a layout and style you like, using your own brand and content."),
          ("Do you connect my domain?", "Yes. We connect your domain or subdomain and check that SSL is working.")])

svc(slug="website-design", cat="build", icon="layout", name="Website Design",
    short="Fast, mobile-ready websites built inside GoHighLevel and wired to your CRM.",
    h1="Websites built in GoHighLevel, connected to everything",
    intro="Keep your website, CRM and follow-up in one place. We design multi-page GoHighLevel websites with your branding, clear calls to action and forms that feed straight into your pipeline.",
    pains=[("Your site lives on a separate platform", "Forms send emails instead of creating leads in your CRM."),
           ("It's slow or hard to update", "Every change needs a developer."),
           ("It doesn't turn visitors into enquiries", "No clear next step on any page.")],
    includes=["Multi-page site design and build", "Mobile and tablet layouts", "Contact, quote and booking forms", "Chat widget placement", "On-page SEO basics (titles, meta, headings)", "Domain and SSL connection", "Blog setup (optional)", "Editing walkthrough for your team"],
    who=["Local service businesses", "Professional services and clinics", "Agencies moving client sites into GoHighLevel"],
    faqs=[("Can you rebuild my current site in GoHighLevel?", "Yes. See our migration service for moving an existing site over."),
          ("Will I be able to edit it myself?", "Yes. It's built in the GoHighLevel builder, and we show you how to edit it.")])

svc(slug="calendar-booking-setup", cat="build", icon="calendar", name="Calendars & Booking",
    short="Booking calendars, round-robin, reminders and no-show follow-up.",
    h1="Booking calendars that fill themselves",
    intro="We set up GoHighLevel calendars so prospects can book in a few clicks, get reminded automatically and get chased if they don't show, across one person or a whole team.",
    pains=[("Back-and-forth to find a time", "Leads go cold while you trade messages."),
           ("No-shows waste your day", "Nobody reminds them, and nobody re-books them."),
           ("Your team's calendars don't sync", "Double bookings and missed appointments.")],
    includes=["Personal, round-robin and class calendars", "Google and Outlook calendar sync", "Availability, buffers and booking limits", "Booking forms with qualifying questions", "Confirmations and SMS/email reminders", "No-show and re-schedule workflows", "Calendar embeds on your site and funnels", "Payments at booking (optional)"],
    who=["Consultants and coaches", "Clinics, salons and med spas", "Sales teams booking demos"],
    faqs=[("Can people pay when they book?", "Yes, we can connect payments to the booking calendar."),
          ("Can you set up booking for a whole team?", "Yes. Round-robin calendars share bookings across team members.")])

svc(slug="memberships-courses-communities", cat="build", icon="book", name="Memberships, Courses & Communities",
    short="Course portals, member areas and communities with payments and drip access.",
    h1="Courses, memberships and communities in GoHighLevel",
    intro="Host your course, member area or community in the same system that sells it. We build the portal, structure your lessons, connect payments and automate access so members get in the moment they pay.",
    pains=[("Your course lives on yet another platform", "Another login, another bill, another integration to break."),
           ("Access is granted by hand", "Members wait, and you lose time."),
           ("Students drop off", "No reminders, no drip schedule, no community.")],
    includes=["Course and membership portal setup", "Modules, lessons and drip schedules", "Product offers and access levels", "Checkout and payment connection", "Automatic access on purchase", "Welcome and progress emails", "Community groups and channels", "Client portal branding"],
    who=["Course creators and coaches", "Membership and subscription businesses", "Agencies offering training to clients"],
    faqs=[("Can you move my course from Kajabi or Teachable?", "Yes. See our migration service."),
          ("Can members pay monthly?", "Yes. We can set up one-time, subscription or payment-plan offers.")])

svc(slug="ecommerce-payments-setup", cat="build", icon="cart", name="E-commerce & Payments",
    short="Online store, checkout, invoices, text-to-pay and payment integrations.",
    h1="Take payments and sell online inside GoHighLevel",
    intro="We connect your payment processor and set up products, checkouts, invoices and text-to-pay, so you can get paid from your funnels, store, calendar and conversations.",
    pains=[("Payments live outside your CRM", "You can't see who paid without checking another tool."),
           ("Chasing invoices takes hours", "No automatic reminders, no easy way to pay."),
           ("Abandoned checkouts are lost", "Nobody follows up with people who almost bought.")],
    includes=["Stripe, PayPal or other processor connection", "Products, prices and subscriptions", "Online store setup", "Order forms, bumps and upsells", "Invoices, estimates and text-to-pay", "Abandoned checkout follow-up", "Coupons and promo codes", "Payment-triggered workflows"],
    who=["Product and digital sellers", "Service businesses that invoice", "Course and membership businesses"],
    faqs=[("Which payment processors can you connect?", "Whichever GoHighLevel supports in your account, most commonly Stripe and PayPal."),
          ("Can you set up recurring billing?", "Yes. Subscriptions and payment plans are included.")])

svc(slug="reputation-management", cat="build", icon="star", name="Reputation Management",
    short="Automated review requests, smart routing and Google Business Profile connection.",
    h1="Get more 5-star reviews on autopilot",
    intro="Reviews win local customers. We automate review requests after every job or visit, route happy customers to Google and unhappy ones to a private feedback form, and connect your Google Business Profile so you can reply from GoHighLevel.",
    pains=[("You forget to ask for reviews", "Happy customers leave without saying anything."),
           ("One bad review hurts", "Unhappy customers vent publicly before you hear about it."),
           ("Replying is a chore", "Reviews sit unanswered for weeks.")],
    includes=["Google Business Profile connection", "Review request workflows (SMS and email)", "Smart routing: happy to Google, unhappy to private feedback", "Follow-up for non-responders", "Review widget for your website", "AI-assisted review replies", "Review tracking in reporting", "Staff trigger (one tap after a job)"],
    who=["Local service businesses", "Clinics, salons and med spas", "Agencies offering reviews to clients"],
    faqs=[("Will this work for multiple locations?", "Yes. Each location can have its own profile and review link."),
          ("Is review gating allowed?", "We set up routing that still lets every customer leave a public review, in line with Google's policies.")])

svc(slug="reporting-dashboards", cat="build", icon="chart", name="Reporting & Dashboards",
    short="Custom dashboards for leads, pipeline, calls, ads and revenue.",
    h1="Dashboards that show what's actually working",
    intro="We build GoHighLevel dashboards and reports around the numbers you care about: lead sources, pipeline value, appointments, calls and revenue, so you can make decisions without exporting spreadsheets.",
    pains=[("You don't know where leads come from", "Ad spend goes up, but you can't tell what's paying off."),
           ("Reports take hours to build", "You export, paste and format every week."),
           ("Clients ask for numbers you can't show", "No clean report to send them.")],
    includes=["Custom dashboard widgets", "Lead source and attribution setup", "Pipeline and revenue reporting", "Appointment and show-rate tracking", "Call reporting", "Ad reporting connection", "Scheduled report emails", "Client-ready agency reports"],
    who=["Owners who want clear numbers", "Sales managers", "Agencies reporting to clients"],
    faqs=[("Can you track which ads bring leads?", "Yes. We set up UTM and source tracking so attribution shows in your reports."),
          ("Can clients see their own dashboard?", "Yes. We can set up dashboards inside each client's account.")])

# ---------------- AI ----------------
svc(slug="ai-voice-agents", cat="ai", icon="phone", name="AI Voice Agents",
    short="An AI receptionist that answers calls, qualifies callers and books appointments 24/7.",
    h1="AI voice agents that answer every call",
    intro="Missed calls are missed revenue. We build GoHighLevel Voice AI agents that answer inbound calls, answer common questions, qualify callers and book them straight into your calendar, then start your follow-up workflows after every call.",
    pains=[("Calls go to voicemail after hours", "Callers hang up and ring the next business."),
           ("Your team spends the day on repeat questions", "Hours, prices and directions, over and over."),
           ("Hiring a receptionist is expensive", "And they can't work around the clock.")],
    includes=["Voice AI agent setup in your account", "Call script and prompt design", "Knowledge base from your FAQs and website", "Qualifying questions and data capture", "Calendar booking during the call", "Call transfer to a human", "Post-call workflows and notes in the CRM", "Testing and tuning on real calls"],
    who=["Service businesses that live on the phone", "Clinics, salons and med spas", "Agencies reselling AI receptionists"],
    faqs=[("Does it sound robotic?", "We tune the voice, pace and script, and test on real calls before going live."),
          ("Can it book appointments?", "Yes. With HighLevel's Appointment Booking action, it books the caller on your calendar during the call.")])

svc(slug="conversation-ai-chatbots", cat="ai", icon="chat", name="Conversation AI & Chatbots",
    short="AI that replies to SMS, website chat, Facebook and Instagram DMs and books appointments.",
    h1="Conversation AI that replies in seconds",
    intro="We set up GoHighLevel Conversation AI to reply to website chat, SMS, email, Facebook, Instagram and WhatsApp messages instantly, answer questions from your own content, qualify leads and book them in, handing over to your team when it should.",
    pains=[("Messages wait hours for a reply", "Leads who message at night have moved on by morning."),
           ("DMs are scattered across apps", "Some never get answered at all."),
           ("Your team answers the same questions all day", "Time that should go to closing.")],
    includes=["Conversation AI bot setup", "Website chat widget", "SMS, Facebook and Instagram channels", "Training on your FAQs, services and website", "Lead qualification and data capture", "Appointment booking in chat", "Human hand-off rules", "Prompt tuning and testing"],
    who=["Businesses that get lots of enquiries", "E-commerce and appointment businesses", "Agencies adding AI to client accounts"],
    faqs=[("Will it make things up?", "We train it on your content and set clear rules on what it can and can't answer."),
          ("Can my team take over a chat?", "Yes. We set hand-off rules and your team can step in anytime.")])

svc(slug="gohighlevel-ai-studio-new-features", cat="ai", icon="spark", name="AI Studio & New Features",
    short="Set up GoHighLevel's newest tools: AI Studio, Client App Builder, Creator Studio, Content AI and Meeting Room.",
    h1="GoHighLevel AI Studio, Client App Builder & new feature setup",
    intro="HighLevel keeps shipping powerful new tools: AI Studio builds pages from a prompt, Client App Builder creates branded web portals and Android apps, Creator Studio designs posts, ads and short videos, Content AI writes posts, emails and blogs, and Meeting Room runs video calls with AI summaries. We switch them on, set them up properly and connect them to your forms, calendars and workflows so they actually bring in business.",
    pains=[("You've seen the new features but haven't used them", "They sit in Labs or the sidebar, and nobody on the team has time to learn them."),
           ("AI output looks generic", "Pages, posts and apps don't match your brand, offer or audience."),
           ("New tools aren't connected to anything", "A page with no form, an app with no members, a meeting with no follow-up.")],
    includes=["Turning features on in Labs for the right sub-accounts", "AI Studio pages and sites with working forms and calendars", "Client App Builder portals and Android apps for members", "Creator Studio social posts, ads, flyers and short videos", "Content AI in Social Planner, blogs and emails, in your Brand Voice", "Meeting Room links for calendars, courses, events and webinars", "User permissions for each team member", "Workflows that follow up after every form, booking and meeting"],
    who=["Agencies who want to offer the new tools to clients", "Coaches and course creators who want a branded app", "Businesses that want content and pages done faster"],
    faqs=[("Are these features available on every plan?", "Not always. Several are released through Labs and must be turned on first, some are in beta, and HighLevel says Meeting Room is only available to agencies on the $497 plan. We check what your account has before we start."),
          ("Does AI Studio replace the funnel and website builder?", "No, it adds to it. AI Studio builds pages and simple sites from a prompt, and it can add forms and calendars so the page captures leads and bookings. We review and refine what it creates before anything goes live."),
          ("Can Client App Builder make a mobile app?", "Yes. HighLevel says it can create branded web portals and Android apps, and generate an installable Android APK from the builder. The apps use your Client Portal, so members, courses and communities carry over."),
          ("Do these AI tools cost extra?", "Some are usage-based. Creator Studio, for example, is priced by usage, and HighLevel sends usage notifications. We explain the costs in your account before we switch anything on.")])

svc(slug="ai-agent-studio", cat="ai", icon="spark", name="AI Agents & AI Workflows",
    short="Custom AI agents and AI steps inside workflows for content, routing and follow-up.",
    h1="Custom AI agents and AI-powered workflows",
    intro="Beyond chat and calls, AI can sort leads, write follow-ups, summarise calls and update records. We build AI agents and AI workflow steps in GoHighLevel, and connect external AI tools when needed.",
    pains=[("You know AI could help, but not where", "Lots of hype, no clear use."),
           ("Leads need sorting before anyone calls", "Someone reads every form by hand."),
           ("Notes and summaries never get written", "Context is lost between calls.")],
    includes=["AI use-case review for your business", "AI agents built in Agent Studio", "AI workflow actions (classify, summarise, draft)", "Lead scoring and routing with AI", "Call and conversation summaries to the CRM", "External AI connections (OpenAI, Claude, Gemini)", "Guardrails and testing", "Documentation"],
    who=["Teams that want practical AI", "Businesses with high lead volume", "Agencies building AI offers"],
    faqs=[("Do I need a separate AI subscription?", "Native GoHighLevel AI is usage-based in your account. For external models you'd use your own API account."),
          ("Can AI update contact records?", "Yes. We can map AI outputs into custom fields and tags.")])

svc(slug="whatsapp-integration", cat="ai", icon="whatsapp", name="WhatsApp Integration",
    short="WhatsApp connected to your inbox, workflows and templates.",
    h1="WhatsApp inside your GoHighLevel inbox",
    intro="If your customers live on WhatsApp, so should your follow-up. We connect WhatsApp to GoHighLevel so messages land in your shared inbox and can be sent from workflows with approved templates.",
    pains=[("WhatsApp chats live on one person's phone", "Nobody else can see or reply."),
           ("Follow-up is manual", "No templates, no automation."),
           ("You're not sure what's allowed", "Template rules and opt-ins are confusing.")],
    includes=["WhatsApp connection to GoHighLevel", "Business profile setup", "Message template creation and submission", "Inbox and team assignment", "WhatsApp steps in workflows", "Opt-in capture on forms", "Conversation AI on WhatsApp (optional)", "Testing"],
    who=["Businesses with international customers", "Clinics and appointment businesses", "E-commerce brands"],
    faqs=[("Is there an extra cost?", "WhatsApp in GoHighLevel is a paid add-on plus per-conversation fees, billed in your account."),
          ("Can WhatsApp messages be automated?", "Yes, using approved templates in workflows.")])

# ---------------- AGENCY & SAAS ----------------
svc(slug="gohighlevel-snapshot-setup", cat="agency", icon="layers", name="Snapshot Setup & Deployment",
    short="Snapshots built, loaded, shared and kept up to date across your client sub-accounts.",
    h1="GoHighLevel snapshot setup, customization & deployment",
    intro="A good snapshot lets you launch a new client in minutes instead of rebuilding the same funnels, workflows and settings every time. We build your snapshot from a clean source sub-account, load it into client accounts without overwriting the wrong things, and keep every linked sub-account up to date.",
    pains=[("Every new client is a rebuild", "The same funnels, workflows and pipelines get set up by hand again and again."),
           ("Loading a snapshot broke a live account", "Assets were overwritten because conflicts weren't checked first."),
           ("Your clients are on different versions", "Updates made after launch never reached the sub-accounts already using the snapshot.")],
    includes=["A clean source sub-account to build the snapshot from", "Snapshot creation with only the assets you want", "Loading into existing sub-accounts with every conflict checked", "New sub-accounts created from the snapshot", "Share links for other agencies or buyers", "Refreshing the snapshot after changes", "Pushing selected updates to linked sub-accounts", "Post-load testing of forms, workflows and calendars"],
    who=["Agencies onboarding clients in one niche", "SaaS Mode agencies", "Anyone selling or sharing snapshots"],
    faqs=[("Will loading a snapshot overwrite my existing work?", "Only if you choose it. When a snapshot is loaded into an existing sub-account, you pick the assets and decide for each conflict whether to override it or skip it. We check every one before anything is replaced."),
          ("If I update my snapshot, do my clients get the changes?", "Not automatically. The snapshot is refreshed first, then updates are pushed to linked sub-accounts inside your agency, choosing which assets to send. Agencies you shared it with outside your own need to import the updated snapshot."),
          ("Can you share my snapshot with another agency?", "Yes. HighLevel lets you share a snapshot with a permanent link for repeated imports or a one-time link you send directly."),
          ("Can you fix a snapshot someone else built?", "Yes. We review it in a test sub-account, clean it up and rebuild what doesn't work before it goes to clients.")])

svc(slug="saas-mode-setup", cat="agency", icon="cloud", name="SaaS Mode Setup",
    short="Plans, pricing, Stripe rebilling and automatic account creation for reselling GoHighLevel.",
    h1="Launch GoHighLevel as your own SaaS",
    intro="SaaS Mode lets you sell GoHighLevel under your brand on a monthly plan. We configure your plans, pricing, Stripe billing, rebilling for phone, email and AI, and the automatic account creation that happens when someone signs up.",
    pains=[("SaaS Mode settings are overwhelming", "Plans, features, rebilling and Stripe all have to line up."),
           ("Sign-ups need manual work", "Accounts aren't created or loaded automatically."),
           ("Usage costs eat your margin", "Phone, email and AI usage isn't being rebilled.")],
    includes=["SaaS plan and feature configuration", "Monthly and annual plan pricing", "Stripe or payment provider connection", "Rebilling for phone, email and AI usage", "Automatic sub-account creation", "Snapshot loaded on sign-up", "Checkout and onboarding funnel", "Client welcome and onboarding emails"],
    who=["Agencies on HighLevel's $497 plan", "Consultants launching a niche SaaS", "Agencies moving clients to subscriptions"],
    faqs=[("Which GoHighLevel plan do I need?", "SaaS Mode is part of HighLevel's $497/month plan, formerly called Agency Pro and now the Founder Plan."),
          ("Can you set up my pricing page and checkout?", "Yes. That's part of the setup.")])

svc(slug="white-label-branding", cat="agency", icon="brand", name="White-Label Branding",
    short="Your domain, logo, colors and branded login so clients only see your brand.",
    h1="White-label GoHighLevel under your own brand",
    intro="Your clients should log in to your software, not someone else's. We set up your branded app domain, logo, colors, login page, support details and sender settings so the whole experience carries your brand.",
    pains=[("Clients see the wrong brand", "It feels like you're reselling someone else's tool."),
           ("DNS and domains are confusing", "CNAMEs, SSL and subdomains never quite work."),
           ("Emails come from the wrong place", "Notifications don't match your brand.")],
    includes=["Custom app domain and DNS setup", "Logo, favicon and brand colors", "Branded login page", "Support email and help links", "Branded sender and notification settings", "White-label mobile app guidance", "Branding inside client sub-accounts", "Final check from a client's view"],
    who=["Agencies reselling GoHighLevel", "SaaS-mode agencies", "Consultants with their own platform brand"],
    faqs=[("Do I need access to my domain provider?", "Yes, or you can give us the DNS records to add. We guide you through it."),
          ("Can you brand the mobile app?", "We can guide you through the white-label app options available on your plan.")])

svc(slug="dashboard-theme-customization", cat="agency", icon="palette", name="Dashboard & Theme Customization",
    short="Custom CSS and JavaScript themes, layouts and login pages for a premium software feel.",
    h1="A custom GoHighLevel dashboard theme",
    intro="Colors and a logo are just the start. We design custom CSS and JavaScript themes for your agency dashboard and client accounts: layout, navigation, typography, login page and dashboard banners, using only GoHighLevel's supported custom code settings.",
    pains=[("Your platform looks like everyone else's", "Clients can tell it's off-the-shelf."),
           ("The interface overwhelms clients", "Too many menus, not enough clarity."),
           ("You tried CSS and broke something", "Layouts shift every time GoHighLevel updates.")],
    includes=["Custom theme design", "Custom CSS for agency and sub-accounts", "Custom JavaScript enhancements", "Branded login page", "Sidebar and navigation styling", "Dashboard banners and widgets", "Light and dark versions (optional)", "Update checks after platform changes"],
    who=["White-label and SaaS agencies", "Agencies with a strong brand", "Consultants selling a premium platform"],
    faqs=[("Will a GoHighLevel update break my theme?", "Updates can change the interface. We write resilient CSS and offer update checks."),
          ("Is custom code safe?", "Yes. We only use GoHighLevel's built-in Custom CSS and JS settings.")])

svc(slug="client-onboarding-automation", cat="agency", icon="rocket", name="Client Onboarding Automation",
    short="Sign-up to live account: forms, account creation, snapshot loading and welcome sequences.",
    h1="Automate client onboarding from sign-up to launch",
    intro="We build an onboarding system that takes a new client from payment to a ready account: intake forms, automatic account creation, snapshot loading, task assignment and welcome emails, so nothing depends on memory.",
    pains=[("Onboarding takes days of back-and-forth", "Chasing logins, logos and details by email."),
           ("Every client gets a different experience", "Steps are missed depending on who's handling it."),
           ("You can't see where each client is stuck", "No pipeline for onboarding.")],
    includes=["Onboarding intake forms", "Automatic sub-account creation", "Snapshot loading and custom values", "Onboarding pipeline and tasks", "Welcome emails and SMS", "Asset collection (logos, access, details)", "Kick-off call booking", "Internal alerts for your team"],
    who=["Agencies onboarding clients every month", "SaaS-mode agencies", "Done-for-you service providers"],
    faqs=[("Can it collect files from clients?", "Yes. Forms can collect uploads such as logos and documents."),
          ("Does it work with SaaS Mode?", "Yes. It can run from a SaaS sign-up or a manual sale.")])

svc(slug="custom-app-development", cat="agency", icon="code", name="Custom App Development",
    short="Private and marketplace apps, custom workflow actions and OAuth integrations.",
    h1="Custom GoHighLevel apps and marketplace development",
    intro="When native features aren't enough, we build custom apps on the GoHighLevel API: private apps for your agency, marketplace-ready apps, custom workflow actions and triggers, and custom payment or conversation providers.",
    pains=[("GoHighLevel can't do one thing you need", "And it holds up your whole process."),
           ("Zapier chains are fragile and expensive", "One broken step stops everything."),
           ("You have an app idea for the marketplace", "But no developer who knows the platform.")],
    includes=["Requirements and technical scoping", "OAuth 2.0 app setup", "Custom workflow actions and triggers", "Webhook handling", "Custom settings pages inside GoHighLevel", "Marketplace submission support", "Hosting and deployment", "Documentation and handover"],
    who=["Agencies with unique processes", "SaaS founders building on GoHighLevel", "Businesses outgrowing Zapier"],
    faqs=[("Do you build on the current API?", "Yes, we build on HighLevel's current API with OAuth."),
          ("How long does a custom app take?", "It depends on scope. We give you a timeline after scoping.")])

# ---------------- DELIVERABILITY ----------------
svc(slug="gohighlevel-a2p-registration", cat="deliver", icon="shield", name="A2P 10DLC Registration",
    short="A2P Brand and Campaign registration in your Trust Center, compliant opt-ins, and fixes for rejected campaigns.",
    h1="GoHighLevel A2P 10DLC registration & setup services",
    intro="To text US contacts from a 10-digit local number in GoHighLevel, your business needs an approved A2P 10DLC Brand and Campaign. We prepare your website and opt-in forms, submit the registration in your Trust Center, and work through every rejection reason until your numbers show A2P Verified.",
    pains=[("Your A2P campaign was rejected", "You have an error code and a list of fixes, and it isn't clear which ones matter or which fields can still be edited."),
           ("You're not sure which registration you need", "Standard Brand or Sole Proprietor, Low Volume or High Volume, Chat Widget Setup or Manual Setup."),
           ("Your opt-in and website don't pass review", "Missing checkbox disclosures, consent bundled into your terms, or a privacy policy that allows sharing mobile numbers.")],
    includes=["Standard or Sole Proprietor Brand, chosen correctly", "Business details matched to your official records", "Campaign use case, description and sample messages", "SMS opt-in checkbox and consent wording on your forms", "Privacy policy and terms checked for SMS requirements", "Submission in Settings → Phone System → Trust Center", "Every rejection reason fixed and resubmitted", "Numbers linked and checked for A2P Verified"],
    who=["Businesses texting US contacts from GoHighLevel", "Agencies registering client sub-accounts", "Anyone with a rejected A2P Brand or Campaign"],
    faqs=[("Do you guarantee A2P approval?", "No one can. Carriers and the registration partner make the final decision. We make sure your Brand, website, opt-in and sample messages meet the requirements HighLevel lists, so you are not rejected for problems that can be fixed."),
          ("Should I register as a Standard Brand or a Sole Proprietor?", "HighLevel's rule is simple: if your business has an EIN, Tax ID, Business Number or another accepted registration number, it registers as a Standard Brand. Sole Proprietor is for individuals or one-person businesses without one, and uses a single phone number."),
          ("My campaign was rejected. Do I have to pay the vetting fee again?", "HighLevel says eligible rejected campaigns can be corrected and resubmitted without another Campaign Vetting Fee. Some fields, like the use case or parts of the opt-in, can't be edited, and then a new campaign may be needed. Campaigns rejected for forbidden content are not eligible for resubmission."),
          ("Do I need a website to register?", "Yes. HighLevel requires a live, public website that identifies your business and matches your Brand, with your Privacy Policy and Terms & Conditions accessible."),
          ("Do toll-free numbers need A2P 10DLC?", "No. Toll-free numbers use a separate toll-free verification process, not A2P Brand and Campaign registration."),
          ("When can I start texting?", "After approval, each number must be linked to the campaign and finish carrier registration. Wait until the number shows A2P Verified under Settings → Phone System → Phone Numbers.")])

svc(slug="gohighlevel-email-deliverability", cat="deliver", icon="mail", name="Email Deliverability Setup",
    short="Dedicated sending domain, SPF, DKIM and DMARC, and fixes for GoHighLevel emails landing in spam.",
    h1="GoHighLevel email deliverability setup & troubleshooting",
    intro="If your GoHighLevel emails land in spam, the cause is usually the setup: no dedicated sending domain, missing DNS records, or a From address that doesn't match the domain you send from. We set up and verify your sending domain, align your From addresses, and fix the authentication problems that hurt inbox placement.",
    pains=[("Your emails land in spam", "Or don't arrive at all, even to people who asked for them."),
           ("You're sending without a dedicated domain", "HighLevel says that often sends email to spam, even with good practices."),
           ("SPF, DKIM and DMARC are a mystery", "Records are missing, duplicated or don't match your From address.")],
    includes=["Dedicated sending domain on a subdomain like mail.yourdomain.com", "DNS records added and verified in HighLevel", "DMARC record and monitoring", "From addresses aligned with your sending domain", "Default header fallback for mismatched From addresses", "Separate sending domain for calendar emails, if needed", "Test emails checked for SPF and DKIM passes", "Warm-up and list hygiene guidance"],
    who=["Businesses sending email from GoHighLevel", "Agencies managing many sending domains", "Anyone whose GoHighLevel emails go to spam"],
    faqs=[("Do I need a dedicated sending domain?", "HighLevel recommends one. It sends email that appears to come from your brand, and HighLevel says not having one often results in emails going to spam despite good practices."),
          ("Which From email should I use?", "One on the same domain as your sending domain. If you send from mail.yourdomain.com, use name@yourdomain.com or name@mail.yourdomain.com, never an address on a different domain."),
          ("Do I need access to my DNS?", "Yes, or someone who has it. The records HighLevel gives you have to be added at your domain provider before the domain verifies."),
          ("I use my own SMTP provider. Can you still help?", "Yes, with the setup in GoHighLevel and your DNS. HighLevel's dedicated sending domains apply to LC Email, so deliverability on a custom SMTP provider also depends on that provider's own rules."),
          ("Will this stop every email going to spam?", "It fixes the technical side, which is where most problems start. List quality, consent and content also matter, and we advise on those too.")])

# ---------------- CONNECT ----------------
svc(slug="gohighlevel-integrations", cat="connect", icon="plug", name="GoHighLevel Integrations",
    short="Connect GoHighLevel to your other tools with webhooks, the HighLevel API, Zapier, Make or n8n.",
    h1="GoHighLevel integration services & workflow automation",
    intro="We connect GoHighLevel to the tools your business already runs on, from payment and booking tools to spreadsheets, other CRMs and custom software. We use HighLevel's own webhook triggers and actions, scoped Private Integration tokens for the API, and Zapier, Make or n8n where they fit best.",
    pains=[("Your tools don't talk to each other", "Leads and payments are copied between systems by hand, and things get missed."),
           ("Old integrations are quietly breaking", "Zaps and scripts still use legacy API keys that HighLevel no longer supports."),
           ("A simple trigger isn't enough", "You need data mapped into the right fields, two-way updates, or a call to a custom API.")],
    includes=["Integration review: what connects to what", "Inbound Webhook triggers to bring data into workflows", "Custom Webhook actions to send data out", "Private Integration tokens with only the scopes needed", "Moving old API key connections to Private Integrations", "Zapier, Make and n8n scenarios", "Field mapping into contacts, opportunities and custom fields", "End-to-end testing and handover notes"],
    who=["Businesses running several tools next to GoHighLevel", "Agencies connecting client systems", "Teams replacing manual data entry"],
    faqs=[("Do you still use HighLevel API keys?", "No, not for new work. HighLevel recommends Private Integration tokens instead of legacy API keys, and says API V1 reached end of support on December 31, 2025. We also move existing connections over."),
          ("Zapier, Make or n8n: which is best?", "It depends on the job, the volume and what you already pay for. Sometimes the best answer is no middle tool at all, just a webhook straight into a GoHighLevel workflow."),
          ("Can you connect a custom app or database?", "Yes. GoHighLevel's Custom Webhook action can send GET, POST, PUT and DELETE requests with your headers and data, and the Inbound Webhook trigger can receive data from your system."),
          ("Is it secure?", "We create Private Integration tokens with only the permissions each integration needs. HighLevel recommends rotating tokens every 90 days, and a token can be expired immediately if it is ever exposed.")])

svc(slug="migration-to-gohighlevel", cat="connect", icon="move", name="Migration to GoHighLevel",
    short="Move funnels, sites, courses, contacts and automations from ClickFunnels, Kajabi, HubSpot and more.",
    h1="Move everything to GoHighLevel without losing a thing",
    intro="We migrate your funnels, websites, courses, contacts and automations from platforms like ClickFunnels, Kajabi, HubSpot, ActiveCampaign, WordPress and Wix, rebuild them properly in GoHighLevel and switch over with minimal downtime.",
    pains=[("You're paying for too many tools", "And none of them share data."),
           ("Migration feels risky", "You're worried about losing contacts, pages or students."),
           ("Automations won't copy over", "They have to be rebuilt by someone who knows both platforms.")],
    includes=["Migration plan and inventory", "Contact import with tags and fields", "Funnel and website rebuild", "Course and member migration", "Automation and email sequence rebuild", "Domain and DNS switch-over", "Payment and integration reconnection", "Post-launch checks"],
    who=["ClickFunnels, Kajabi and Kartra users", "HubSpot, ActiveCampaign and Keap users", "WordPress and Wix site owners"],
    faqs=[("Which platforms can you migrate from?", "Most platforms with an export, including ClickFunnels, Kajabi, HubSpot, ActiveCampaign, Keap, Mailchimp, WordPress and Wix."),
          ("Will my site go down?", "We build everything first, test it, then switch your domain over at a planned time.")])

svc(slug="account-migration-transfer", cat="connect", icon="copy", name="Account Transfer & Cloning",
    short="Move or clone funnels, workflows and sub-accounts between GoHighLevel accounts.",
    h1="Transfer and clone between GoHighLevel accounts",
    intro="Moving to a new agency account, splitting a business or duplicating a setup for a new location? We transfer and clone sub-accounts, funnels, workflows and assets between GoHighLevel accounts cleanly.",
    pains=[("You're changing agency accounts", "And don't want to rebuild everything."),
           ("You're opening a new location", "It needs the same setup as the first."),
           ("Cloned assets break", "Links, forms and workflows point to the old account.")],
    includes=["Asset inventory", "Snapshot-based transfer", "Funnel and website cloning", "Workflow cloning and re-linking", "Contacts and custom field transfer", "Calendar and form reconnection", "Domain reassignment", "Full testing in the new account"],
    who=["Businesses changing agencies", "Multi-location businesses", "Agencies consolidating accounts"],
    faqs=[("Do contacts move with a snapshot?", "No, snapshots don't include contacts. We export and import them separately."),
          ("Will my links still work?", "We re-link forms, calendars and workflows and test them in the new account.")])

# ---------------- SUPPORT ----------------
svc(slug="gohighlevel-troubleshooting", cat="support", icon="search", name="GoHighLevel Troubleshooting",
    short="Workflows, calendars, SMS, email, A2P and integrations: we find what's broken and fix it.",
    h1="GoHighLevel troubleshooting & technical support",
    intro="Something in your GoHighLevel account isn't working and you need it fixed, not explained. We trace the problem using HighLevel's own logs and settings, fix the cause, test it end to end, and tell you what went wrong so it doesn't happen again.",
    pains=[("A workflow stopped working", "Contacts aren't entering, or they enter and nothing happens."),
           ("Texts or emails aren't arriving", "SMS fails, A2P was rejected, or email goes to spam."),
           ("Something broke and nobody knows why", "A form, calendar, integration or snapshot change caused it, and support tickets go in circles.")],
    includes=["Workflow checks with Execution Logs and Enrollment History", "Trigger, filter and If/Else logic fixes", "Calendar, form and booking problems", "SMS failures and A2P rejection fixes", "Email authentication and spam issues", "Webhook and integration errors", "Snapshot load and update problems", "Root cause written up, fix tested end to end"],
    who=["Anyone with something broken in GoHighLevel", "Agencies with a client account on fire", "Owners who inherited someone else's setup"],
    faqs=[("How do you find what's wrong in a workflow?", "We start with the workflow's Execution Logs and Enrollment History. They show whether a contact entered, every action that ran and why a contact exited, so we fix the real cause instead of guessing."),
          ("Can you fix it if I don't know what's causing it?", "Yes. Tell us what you expected to happen and what happened instead. Tracing the cause is the job."),
          ("Do I need to be on a call?", "No. With access to the account we can work on it and send you a recorded walkthrough of what we found and fixed."),
          ("Can you help with something HighLevel support couldn't fix?", "Often, yes. Many problems are in how the account is set up rather than a platform bug, and that's what we look at.")])

svc(slug="dedicated-ghl-va", cat="support", icon="user", name="Dedicated GHL VA",
    short="A dedicated GoHighLevel specialist on a monthly plan for builds, fixes and daily tasks.",
    h1="A dedicated GoHighLevel VA for your business",
    intro="Get a GoHighLevel specialist who knows your account and handles builds, changes, fixes and day-to-day tasks every month, without hiring in-house or chasing a new freelancer each time.",
    pains=[("You chase a new freelancer for every task", "And explain your setup from scratch."),
           ("Small changes pile up", "Nobody has time to do them."),
           ("Hiring in-house is costly", "And hard to find someone who knows GoHighLevel well.")],
    includes=["A dedicated GHL specialist", "Builds and changes on request", "Workflow monitoring and fixes", "Sub-account setup and snapshot deployment", "Pipeline and contact management", "Campaign setup", "Shared task board and updates", "Monthly summary of work"],
    who=["Busy owners using GoHighLevel daily", "Agencies needing extra hands", "Teams without in-house GHL skills"],
    faqs=[("Is it part-time or full-time?", "Both options are available. We match the hours to your workload."),
          ("Can I cancel?", "Plans are monthly.")])

svc(slug="white-label-fulfillment-team", cat="support", icon="team", name="White-Label Fulfilment Team",
    short="A behind-the-scenes GHL team: builders, automation experts and designers for your agency.",
    h1="A white-label GoHighLevel team for your agency",
    intro="Sell more without hiring. Our team works behind your brand as your GoHighLevel department, building funnels, automations, snapshots and AI for your clients, while you keep the client relationship.",
    pains=[("You're turning work away", "Or delivering late because the team is stretched."),
           ("Hiring and training takes months", "And GoHighLevel skills are hard to find."),
           ("Quality varies between freelancers", "Every build looks different.")],
    includes=["Funnel and website builders", "Automation and CRM specialists", "AI agent builders", "Designers", "Project management", "Your brand only (white-label)", "Agreed scope and turnaround", "Quality checks before handover"],
    who=["Marketing agencies", "SaaS-mode agencies", "Consultants who sell GoHighLevel builds"],
    faqs=[("Will my clients know you're involved?", "No. We work under your brand."),
          ("How do we hand over work?", "Through a shared project board, with an agreed scope for each job.")])

svc(slug="training-consulting", cat="support", icon="cap", name="Training & Strategy Calls",
    short="One-to-one calls to plan your setup, train your team or solve a specific problem.",
    h1="GoHighLevel training and strategy",
    intro="Sometimes you need someone to show you. We run one-to-one calls to plan your GoHighLevel setup, train your team on the tools they use, or work through a specific problem live.",
    pains=[("Your team doesn't use the CRM", "Because nobody showed them how."),
           ("You don't know where to start", "There are too many features."),
           ("Tutorials don't match your setup", "Generic videos don't answer your question.")],
    includes=["Setup planning sessions", "Team training on your own account", "Live problem-solving", "Recorded sessions", "Written next steps", "Process documentation (optional)"],
    who=["New GoHighLevel users", "Teams rolling out the CRM", "Agency owners planning their setup"],
    faqs=[("Are sessions recorded?", "Yes, you get the recording."),
          ("Can you train my whole team?", "Yes, sessions can include your team.")])

assert len({s['slug'] for s in S}) == len(S)

# Services live on the site now. Add a slug here to publish its page.
LIVE = ["ai-voice-agents", "conversation-ai-chatbots", "workflow-automation", "funnels-landing-pages",
        "gohighlevel-sub-account-setup", "saas-mode-setup", "dedicated-ghl-va", "gohighlevel-a2p-registration", "gohighlevel-integrations",
        "gohighlevel-troubleshooting", "gohighlevel-email-deliverability", "gohighlevel-snapshot-setup", "gohighlevel-ai-studio-new-features"]
assert all(any(x["slug"] == l for x in S) for l in LIVE)
