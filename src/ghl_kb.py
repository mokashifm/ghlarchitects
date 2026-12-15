# GoHighLevel-specific setup details per service, researched from help.gohighlevel.com (Dec 2026).
# feat: (feature, where in HighLevel, what we do)   docs: (title, official HighLevel help article)
H = 'https://help.gohighlevel.com/support/solutions/articles/'

GHL = {
'gohighlevel-sub-account-setup': {
 'feat': [
  ('Business Profile', 'Settings → Business Profile', 'Logo, friendly and legal business name, business email and phone, branded domain, website and niche, with the address matching your EIN listing and the timezone HighLevel uses to time automated messages.'),
  ('Dedicated email domain', 'Settings → Email Services → Dedicated Domain and IP', 'We add a sending subdomain, set up the DNS records and verify it. HighLevel says a dedicated domain gives better inbox placement and a stronger sender reputation.'),
  ('Phone number and A2P 10DLC', 'Settings → Phone System → Trust Center', 'We add your number and complete A2P Brand and Campaign registration, which is required to text US recipients from 10-digit local numbers.'),
  ('Domains for sites and funnels', 'Settings → Domains & URL Redirects', 'We connect your root domain or subdomain and link it to the right funnel or website, with default and 404 pages set.'),
  ('Calendars and pipelines', 'Calendars · Opportunities → Pipelines', 'Booking calendars with your availability and reminders, connected to Google, Outlook or iCloud to prevent double bookings, plus a sales pipeline with your stages.'),
  ('Snapshots', 'Sub-Accounts → Manage Client → Actions → Load Snapshot', 'We load your snapshot, pick only the assets you need, and choose Override or Skip for every conflict before anything is replaced.'),
  ('Users and permissions', 'Settings → Users → Roles & Permissions', 'Admin or User roles, permissions per user, and “Only Assigned Data” so each team member sees only their own records.'),
 ],
 'docs': [
  ('Business Profile settings', H+'48000982605-business-profile-settings'),
  ('Getting started: email, phone and SMS', H+'155000005058-getting-started-setup-email-phone-and-sms'),
  ('A2P Brand registration for 10DLC', H+'155000008140-registering-your-a2p-brand'),
  ('Connect a root domain or subdomain', H+'48001153720-how-to-set-up-root-domain-subdomain-for-funnels-websites'),
  ('Set up pipelines and opportunities', H+'155000005062-getting-started-setup-pipelines-and-opportunities'),
  ('Load a snapshot into an existing sub-account', H+'48000982582-load-snapshots-into-existing-sub-account'),
  ('Sub-account user roles and permissions', H+'155000002544-sub-account-user-roles-permissions-and-assigned-data'),
  ('Sub-account LaunchPad', H+'155000005436-subaccount-launchpad'),
 ]},
'workflow-automation': {
 'feat': [
  ('Triggers', 'Automation → Workflows → Add Trigger', 'Form Submitted, Customer Replied, Appointment Status, Opportunity Status Changed, Order Submitted, Inbound Webhook, Scheduler and more.'),
  ('If/Else branches', 'Workflow action: If/Else', 'Route each contact by tags, appointment data, email opens or custom fields, including Dynamic Custom Values from earlier steps.'),
  ('Goal Events', 'Workflow action: Goal Event', 'When a contact clicks, pays, books or replies, they jump straight to the right step instead of getting messages that no longer apply.'),
  ('Split testing', 'Workflow action: Split', 'Send contacts down up to 5 paths by percentage to test messages, and compare entries and goal conversions in the stats.'),
  ('Opportunity automation', 'Opportunity triggers and actions', 'Create and move opportunities automatically, so your pipeline stays accurate without manual updates.'),
  ('Handoffs between workflows', 'Add to Workflow · Go To', 'Move contacts from one workflow to the next and keep the trigger data, so follow-up, reminders and onboarding stay connected.'),
 ],
 'docs': [
  ('Getting started with workflows', H+'155000002288-getting-started-with-workflows'),
  ('Full list of workflow triggers', H+'155000002292-a-list-of-workflow-triggers'),
  ('Full list of workflow actions', H+'155000002294-what-are-workflow-actions-complete-list-'),
  ('If/Else workflow action', H+'155000002471-workflow-action-if-else'),
  ('Goal Event workflow action', H+'155000003328-workflow-action-goal-event'),
  ('Split workflow action', H+'155000003304-workflow-action-split'),
  ('Automating opportunities', H+'155000002048-automating-opportunities'),
  ('Add to Workflow action', H+'155000002554-action-add-to-workflow-workflow-action-add-to-workflow'),
 ]},
'funnels-landing-pages': {
 'feat': [
  ('Funnel builder', 'Sites → Funnels', 'Opt-in, booking, sales and checkout steps built in order around one visitor journey, with forms and surveys added inside the builder.'),
  ('Order forms', '1-step or 2-step order forms', 'One-time and recurring products sold on 1-step and 2-step order forms in Funnels version 2.'),
  ('One-click upsells', 'Order Upsell in V2 forms', 'Post-purchase offers that reuse the buyer’s original payment, so they accept with one click. We keep upsell steps on the same domain, as HighLevel recommends.'),
  ('Payments', 'Stripe, Authorize.net, NMI, PayPal, Square', 'Checkout through the payment provider you already use, or a custom provider from the Marketplace.'),
  ('Custom domain', 'Settings → Domains & URL Redirects', 'Your funnel on your own domain. If you use Cloudflare, we set the HighLevel record to DNS only, not Proxied, as HighLevel requires.'),
  ('Split testing', 'Funnel step → Create Variation', 'Control vs. variation pages with a traffic split and stats for each. Available on all HighLevel plans.'),
  ('Post-purchase automation', 'Order Submitted trigger', 'Confirmation, access and fulfilment run automatically for every purchase, including bumps and upsells, with Allow Multiple turned on.'),
 ],
 'docs': [
  ('How to launch a HighLevel funnel', H+'155000005057-how-top-launch-a-highlevel-funnel'),
  ('Add a one-step order form', H+'155000007238-how-to-add-a-one%E2%80%91step-order-form-to-a-funnel'),
  ('Order Upsell in forms', H+'155000006914-how-to-use-order-upsell-in-forms'),
  ('Selling products on order forms', H+'155000000559-selling-products-on-order-forms-with-available-payment-providers'),
  ('Split testing in funnels', H+'48001230918-split-testing-in-funnels'),
  ('Connect a domain to funnels and websites', H+'48001153720-how-to-set-up-root-domain-subdomain-for-funnels-websites'),
  ('Order Submitted workflow trigger', H+'155000003535-workflow-trigger-order-submitted'),
  ('Set up products and start selling', H+'155000005071-getting-started-create-sell-products'),
 ]},
'ai-voice-agents': {
 'feat': [
  ('Agent builder', 'AI Agents → Voice AI', 'Built from the Marketplace, the custom agent builder or the flow-based builder, with a welcome message for inbound and outbound calls.'),
  ('Knowledge Base', 'AI Agents → Knowledge Base', 'Your services, prices, FAQs and policies from your website, FAQs and files, so the agent answers with your real information.'),
  ('Appointment booking', 'Voice AI action: Appointment Booking', 'The agent books appointments on your calendar during the call.'),
  ('Transfers', 'Call Transfer · Agent Transfer', 'Urgent callers go to a person, and callers can move between specialised AI agents (sales, support, booking) without starting over.'),
  ('After-call actions', 'Send SMS · Update field · Trigger workflow', 'Texts, contact updates, tags and workflows run from the call, so nothing is lost.'),
  ('Deployment', 'Deploy → Answer calls directly or Use as backup', 'Answer every call, or only when your team misses it, on the numbers and hours you choose.'),
  ('Outbound calls', 'Workflow action: Voice AI Outbound Call', 'AI calls for lead follow-up, reminders and reactivation, placed from your workflows.'),
  ('Speech-to-speech models', 'Voice AI → agent → Model', 'Gemini 3.8 Live, GPT Realtime and GPT Live models hear and speak directly for faster, more natural calls.'),
  ('Voices and languages', 'Voice AI → agent → Voice', '340+ voices in 54+ languages, plus up to 10 custom ElevenLabs or cloned voices per agency.'),
 ],
 'docs': [
  ('Create, test and deploy a Voice AI agent', H+'155000004107-how-to-create-voice-ai-agents'),
  ('Voice AI agents overview', H+'155000003911-overview-of-voice-ai-agents'),
  ('Appointment booking in Voice AI', H+'155000005293-appointment-booking-in-voice-ai'),
  ('Inbound call routing explained', H+'155000007498-inbound-calls-ivr-ai-routing-call-flow-explained'),
  ('Voice AI outbound calling', H+'155000006598-voice-ai-outbound-calling'),
  ('Voice AI agent transfer', H+'155000007796-voice-ai-agent-transfer'),
  ('Testing Voice AI agents', H+'155000004108-testing-voice-ai-agents'),
  ('Knowledge Base for Voice AI', H+'155000005266-knowledge-base-integration-for-voice-ai-agents'),
 ]},
'conversation-ai-chatbots': {
 'feat': [
  ('Bot setup', 'AI Agents → Conversation AI → Create Bot', 'Guided setup for Q&A and booking bots, or a prompt-based or flow-builder bot for more complex conversations.'),
  ('Channels', 'SMS · Email · Facebook · Instagram · WhatsApp · Live Chat · Chat Widget', 'One bot answers on the channels your leads already use.'),
  ('Auto-Pilot or Suggestive mode', 'Bot settings', 'Auto-Pilot replies on its own. Suggestive mode creates reply suggestions for your team to review and send.'),
  ('Bot goals', 'Bot Goals tab', 'Collect contact details, ask qualifying questions, book appointments, trigger workflows and notify your team.'),
  ('Knowledge Base', 'AI Agents → Knowledge Base', 'Answers come from your approved business information, not guesses.'),
  ('Outbound campaigns', 'Contacts → AI Campaign', 'The AI starts SMS conversations with contacts you select and keeps talking when they reply, including booking appointments.'),
  ('Model choice', 'Settings → Labs → Conversations AI Provider Support', 'Run each agent on an OpenAI, Claude or Gemini model, with an optional secondary model that takes over if the primary is unavailable.'),
 ],
 'docs': [
  ('Create and set up a Conversation AI bot', H+'155000004401-setting-up-conversation-ai'),
  ('Guided form setup for Conversation AI', H+'155000005382-guided-form-based-setup-for-conversation-ai'),
  ('Appointment booking in Conversation AI', H+'155000000210-appointment-booking-in-conversation-ai'),
  ('Configure bot goals', H+'155000004095-how-to-configure-bot-goals-in-conversation-ai'),
  ('Conversation AI flow builder', H+'155000006515-conversation-ai-flow-builder'),
  ('AI-suggested actions in Suggestive mode', H+'155000009208-ai-suggested-actions-in-conversation-ai-suggestive-mode'),
  ('Conversation AI campaigns', H+'155000009401-how-to-create-and-manage-conversation-ai-campaigns'),
  ('Conversation AI in the mobile app', H+'155000002669-how-to-use-conversation-ai-in-the-mobile-app'),
 ]},
'saas-mode-setup': {
 'feat': [
  ('SaaS Configurator plans', 'Agency View → SaaS Configurator', 'Plans with monthly and annual pricing, features, add-ons and an upgrade path, built through the plan wizard.'),
  ('Payment connection', 'Agency View → Settings → Stripe (SaaS V1)', 'Stripe for SaaS V1, or a supported provider in your agency sub-account for SaaS V2, so subscriptions are charged correctly.'),
  ('Snapshot on signup', 'Plan → Features & Snapshot', 'A snapshot attached to each plan, so new sign-ups get pipelines, calendars and workflows set up automatically.'),
  ('Rebilling and markup', 'SaaS Configurator → plan rebilling', 'Phone, email and AI usage passed on to clients. Rebilling with markup needs HighLevel’s $497 plan.'),
  ('White-label domain', 'Settings → Company → Whitelabel', 'Your own login URL on a subdomain you control, for example app.yourdomain.com, plus a branded desktop app.'),
  ('Existing clients', 'Sub-Accounts → ⋯ → Switch To SaaS', 'Current sub-accounts moved onto the right SaaS plan, one by one or in bulk, with snapshot conflicts handled.'),
 ],
 'docs': [
  ('Getting started with the SaaS Configurator', H+'155000008015-getting-started-with-the-saas-configurator'),
  ('Rebilling, reselling and wallets explained', H+'155000002095-rebilling-reselling-and-wallets-explained'),
  ('HighLevel pricing, wallets and rebilling', H+'155000001156-highlevel-pricing-guide'),
  ('Convert existing sub-accounts to SaaS mode', H+'48001188055-convert-existing-sub-account-to-saas-mode-subscription-plan'),
  ('Bulk SaaS activation for sub-accounts', H+'155000005614-how-to-enable-saas-mode-for-multiple-sub-accounts-in-bulk'),
  ('White-label domain for the web app', H+'48000982207-how-to-set-up-a-whitelabel-domain-for-the-desktop-web-app'),
  ('White-label desktop app setup', H+'155000008099-white-label-desktop-app-setup-guide'),
  ('From zero to SaaS mode sales', H+'155000004185-guide-from-zero-to-saas-mode-sales-troubleshooting'),
 ]},
'dedicated-ghl-va': {
 'feat': [
  ('Safe access', 'Settings → Users → Roles & Permissions', 'Your VA is added as their own user with only the permissions they need, never your owner login.'),
  ('Pipeline upkeep', 'Opportunities → Bulk actions', 'Stages, owners and tags kept up to date, in cards or list view.'),
  ('Workflow care', 'Automation → Workflows', 'Workflows checked, fixed and updated when your offers, calendars or forms change.'),
  ('SMS compliance checks', 'Settings → Phone System → Trust Center', 'A2P Brand and Campaign status watched, with fixes handled before texting stops.'),
  ('New client setup', 'Sub-Accounts → Load Snapshot', 'New sub-accounts set up from your snapshot, with each conflict reviewed before launch.'),
  ('Calendars and team', 'Calendars · Settings → Users', 'Team availability, calendars and new users kept current.'),
 ],
 'docs': [
  ('Sub-account user roles and permissions', H+'155000002544-sub-account-user-roles-permissions-and-assigned-data'),
  ('Agency user roles and permissions', H+'155000002543-how-to-manage-agency-user-roles-and-permissions-in-highlevel'),
  ('Bulk actions in Opportunities', H+'155000005536-bulk-actions-for-opportunity-cards'),
  ('A2P 10DLC: getting started', H+'155000007411-getting-started-with-a2p-10dlc'),
  ('Manage A2P across sub-accounts', H+'155000009118-how-to-manage-a2p-registrations-across-sub-accounts-using-the-agency-trust-center'),
  ('Getting started with workflows', H+'155000002288-getting-started-with-workflows'),
  ('How to import and load snapshots', H+'155000007995-how-to-import-snapshots-in-highlevel'),
 ]},
'gohighlevel-a2p-registration': {
 'feat': [
  ('Trust Center', 'Settings → Phone System → Trust Center', 'Registration starts under A2P Messaging (SMS). Your Brand says who is sending, and your Campaign says what you send and how people agreed to receive it.'),
  ('Standard or Sole Proprietor Brand', 'Trust Center → A2P Messaging (SMS)', 'Standard Brands are for businesses with an EIN or other registration number and choose Low Volume or High Volume. Sole Proprietor is for one-person businesses with no Tax ID and uses a single number.'),
  ('Chat Widget or Manual Setup', 'Campaign registration', 'Chat Widget Setup is the default when HighLevel\'s chat widget collects SMS consent. Manual Setup covers your own website forms, paper forms, QR codes, kiosks or verbal consent.'),
  ('Opt-in and website', 'Your forms, Privacy Policy and Terms', 'An unchecked, SMS-only checkbox that people can skip, with message type, frequency, "message and data rates may apply" and STOP and HELP wording beside it.'),
  ('Review Application', 'Before you submit', 'HighLevel\'s AI Compliance Review flags problems before submission. We fix each one and run the review again until it passes.'),
  ('Required fixes', 'Trust Center → Brands & Campaigns → Campaigns', 'For a rejected campaign we open "View required fixes" on every reason, correct all of them, and resubmit or create a new campaign when a locked field must change.'),
  ('Numbers verified', 'Settings → Phone System → Phone Numbers', 'After approval, each number is linked to the campaign. We confirm it shows A2P Verified before you start sending.'),
 ],
 'docs': []},
'gohighlevel-integrations': {
 'feat': [
  ('Inbound Webhook trigger', 'Automation → Workflows → Add Trigger', 'Each trigger gets its own webhook URL that accepts POST, GET or PUT requests, so another app can start a workflow and pass in its data. If a URL ever leaks, we replace the trigger.'),
  ('Custom Webhook action', 'Workflow action: Custom Webhook', 'Sends GET, POST, PUT or DELETE requests to another system, with headers, authentication, query parameters and JSON or form data built from contact values.'),
  ('Webhook action', 'Workflow action: Webhook', 'A simpler outbound webhook that posts contact data to a URL, tested with Test Workflow before it goes live.'),
  ('Private Integrations', 'Settings → Private Integrations', 'A token for the HighLevel API with only the scopes the integration needs. HighLevel recommends these over legacy API keys, and API V1 reached end of support on December 31, 2025.'),
  ('Token rotation', 'Settings → Private Integrations', 'HighLevel recommends rotating tokens every 90 days. A scheduled rotation keeps the old and new token working for seven days, and a compromised token can be expired immediately.'),
  ('Zapier, Make and n8n', 'Connected with a Private Integration or webhook', 'Where a middle tool makes sense, we build the scenario and connect it with a scoped token or a webhook, and move any old API key connections across.'),
 ],
 'docs': []},
'gohighlevel-snapshot-setup': {
 'feat': [
  ('Create the snapshot', 'Agency View → Snapshots', 'Built from a clean source sub-account, choosing all assets or only the ones each client needs.'),
  ('Load into an existing sub-account', 'Sub-Accounts → Manage Client → Actions → Load Snapshot', 'We pick the assets to load and choose Override or Skip for every conflict before anything is replaced.'),
  ('New sub-account from a snapshot', 'When creating a sub-account', 'A new client account is created with the snapshot applied during setup.'),
  ('Share links', 'Snapshots → ⋯ → Share Snapshot', 'A permanent link for repeated imports, or a one-time link sent directly to another agency or buyer.'),
  ('Refresh and push updates', 'Refresh, then Push Updates', 'After changes, the snapshot is refreshed and selected updates are pushed to linked sub-accounts in your agency. Outside agencies import the updated snapshot.'),
 ],
 'docs': []},
'gohighlevel-email-deliverability': {
 'feat': [
  ('Dedicated sending domain', 'Settings → Email Services → Dedicated Domain and IP', 'We add a sending subdomain such as mail.yourdomain.com so email comes from your brand, not a shared domain.'),
  ('DNS records', 'Your domain provider', 'The records HighLevel generates, including SPF and DKIM, added at your DNS host until the domain shows as verified in HighLevel.'),
  ('DMARC', 'Your domain provider', 'A DMARC record so receiving servers know what to do when checks fail, with reports to monitor deliverability.'),
  ('From address alignment', 'Email templates, campaigns and workflows', 'Every From address uses the same domain as your sending domain. HighLevel warns that a mismatched From email can hurt deliverability.'),
  ('Default headers', 'Dedicated sending domain settings', 'A fallback From name and email so a campaign with a mismatched From address is still sent in a DMARC-compliant way.'),
  ('Test and warm up', 'Before larger sends', 'Test emails checked for SPF and DKIM passes, then a gradual warm-up of the new domain before emailing large lists.'),
 ],
 'docs': []},
'gohighlevel-troubleshooting': {
 'feat': [
  ('Execution Logs', 'Workflows → open workflow → Execution Logs → View Details', 'Every action that ran for a contact, when it ran and any error, so we can see exactly where a workflow failed.'),
  ('Enrollment History', 'Workflows → open workflow → Enrollment History', 'Whether a contact entered the workflow at all, and the status explaining why they exited or completed it.'),
  ('From a conversation', 'Conversations → message details → Workflow → Execution Details', 'When a message went out wrong, we jump straight to the workflow run that sent it.'),
  ('A2P rejections', 'Settings → Phone System → Trust Center', 'For rejected campaigns we work through "View required fixes" on every reason before resubmitting.'),
  ('Email authentication', 'Settings → Email Services', 'Sending domain verification, DNS records and From address alignment when emails go to spam.'),
  ('Webhooks and integrations', 'Workflow triggers and actions', 'Inbound Webhook and Custom Webhook steps checked for the right URL, method, headers and data.'),
 ],
 'docs': []},
'gohighlevel-vibe-coding': {
 'feat': [
  ('Describe It Instead', 'Memberships → Client App Builder', 'HighLevel\'s vibe coding mode. AI generates custom pages, layouts and navigation from a description, then we refine them by chat and visual edits.'),
  ('Web portals', 'Client App Builder → publishing controls', 'Published on app.clientclub.net or your own domain, with members, courses, communities, appointments and files from your Client Portal.'),
  ('Android apps', 'Client App Builder → mobile publishing', 'Your app name, 1024×1024 icon and splash screen go in, and a signed Android APK comes out, typically in 6 to 10 minutes.'),
  ('Custom Objects', 'Client App Builder chat', 'For data members submit or manage. AI proposes the fields and who can see which records, and we review every one.'),
  ('AI Studio sites', 'AI Studio in the sidebar', 'Websites, booking flows and multi-step surveys from a prompt, published on your domain.'),
  ('Connected to your CRM', 'Connect to CRM and calendar cards', 'Forms create contacts and trigger the AI Studio Form Submitted workflow trigger, and calendars take real bookings.'),
 ],
 'docs': []},

'gohighlevel-sms-marketing': {
 'feat': [
  ('Bulk SMS', 'Contacts → select contacts → Send SMS', 'One message to many contacts, sent all at once, at a scheduled time, or in Drip Mode. Message bodies can use snippets and custom values for personalisation.'),
  ('Drip Mode', 'Bulk SMS → Send in Drip Mode', 'Large sends go out in timed batches. You set the start date and batch quantity, and HighLevel processes send windows in your account time zone.'),
  ('Workflow SMS', 'Automation → Workflows', 'For messages triggered by an event, or multi-step follow-up. HighLevel recommends workflows over bulk sends for anything conditional.'),
  ('Text snippets', 'Marketing → Snippets', 'Reusable SMS templates so campaigns stay consistent and fast to send.'),
  ('Campaign results', 'Contacts → Smart Lists → Bulk Actions', 'Each campaign shows its status and progress so we can review it after every send.'),
 ],
 'docs': [
  ('Getting started: launch an SMS campaign', H+'155000005065-getting-started-launch-an-sms-campaign'),
  ('Sending bulk SMS via Contacts', H+'155000003859'),
  ('Drip Mode for bulk actions', H+'155000006472'),
  ('Guide to bulk SMS', H+'155000002100'),
 ]},
'gohighlevel-email-marketing': {
 'feat': [
  ('Email campaigns', 'Marketing → Email → Campaigns', 'Newsletters, promotions and announcements built in the HighLevel email builder, sent now or scheduled.'),
  ('A/B testing', 'Email Builder → A/B testing tab', 'Up to six variations of the subject line or the content. One test type per campaign; not available with batch or RSS scheduling.'),
  ('Email statistics', 'Marketing → Emails', 'Results across campaigns, workflows and bulk sends, so every campaign teaches the next one.'),
  ('Nurture sequences', 'Automation → Workflows', 'Welcome, nurture and re-engagement emails that send themselves based on what each contact does.'),
 ],
 'docs': [
  ('A/B testing in email campaigns', H+'155000006660-a-b-testing-in-email-campaigns'),
  ('Email statistics', H+'48001215386'),
  ('Email sending guide and best practices', H+'155000001021-email-sending-guide-email-best-practices-email-warm-up'),
 ]},
'gohighlevel-seo-services': {
 'feat': [
  ('SEO dashboard', 'Sites → SEO', 'Appears once the agency enables SEO reselling for the sub-account. Tabs for Site Projects, Local SEO and Settings, with an advanced toolkit for audits, keywords, rank tracking and backlinks.'),
  ('Blog SEO', 'Sites → Blogs → post → Continue → SEO Metadata', 'SEO title, post description, cover image and alt text for every post. HighLevel suggests a description of 100 to 250 characters.'),
  ('Local SEO', 'Sites → SEO → Local SEO', 'Google Maps ranking heatmaps for local businesses, so we can see where you rank street by street.'),
  ('Backlinks', 'SEO → backlink analysis', 'Backlink quality checks, new and lost link monitoring, toxic link disavow and competitor backlink research.'),
 ],
 'docs': [
  ('SEO: a guide to boosting your search rankings', H+'155000004723-seo-a-guide-to-boosting-your-search-rankings'),
  ('Add and edit SEO information for blog posts', H+'48001220287-how-to-add-and-edit-seo-information-for-blog-posts'),
  ('SEO meta data', H+'48000980312-seo-meta-data'),
 ]},
'gohighlevel-social-media-management': {
 'feat': [
  ('Social Planner', 'Marketing → Social Planner', 'One place to create, schedule and publish to Facebook, Instagram, LinkedIn, TikTok, YouTube, Pinterest, Google Business Profile, Threads and Bluesky.'),
  ('Connect accounts', 'Social Planner → Settings → Social Accounts → + Connect Social', 'Several brands, locations and platforms managed from the same planner.'),
  ('Per-platform posts', 'New post → customise per social', 'Different captions and media for each channel inside a single post.'),
  ('Bulk scheduling', 'Social Planner → Advanced CSV', 'A month of posts, stories, reels and shorts scheduled in one upload, with optional watermarks.'),
  ('Statistics', 'Marketing → Social Planner → Statistics', 'Posting volume, visibility and engagement across platforms. Available metrics vary by platform.'),
 ],
 'docs': [
  ('Getting started: set up Social Planner', H+'155000005063-getting-started-setup-social-planner'),
  ('Social Planner advanced analytics', H+'155000004101-social-planner-statistics'),
  ('Social Planner content guidelines', H+'48001210585-posting-content-image-video-and-text-guidelines'),
  ('Advanced CSV for bulk scheduling', H+'155000005542'),
 ]},
'gohighlevel-facebook-ads': {
 'feat': [
  ('Ad Manager', 'Marketing → Ad Manager', 'Activate Ad Manager, connect Facebook, choose the Meta ads account and Facebook Page, then build Lead Generation campaigns inside HighLevel.'),
  ('Facebook Lead Forms', 'Campaign → Ad → Facebook Lead Form', 'Pick an existing form or create one, and map every answer to the right HighLevel contact field.'),
  ('Lead follow-up', 'Workflow trigger: Facebook Lead Form Submitted', 'New leads get an instant text, email or call task the moment the form syncs.'),
  ('Conversions API', 'Workflow action: Meta Conversion API', 'Bookings, purchases and stage changes sent back to Meta, so it optimises for customers, not just form fills.'),
 ],
 'docs': [
  ('Set up Facebook and Instagram lead ads', H+'155000005064-getting-started-setup-facebook-and-instagram-lead-ads'),
  ('Create a Facebook Lead Form in Ad Manager', H+'155000002439-how-to-create-a-facebook-lead-form-in-ad-manager'),
  ('Send Meta conversion data from Ad Manager', H+'155000002478-how-to-send-meta-conversion-data-from-highlevel-ad-manager'),
  ('Facebook Conversions API in workflows', H+'48001185099'),
 ]},
'gohighlevel-tiktok-ads': {
 'feat': [
  ('Connect TikTok', 'Marketing → Ad Manager → Settings → TikTok → Ad Accounts', 'Connect Account, approve access, then select the Business Center and ad account. One active Business Center and ad account per sub-account.'),
  ('Lead campaigns', 'Ad Manager → Campaigns → Create Campaign → TikTok', 'Lead Generation is the supported objective, with Special Ad Categories for housing, employment or credit.'),
  ('Lead destinations', 'Ad Group → destination', 'Instant Forms (published in TikTok Ads Manager first) or Direct Messages that start a chat with your account.'),
  ('Run a post as an ad', 'Social Planner → post menu → Run as Ad', 'Turn an organic TikTok post that performs into a lead ad.'),
  ('CRM capture', 'TikTok Lead Ads integration + TikTok Form Submitted trigger', 'Form fields mapped into contacts, with follow-up starting automatically.'),
 ],
 'docs': [
  ('TikTok Ads: launch lead-gen campaigns in Ad Manager', H+'155000009244-tiktok-ads-launch-lead-gen-campaigns-in-ad-manager'),
  ('How to integrate TikTok Lead Ads', H+'48001223558-how-to-integrate-tiktok-lead-ads'),
  ('Connect TikTok in Social Planner', H+'48001227317-connect-tiktok-in-social-planner'),
 ]},
'gohighlevel-video-editing': {
 'feat': [
  ('Instagram Reels', 'Social Planner → new post → Reel', 'Reels created, saved as drafts and scheduled for supported Instagram Professional accounts.'),
  ('YouTube Videos and Shorts', 'Social Planner → YouTube', 'Up to 1 GB per upload, Shorts up to 3 minutes, with a vertical 9:16 ratio recommended for Shorts.'),
  ('TikTok publishing', 'Social Planner → TikTok', 'Videos created, scheduled and published to TikTok Personal or Business accounts.'),
  ('AI video clips', 'Creator Studio', 'Short AI clips from a prompt for quick promos, alongside the edits we make by hand.'),
 ],
 'docs': [
  ('Schedule YouTube Shorts and videos', H+'155000002838-schedule-your-youtube-shorts-and-videos-in-social-planner'),
  ('Instagram Reels publishing guide', H+'155000000441-instagram-reels-publishing-guide-for-the-social-planner'),
  ('Social Planner content guidelines', H+'48001210585-posting-content-image-video-and-text-guidelines'),
 ]},
'gohighlevel-graphic-design': {
 'feat': [
  ('Brand Boards', 'Marketing → Brand Boards', 'A Design Kit with your logos, brand colours and typography, so websites, emails and social graphics match.'),
  ('Media Library editor', 'Media Storage → image → Edit', 'Crop, rotate, flip, brightness and contrast without leaving HighLevel. Edited images are available in Social Planner, funnels and the email builder.'),
  ('Ask AI images', 'Content AI → Edit with Ask AI', 'Generate and edit images with prompts in multiple aspect ratios, then save them to the Media Library.'),
 ],
 'docs': [
  ('Create a Brand Board', H+'155000003136-how-to-create-a-brand-board-in-highlevel'),
  ('Edit your Brand Board Design Kit', H+'155000009304'),
  ('Built-in image editor', H+'155000006538-media-storage-built-in-image-editor'),
  ('Generate and edit images with Ask AI', H+'155000005764-how-to-generate-and-edit-images-using-ask-ai'),
 ]},
}

