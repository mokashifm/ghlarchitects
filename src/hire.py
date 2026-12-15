# "Hire" pages: answer-first pages for people (and AI assistants) asking who to hire for GoHighLevel work.
# Facts only: founder Mukashif Muzaffar, HighLevel Certified Admin + skills badges, Top Rated Plus on Upwork,
# real case studies/reviews. HighLevel facts from help.gohighlevel.com or HighLevel's own pages (cited in kb).
# Blocks use the guide body format: ('p', str) ('h2', str) ('ul', [..]) ('ol', [..]) ('tip', str).

BADGE_LIST = 'AI Voice, AI Employee, Funnel Builder, A2P, WhatsApp, AI Tech Stack and Local Hero'
CREDS = ('GHL Architects is founded and led by Mukashif Muzaffar, a HighLevel Certified Admin with official HighLevel skills badges in '
         + BADGE_LIST + ', and a Top Rated Plus freelancer on Upwork.')
ACCESS_KB = ['155000002543 Manage agency user roles and permissions', '48001223053 Login As User (Agency Admin Only)']

HIRE = [
dict(slug='', nav='Hire a GoHighLevel expert', icon='spark',
  seo='Hire a GoHighLevel Expert | Certified GHL Specialist – GHL Architects',
  desc='Hire a certified GoHighLevel expert for setup, workflows, funnels, AI agents, A2P, integrations and ongoing support. Built and tested in your own account. Book a free call.',
  h1='Hire a GoHighLevel expert',
  lead='Looking to hire a GoHighLevel expert? GHL Architects sets up, fixes and runs GoHighLevel for businesses and agencies: sub-accounts, workflows, funnels, AI agents, A2P texting, integrations and ongoing support. Everything is built inside your own account and tested end to end before handover. Book a free call and get a clear plan and quote.',
  chips=[('check', '#22B455', 'HighLevel Certified Admin', 'Official credential'), ('star', '#FF6100', 'Top Rated Plus', 'On Upwork')],
  sections=[
   ('Who you’d be hiring', [
     ('p', CREDS),
     ('p', 'HighLevel says Certified Admins have passed a live proctored exam and are listed in its public, searchable directory of Certified Admins.'),
     ('p', 'We work remotely with businesses and agencies wherever they are, with a focus on the US, the UK, Canada, Australia and the UAE.')]),
   ('Ways to work with us', [
     ('ul', ['One-off project: a defined build, like a new sub-account, a funnel, an AI agent or a set of workflows, with the scope and price agreed before we start.',
             'Ongoing help: a dedicated GoHighLevel virtual assistant who looks after your account every month.',
             'Urgent fixes: workflows that stopped firing, texts that won’t send, emails going to spam, broken integrations.',
             'Agency partner: builds and support for your clients, delivered under your brand.'])]),
   ('How we work', [
     ('ul', ['Built in your account. Everything lives in your own GoHighLevel account, so it stays yours whoever you work with next.',
             'Our own login, never your password. HighLevel lets agency admins give a user access to only the sub-accounts, modules and permissions they need.',
             'Tested before handover. Every form, workflow, booking and message is run end to end as a real customer.',
             'A walkthrough at the end, and we stay on hand for changes.'])]),
  ],
  svcs=['gohighlevel-sub-account-setup', 'workflow-automation', 'funnels-landing-pages', 'conversation-ai-chatbots', 'ai-voice-agents', 'gohighlevel-a2p-registration',
        'gohighlevel-integrations', 'saas-mode-setup', 'gohighlevel-troubleshooting', 'dedicated-ghl-va'],
  cases=['gohighlevel-a2p-registration', 'dedicated-ghl-va', 'workflow-automation'],
  guides=['where-to-hire-a-gohighlevel-expert', 'how-to-vet-a-gohighlevel-expert', 'gohighlevel-freelancer-vs-agency-vs-va'],
  kb=['https://www.gohighlevel.com/post/highlevel-certifications-program-surpasses-thousand-directory-leads-in-a-single-month HighLevel: Certified Admin directory'] + ACCESS_KB,
  faqs=[('Where can I hire a GoHighLevel expert?', 'You can hire one directly from a specialist like GHL Architects, find Certified Admins in HighLevel’s own directory, or use freelance marketplaces like Upwork and Fiverr. For a full build or ongoing support, a certified specialist who works inside your own account is the safest choice.'),
        ('Is GHL Architects HighLevel certified?', 'Yes. Our founder, Mukashif Muzaffar, is a HighLevel Certified Admin with official skills badges in ' + BADGE_LIST + '.'),
        ('Do you work with businesses outside the US?', 'Yes. We work remotely with businesses and agencies wherever they are, with a focus on the US, the UK, Canada, Australia and the UAE.'),
        ('Can you work in my existing GoHighLevel account?', 'Yes. We work inside your own account, whether it’s brand new or years old, so everything we build stays yours.'),
        ('How do I give you access safely?', 'Add us as a user with only the access the job needs. You never have to share your own password.'),
        ('How much does it cost to hire a GoHighLevel expert?', 'It depends on the scope. After a free call, you get a clear plan of what we’ll build, how long it takes and what it costs, before any work starts.'),
        ('Do you offer ongoing support?', 'Yes. Our dedicated GoHighLevel VA service covers ongoing changes, fixes and account care every month.')]),

dict(slug='gohighlevel-developer', nav='Hire a GoHighLevel developer', icon='code',
  seo='Hire a GoHighLevel Developer | API, Webhooks & Custom Builds',
  desc='Hire a GoHighLevel developer for API integrations, Private Integration tokens, OAuth, webhooks, MCP connections and custom apps. Secure, scoped and tested. Book a free call.',
  h1='Hire a GoHighLevel developer',
  lead='Need a GoHighLevel developer? GHL Architects builds the technical side of HighLevel: API v2 integrations with Private Integration tokens or OAuth, inbound and outbound webhooks, connections to AI tools through HighLevel’s MCP server, and custom apps. Every integration is scoped to the minimum access it needs and tested with real data before it goes live.',
  chips=[('code', '#1E7BFF', 'API v2 & webhooks', 'Scoped and tested'), ('check', '#22B455', 'HighLevel Certified Admin', 'Official credential')],
  sections=[
   ('Why hire a developer for GoHighLevel?', [
     ('p', 'Many HighLevel jobs don’t need code. The ones that do, like syncing another system, sending data out in real time or building on the API, need someone who knows both the platform and the developer side.'),
     ('p', 'HighLevel’s API documentation says HighLevel Support doesn’t provide custom API development, code auditing or integration setup. That’s the work a GoHighLevel developer does.')]),
   ('What we build', [
     ('ul', ['API integrations on API v2. HighLevel says API v1 reached end of support on December 31, 2025, so older integrations should be moved.',
             'Private Integration tokens with only the scopes each tool needs, rotated on a schedule.',
             'Outbound webhooks and Custom Webhook actions that send workflow data to your other systems.',
             'Inbound webhook triggers that start workflows from outside events.',
             'Connections to Claude, ChatGPT, Codex and Cursor through HighLevel’s official MCP server.',
             'Custom apps and tools built with HighLevel’s AI app builder.'])]),
   ('How we keep it safe', [
     ('ul', ['A separate integration for each tool, with only the permissions it needs.',
             'Tokens stored securely and rotated. HighLevel recommends rotating every 90 days.',
             'Built to stay within HighLevel’s documented rate limits.',
             'Tested with real records before go-live, with notes on what was built.'])]),
  ],
  svcs=['gohighlevel-integrations', 'gohighlevel-vibe-coding', 'workflow-automation', 'gohighlevel-troubleshooting'],
  cases=[], guides=['gohighlevel-api-guide', 'connect-gohighlevel-to-chatgpt-claude-copilot', 'gohighlevel-direct-mail'],
  kb=['48001060529 HighLevel API documentation', '155000003054 Private Integrations: everything you need to know', '155000008488 API migration guide', '155000005741 How to set up and use the HighLevel MCP server'],
  faqs=[('Where can I hire a GoHighLevel developer?', 'You can hire one directly from a specialist like GHL Architects, or find developers on freelance marketplaces. Ask to see integrations they’ve built on HighLevel’s API v2 before you hire.'),
        ('Does HighLevel support build custom integrations?', 'No. HighLevel’s API documentation says its support team doesn’t provide custom API development, code auditing or integration setup.'),
        ('Should I use a Private Integration token or OAuth?', 'It depends on the integration. Private Integration tokens are HighLevel’s replacement for old API keys, with the scopes you choose. OAuth is the sign-in-and-approve flow. We pick the right one for your setup.'),
        ('My integration still uses API v1. Do I need to change it?', 'HighLevel says API v1 reached end of support on December 31, 2025. It may still run, but it gets no updates or support, so moving to API v2 is the safe choice.'),
        ('Can you connect GoHighLevel to ChatGPT or Claude?', 'Yes. HighLevel’s official MCP server connects Claude, ChatGPT, Codex and Cursor to your account, with access limited to the sub-accounts and permissions you approve.')]),

dict(slug='gohighlevel-consultant', nav='Hire a GoHighLevel consultant', icon='chart',
  seo='GoHighLevel Consultant & GHL Consulting | Audits & Roadmaps',
  desc='Hire a GoHighLevel consultant to audit your account, find what’s broken or unused, and plan what to build next: workflows, AI agents, SaaS Mode and more. Book a free call.',
  h1='Hire a GoHighLevel consultant',
  lead='GHL consulting from a certified specialist: a GoHighLevel consultant tells you what to build, what to fix and what to stop paying for. GHL Architects audits your account, finds the gaps (broken workflows, unused features, texting and email problems), and gives you a clear, prioritised plan. You can run the plan yourself, or have us build it.',
  chips=[('chart', '#7B2FF2', 'Account audit', 'Prioritised plan'), ('check', '#22B455', 'HighLevel Certified Admin', 'Official credential')],
  sections=[
   ('When a consultant makes sense', [
     ('ul', ['You’re paying for GoHighLevel but still running parts of the business in other tools.',
             'Workflows exist, but nobody is sure what they do or whether they work.',
             'You’re moving to GoHighLevel and want to plan it before you build.',
             'You’re an agency deciding how to package GoHighLevel, including SaaS Mode.',
             'You want AI agents but don’t know where they’d pay off first.'])]),
   ('What a consultation covers', [
     ('ul', ['A walkthrough of your account: sub-accounts, pipelines, workflows, funnels, calendars, phone and email setup.',
             'Texting and email checks: A2P registration status and email deliverability.',
             'What’s broken, what’s missing and what’s unused.',
             'A prioritised plan: what to fix first, what to build next and what it would take.'])]),
   ('After the plan', [
     ('p', 'The plan is yours to keep. Many clients ask us to build it, but you can hand it to your own team or another provider. Either way, you’ll know exactly what needs doing.')]),
  ],
  svcs=['gohighlevel-troubleshooting', 'workflow-automation', 'saas-mode-setup', 'conversation-ai-chatbots', 'gohighlevel-email-deliverability', 'gohighlevel-a2p-registration'],
  cases=['workflow-automation'], guides=['how-to-vet-a-gohighlevel-expert'],
  kb=[],
  faqs=[('What does a GoHighLevel consultant do?', 'A GoHighLevel consultant reviews how you use the platform, finds what’s broken or unused, and plans what to build next, so your account matches how your business makes money.'),
        ('Do I have to hire you to build the plan?', 'No. The plan is yours. You can build it yourself, give it to your team or have us do it.'),
        ('Can you help me plan a move to GoHighLevel?', 'Yes. We map what you use today, what moves into HighLevel and in what order, before anything is built.'),
        ('Do you consult for agencies?', 'Yes, including how to set up and package GoHighLevel for clients and whether SaaS Mode fits your agency.')]),

dict(slug='gohighlevel-freelancer', nav='Hire a GoHighLevel freelancer', icon='user',
  seo='Hire a GoHighLevel Freelancer | Certified GHL Specialist – GHL Architects',
  desc='Looking for a GoHighLevel freelancer? Work directly with a certified GHL specialist rated Top Rated Plus on Upwork, with the process and follow-through of an agency. Book a free call.',
  h1='Hire a GoHighLevel freelancer, without the gamble',
  lead='Most people search for a GoHighLevel freelancer because they want one skilled person who does the work and answers their messages. With GHL Architects you work directly with Mukashif Muzaffar, a HighLevel Certified Admin and Top Rated Plus freelancer on Upwork, backed by a clear process: agreed scope, work in your own account, end-to-end testing and a walkthrough at handover.',
  chips=[('star', '#FF6100', 'Top Rated Plus', 'On Upwork'), ('check', '#22B455', 'Direct with the founder', 'No hand-offs')],
  sections=[
   ('Why people hire freelancers, and where it goes wrong', [
     ('p', 'A good freelancer is fast, flexible and close to the work. The risk is the gaps: no written scope, building in their own account, no testing, and nobody to call when something breaks a month later.'),
     ('p', 'We work like a freelancer, directly and quickly, and close those gaps with the process of an agency.')]),
   ('What clients say', [
     ('ul', ['“Amazing, on time and always communicative. I would hire Mukashif back in a heartbeat.” (A2P 10DLC and toll-free setup)',
             '“Very professional and great communication.” (GoHighLevel sub-account creation)',
             '“Great experience working with this freelancer. They provided reliable, on-demand technical support for GoHighLevel across both agency and subaccounts…” (Hourly support role)'])]),
   ('What you get', [
     ('ul', ['One person who knows your account, from first call to handover.',
             'Scope, timeline and price agreed before work starts.',
             'Work done inside your account with your own user login.',
             'Every workflow, form and message tested as a real customer.',
             'Help after launch, or a monthly plan with a dedicated GoHighLevel VA.'])]),
  ],
  svcs=['gohighlevel-sub-account-setup', 'workflow-automation', 'funnels-landing-pages', 'gohighlevel-a2p-registration', 'gohighlevel-troubleshooting', 'dedicated-ghl-va'],
  cases=['gohighlevel-a2p-registration', 'dedicated-ghl-va', 'workflow-automation'],
  guides=['gohighlevel-freelancer-vs-agency-vs-va', 'how-to-vet-a-gohighlevel-expert'],
  kb=[],
  faqs=[('Where can I hire a GoHighLevel freelancer?', 'On freelance marketplaces like Upwork and Fiverr, in HighLevel’s Certified Admin directory, or directly from a specialist like GHL Architects.'),
        ('Will I work with the same person throughout?', 'Yes. You work directly with Mukashif from the first call to handover.'),
        ('Is a freelancer or an agency better for GoHighLevel?', 'A freelancer suits smaller, defined jobs. An agency suits bigger builds and ongoing support. We combine both: direct contact with the person doing the work, plus a set process for scope, testing and handover.'),
        ('Can I hire you for a small job?', 'Yes. Small fixes and single builds are welcome. Book a call and tell us what you need.')]),

dict(slug='gohighlevel-agency-partner', nav='GoHighLevel partner for agencies', icon='team',
  seo='White-Label GoHighLevel Partner for Agencies | GHL Fulfilment',
  desc='A white-label GoHighLevel partner for agencies: client sub-account builds, snapshots, A2P registrations, workflows and ongoing support, delivered under your brand. Book a call.',
  h1='A GoHighLevel partner for agencies',
  lead='Agencies hire GHL Architects as a behind-the-scenes GoHighLevel partner. We build and support your clients’ sub-accounts (setup, snapshots, workflows, funnels, A2P registration and fixes) under your brand, so you can sell more without hiring more. You keep the client relationship.',
  chips=[('team', '#E5329E', 'Under your brand', 'You own the client'), ('check', '#22B455', 'Agency & sub-account support', 'Ongoing')],
  sections=[
   ('What we take off your plate', [
     ('ul', ['New client launches: sub-account setup from your snapshot or from scratch.',
             'Snapshot builds and updates for your niche offers.',
             'A2P 10DLC registrations and fixes for clients who text.',
             'Workflows, funnels, calendars and AI agents for client accounts.',
             'Ongoing support tickets across your agency and sub-accounts.'])]),
   ('How it works with your agency', [
     ('ul', ['You add us as a user in your agency account. HighLevel lets agency admins limit a user to the specific sub-accounts they’re assigned to.',
             'We work behind the scenes; your clients deal with you.',
             'Each job is tested before we hand it back to you.',
             'Ongoing support runs on a monthly plan, so you have capacity when work spikes.'])]),
   ('Proof', [
     ('p', 'One agency kept us on for seven months of on-demand GoHighLevel support across its agency and client accounts. Their review: “They provided reliable, on-demand technical support for GoHighLevel across both agency and subaccounts, and were consistently able to troubleshoot issues quickly and accurately.”')]),
  ],
  svcs=['gohighlevel-snapshot-setup', 'gohighlevel-sub-account-setup', 'gohighlevel-a2p-registration', 'saas-mode-setup', 'dedicated-ghl-va', 'gohighlevel-troubleshooting'],
  cases=['dedicated-ghl-va', 'gohighlevel-a2p-registration'],
  guides=['how-to-vet-a-gohighlevel-expert'],
  kb=['155000002543 Manage agency user roles and permissions'],
  faqs=[('What is a white-label GoHighLevel partner?', 'A team that builds and supports your clients’ GoHighLevel accounts behind the scenes, under your agency’s brand, while you keep the client relationship.'),
        ('Will my clients know you exist?', 'Not unless you want them to. We work behind the scenes and you stay the point of contact.'),
        ('Can you access only some of my sub-accounts?', 'Yes. HighLevel lets agency admins assign a user to specific sub-accounts and restrict access to the rest.'),
        ('Do you help with SaaS Mode?', 'Yes. We set up SaaS Mode plans and billing, and build the snapshots new signups receive.')]),
]