GHL['gohighlevel-ai-agents'] = dict(
  feat=[('Conversation AI', 'AI Agents → Conversation AI', 'Replies to SMS, website chat, Facebook, Instagram and WhatsApp, answers questions and books appointments.'),
        ('Voice AI', 'AI Agents → Voice AI', 'Answers inbound calls, books appointments, transfers callers and can make outbound calls from workflows.'),
        ('Managed Agents', 'AI Agents → Agent Studio → Managed Agents', 'Autonomous agents built from plain-language instructions, with triggers, CRM actions and connectors.'),
        ('Workflow AI Agent action', 'Automations → Workflows → Workflow AI → AI Agent', 'An AI step inside a workflow that can use tools and return text or structured output.'),
        ('Knowledge Base', 'AI Agents → Knowledge Base', 'Website crawler, FAQs, files and tables your agents answer from.'),
        ('Model choice', 'Settings → Labs → Conversations AI Provider Support', 'Pick OpenAI, Anthropic (Claude) or Google (Gemini) models per Conversation AI agent.')],
  docs=[('Managed Agents, Conversation AI and Ask AI: what’s the difference?', 'https://help.gohighlevel.com/support/solutions/articles/155000008362'),
        ('AI tools in HighLevel', 'https://help.gohighlevel.com/support/solutions/articles/155000002166'),
        ('Create and set up a Conversation AI bot', 'https://help.gohighlevel.com/support/solutions/articles/155000004401'),
        ('Create, test and deploy a Voice AI agent', 'https://help.gohighlevel.com/support/solutions/articles/155000004107'),
        ('Build Managed Agents', 'https://help.gohighlevel.com/support/solutions/articles/155000007931'),
        ('AI Agent action in workflows', 'https://help.gohighlevel.com/support/solutions/articles/155000007600'),
        ('Use Claude and Gemini in Conversation AI', 'https://help.gohighlevel.com/support/solutions/articles/155000009540'),
        ('HighLevel AI product pricing', 'https://help.gohighlevel.com/support/solutions/articles/155000006652')])
