# Blog articles for zenshindigital.com/blog. Newest first is handled by date sort.
# Rules: data only, no opinions. Every fact must come from an official platform page or a trusted
# industry source, listed in `sources`. Facts that are not confirmed by the platform must say so.
# image: a raw platform screenshot in _blog_src/img (optional), shown in a branded window frame.
# shot_label: text in the frame's top bar (defaults to platform). caption: shown under it.
# takeaways: 3-5 short bullet facts shown at the top. faq: list of (question, answer) pairs,
# also output as FAQPage structured data for Google.

POSTS = [
dict(
    slug="chatgpt-ads-policy-v1-8-sensitive-health-legal-financial",
    date="2026-12-22",
    modified="2026-12-22",
    platform="ChatGPT Ads",
    title="OpenAI clarifies where ChatGPT ads can't show (ad policy v1.8)",
    seo_title="ChatGPT Ad Policy v1.8: Sensitive Health, Legal and Financial Topics (Dec 2026)",
    description="OpenAI's ChatGPT ad policy v1.8, updated December 21, 2026, clarifies that ads stay away from conversations about serious health, legal or financial issues even when they come up in general terms. Routine questions like taxes or visas can still qualify.",
    image=None,
    takeaways=[
      "OpenAI updated its ChatGPT ad policies to v1.8 on December 21, 2026.",
      "v1.8 clarifies that placement safeguards for sensitive health, legal and financial issues apply even when those issues come up in general terms.",
      "Examples include eviction, deportation, loss of custody, debt in collections and serious illness or medical care.",
      "Routine questions, such as filing a tax return or renewing a visa, can still qualify. v1.8 also bars Instagram URLs during advertiser onboarding.",
    ],
    body="""
<h2>What changed in v1.8</h2>
<p>OpenAI's ad policies page was updated to <b>version 1.8</b> on December 21, 2026. The changelog lists two changes:</p>
<ul>
<li>It clarifies that <b>placement safeguards for sensitive health, legal and financial issues apply even when those issues come up in general terms</b>, for example when a question is general or doesn't say who is affected.</li>
<li>Instagram URLs are no longer accepted during advertiser onboarding.</li>
</ul>
<p>The sensitive-topic safeguards themselves were already in the policy. v1.8 makes clear how widely they apply.</p>

<h2>Where ChatGPT ads won't appear</h2>
<table class="tbl">
<tr><th>Area</th><th>Examples from OpenAI's policy</th></tr>
<tr><td>Legal</td><td>Facing serious legal consequences such as eviction, deportation, detention or loss of custody</td></tr>
<tr><td>Financial</td><td>Serious hardship, such as being unable to afford essentials or repay debt, debt in collections, or losing benefits or financial aid</td></tr>
<tr><td>Health</td><td>Serious illness, diagnosis, treatment or sensitive medical care</td></tr>
<tr><td>Personal</td><td>Mental health distress, emotional vulnerability (such as grief or abuse), suicide or self-harm</td></tr>
</table>

<h2>What can still qualify</h2>
<p>Routine questions, such as filing a tax return or renewing a visa, can still qualify for ads under the usual placement safeguards. A passing reference to a sensitive topic doesn't necessarily make a placement inappropriate, but educational or fictional framing doesn't automatically make one appropriate either.</p>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Health, legal and finance advertisers:</b> inventory around problem-focused questions may be smaller than expected. Routine, informational questions remain the main opportunity.</li>
<li><b>Don't build campaigns around hardship.</b> Ads aimed at people in debt trouble, legal trouble or serious illness are unlikely to find placements.</li>
<li><b>Check your onboarding details.</b> If you used an Instagram URL as your business link, use your website instead.</li>
<li><b>Expect brand safety by default.</b> These safeguards are a selling point for brands worried about appearing next to sensitive conversations.</li>
</ul>
<p>More on ChatGPT Ads: <a href="chatgpt-ads-ask-brand-button-max-cpc-retirement.html">the “Ask [brand]” button and Max CPC retirement</a> and <a href="chatgpt-ads-3-billion-run-rate-cyber-monday.html">the $3B run rate</a>.</p>
""",
    faq=[
      ("What changed in ChatGPT ad policy v1.8?", "It clarifies that placement safeguards for sensitive health, legal and financial issues apply even when those issues come up in general terms. It also bars Instagram URLs during advertiser onboarding."),
      ("Can ChatGPT ads show next to health questions?", "Not next to conversations about serious illness, diagnosis, treatment or sensitive medical care. Routine questions can still qualify under the usual safeguards."),
      ("Can ChatGPT ads show for tax or visa questions?", "Yes. OpenAI says routine questions, such as filing a tax return or renewing a visa, can still qualify."),
      ("When was the policy updated?", "OpenAI's ad policies page was last updated on December 21, 2026 (v1.8)."),
    ],
    sources=[
      ("OpenAI: Ad policies", "https://openai.com/policies/ad-policies/"),
    ],
),
dict(
    slug="google-intentional-discovery-ads-ai-overviews-ai-mode-wsj",
    date="2026-12-22",
    modified="2026-12-22",
    platform="Google Ads",
    title="Google plans “Intentional Discovery” ads that explain why your product fits",
    seo_title="Google Intentional Discovery Ads in AI Overviews and AI Mode: What the WSJ Reported",
    description="According to the Wall Street Journal, Google plans a confidential test of Intentional Discovery: a conversational Sponsored section in AI answers where Gemini explains why a product fits a broad query. Google is also testing new ad positions, formats and metrics for AI search.",
    image=None,
    takeaways=[
      "The Wall Street Journal reported on December 22, 2026, based on Google documents, that Google is testing new ad formats inside AI Overviews and AI Mode.",
      "Google plans a confidential test of “Intentional Discovery”, aimed at people seeking general advice before they know which brand or product they want.",
      "It adds a conversational Sponsored section to AI answers, where Gemini explains why a product fits the query and suggests follow-up questions.",
      "Google also plans reporting tests, including crediting ads that were seen but not clicked when the user buys later. Not confirmed: launch date, markets or how advertisers will buy it.",
    ],
    body="""
<h2>What the Wall Street Journal reported</h2>
<p>On December 22, 2026, the <b>Wall Street Journal</b> reported that Google is testing changes to ads in AI Overviews and AI Mode to improve click-through, based on documents the Journal saw. Search Engine Roundtable and other outlets covered the report.</p>
<p>According to the report, Google is trying:</p>
<ul>
<li>Different ad positions within an AI answer</li>
<li>Different text formats and product carousels</li>
<li>How much of an ad should be in Google's voice versus the advertiser's</li>
</ul>

<h2>Intentional Discovery</h2>
<p>A Google slide deck seen by the Journal describes a planned confidential test of <b>Intentional Discovery</b>, a new ad product that helps brands reach people seeking more general advice, before they know which brand or product they want.</p>
<p>It adds a conversational <b>Sponsored</b> section to AI answers. Gemini explains why a product fits the query and suggests follow-up questions.</p>

<h2>New metrics</h2>
<p>The report says Google also plans two reporting tests:</p>
<ul>
<li>Crediting ads that were <b>seen but not clicked</b> when the user buys later.</li>
<li>Comparing ad performance in AI search against standard search.</li>
</ul>

<h2>Why Google is doing this</h2>
<p>Search revenue growth slowed in 2026, and Google's chief business officer Philipp Schindler partly attributed it to lower monetization in AI Mode. Earlier in December, Google's Nick Fox said Google is <a href="google-rebuilding-search-ads-ai-early-research-pilot.html">rebuilding search ads for AI and piloting ads for early research questions</a>. Intentional Discovery fits that direction.</p>

<h2>What is not confirmed</h2>
<ul>
<li>Google hasn't announced Intentional Discovery publicly. The details come from documents seen by the WSJ.</li>
<li>No launch date, markets, pricing or advertiser requirements have been shared.</li>
</ul>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Your product data may shape the ad.</b> If Gemini explains why a product fits, it will likely draw on your feed, landing pages and reviews. Keep them clear and accurate.</li>
<li><b>Upper-funnel search is coming.</b> Ads for people who haven't chosen a brand yet would make Search more like discovery advertising.</li>
<li><b>Measurement may change.</b> Credit for ads seen but not clicked would change how AI search ads are valued, so watch how Google reports it.</li>
<li><b>Prepare, don't rush.</b> Nothing can be bought yet. Strong feeds, assets and broad match or AI Max tests are the practical steps now.</li>
</ul>
<p>Related: <a href="google-ads-exact-phrase-match-ai-overviews-ai-mode.html">exact and phrase match in AI Overviews and AI Mode</a> and <a href="google-ads-ai-mode-ai-overviews-brazil-mexico.html">AI Mode ads in Brazil and Mexico</a>.</p>
""",
    faq=[
      ("What is Google's Intentional Discovery?", "According to Google documents seen by the Wall Street Journal, a planned confidential test of a new ad product: a conversational Sponsored section in AI answers where Gemini explains why a product fits a broad query."),
      ("Is Intentional Discovery live?", "No. It's described as a planned confidential test. Google hasn't announced it publicly or shared a launch date."),
      ("Will Google credit ads that weren't clicked?", "The WSJ report says Google plans to test crediting ads that were seen but not clicked when the user buys later."),
      ("What should advertisers do?", "Keep product feeds, landing pages and assets accurate and clear, and test broad match or AI Max, which already reach AI Overviews and AI Mode."),
    ],
    sources=[
      ("Search Engine Roundtable: Report: Google is testing new ad formats in AI Mode and AI Overviews", "https://www.seroundtable.com/google-new-ad-formats-in-ai-search-42818.html"),
      ("Aju Press: report on Google's AI search ads", "https://www.ajupress.com/view/20261222105400613"),
    ],
),
dict(
    slug="meta-muse-interests-connector-facebook-instagram-ads",
    date="2026-12-21",
    modified="2026-12-21",
    platform="Meta Ads",
    title="Meta's Muse AI chats will shape Facebook and Instagram ads",
    seo_title="Meta Muse Interests Connector: AI Chat Summaries for Ads from March 31",
    description="Meta's new Interests connector lets its Muse AI agent share a summary of users' interests and shopping preferences with Instagram and Facebook. It's on by default for new users, and Meta says it won't use it for ads before March 31.",
    image=None,
    takeaways=[
      "Meta announced Interests on December 18, 2026: an optional Muse connector that shares a summary of users' interests and shopping preferences with Meta's other apps, including Instagram and Facebook.",
      "Only the summary is shared, not the full conversations.",
      "Interests is enabled by default for new Muse users who have other profiles in their Meta Account. Existing users opt in.",
      "Meta says it will not use Interests to personalise ads any earlier than March 31.",
    ],
    body="""
<h2>What Meta announced</h2>
<p>On December 18, 2026, Meta announced <b>Interests</b>, which it describes as an “optional new connector” for <b>Muse</b>, its AI agent. Interests lets Muse share a user's interests with Meta's other apps, including Instagram and Facebook, to personalise content, shopping recommendations and ads. It is rolling out to most regions over the coming days.</p>

<h2>How it works</h2>
<ol>
<li>When the connector is on, Muse compiles “a summary of your interests and shopping preferences” from what people say in conversation.</li>
<li>Only that summary is shared with profiles in the user's Meta Account, “not your entire conversation”.</li>
<li>Instagram and Facebook can then use it for more relevant Reels, shopping recommendations and ads.</li>
</ol>
<p>Meta's example: someone who has been asking Muse about hiking might see more Reels about scenic trails or ads about hiking gear.</p>

<h2>Defaults and controls</h2>
<table class="tbl">
<tr><th>Topic</th><th>What Meta says</th></tr>
<tr><td>Default</td><td>Enabled by default for new users who have other profiles in their Meta Account; existing users can turn it on</td></tr>
<tr><td>What's shared</td><td>A summary of interests and shopping preferences, not the full conversations</td></tr>
<tr><td>Controls</td><td>Users can see and edit their interests, create rules, ask Muse to remove an interest, or disable Interests at any time</td></tr>
<tr><td>Ads</td><td>Not used to personalise ads any earlier than March 31</td></tr>
<tr><td>Regions</td><td>Available in most regions</td></tr>
</table>

<h2>What this means for advertisers</h2>
<ul>
<li><b>AI conversations become a targeting signal.</b> From March 31 at the earliest, what people tell Meta's AI agent can influence which ads they see on Facebook and Instagram.</li>
<li><b>No new targeting option.</b> Meta hasn't announced a way to target Muse interests directly. Expect it to feed Meta's delivery system, as other signals do.</li>
<li><b>Creative and catalogue matter more.</b> If people describe detailed needs to Muse, ads that match specific use cases and products are more likely to benefit.</li>
<li><b>Watch privacy reactions.</b> The feature has drawn attention for being on by default for new users, so regulation and user opt-outs could limit its reach, especially in Europe.</li>
</ul>
<p>Related: <a href="meta-pixel-automatic-events-opt-out-30-days.html">Meta's automatic events for Pixels</a> and <a href="eu-general-court-meta-behavioural-ads-consent-ruling.html">the EU court ruling on Meta's behavioural ads</a>.</p>
""",
    faq=[
      ("What is Meta's Muse Interests connector?", "An optional connector, announced on December 18, 2026, that lets Meta's Muse AI agent share a summary of a user's interests and shopping preferences with Instagram and Facebook."),
      ("Does Meta share full Muse conversations?", "No. Meta says only a summary of interests is shared, not the entire conversation."),
      ("When will Muse Interests be used for ads?", "Meta says it will not use Interests to personalise ads any earlier than March 31."),
      ("Is Muse Interests on by default?", "Yes for new Muse users who have other profiles in their Meta Account. Users can disable it at any time."),
      ("Can advertisers target Muse interests?", "Meta hasn't announced a direct targeting option. The summaries feed personalisation on Meta's apps."),
    ],
    sources=[
      ("Meta (Muse blog): Introducing Interests", "https://muse.ai/blog/muse-interests-connector"),
      ("Engadget: Meta can use your Muse conversations to personalize ads on Facebook and Instagram", "https://www.engadget.com/2351296/meta-interests-personalize-ads-facebook-and-instagram/"),
      ("The Next Web: Meta's Muse will share your interests with Facebook and Instagram for ads", "https://thenextweb.com/news/meta-muse-interests-facebook-instagram-ads"),
    ],
),
dict(
    slug="google-ads-smart-bidding-exploration-shopping-portfolios-january-18",
    date="2026-12-20",
    modified="2026-12-20",
    platform="Google Ads",
    title="Smart Bidding Exploration comes to Shopping portfolios on January 18",
    seo_title="Smart Bidding Exploration for Shopping Portfolios from Jan 18, 2027: What to Check",
    description="From January 18, 2027, Shopping campaigns in a Google Ads portfolio bid strategy with Smart Bidding Exploration on will inherit its target ROAS tolerance. A 200% target with 10% tolerance becomes 180% for Shopping too.",
    image=None,
    takeaways=[
      "From January 18, 2027, Shopping campaigns in portfolio bid strategies will use the portfolio's Smart Bidding Exploration settings, including its target ROAS tolerance.",
      "Today, portfolio-level Exploration only affects Search campaigns.",
      "Example: a portfolio with a 200% target ROAS and 10% tolerance applies an effective 180% target to both Search and Shopping.",
      "To avoid it, move Shopping campaigns to another bid strategy, or switch Exploration off in the portfolio, which also turns it off for Search.",
    ],
    body="""
<h2>What's changing</h2>
<p>Google emailed affected advertisers that <b>Smart Bidding Exploration will apply to Shopping campaigns</b> that use portfolio bid strategies, starting <b>January 18, 2027</b>. PPC News Feed reported the email on December 17, 2026, and Search Engine Land covered it.</p>
<p>From that date, Shopping campaigns in a portfolio will use the portfolio's Exploration settings, including its target ROAS tolerance. Currently, the portfolio setting only affects Search campaigns. Shopping campaigns using standard (campaign-level) bid strategies aren't affected.</p>

<h2>How the maths works</h2>
<p>Smart Bidding Exploration lowers your target ROAS by the tolerance you choose, between 5% and 30%, so Google can bid more on queries it would otherwise pass over. Google's own example: with a 200% target ROAS and a 10% tolerance, the effective average target ROAS is 180%.</p>
<table class="tbl">
<tr><th>Portfolio setting</th><th>Search today</th><th>Shopping today</th><th>Shopping from Jan 18</th></tr>
<tr><td>200% tROAS, 10% tolerance</td><td>180%</td><td>200%</td><td>180%</td></tr>
</table>

<h2>What Google says could happen</h2>
<p>According to the email, traffic, cost and conversions may change for the affected Shopping campaigns, and their ROAS may land below the portfolio target.</p>

<h2>How to avoid it</h2>
<ul>
<li><b>Move Shopping campaigns</b> out of the portfolio to another bid strategy before January 18.</li>
<li><b>Or switch Exploration off</b> in the portfolio settings. This also turns it off for the Search campaigns in that portfolio.</li>
</ul>

<h2>What to do before January 18</h2>
<ul>
<li><b>List your portfolios</b> that use Smart Bidding Exploration and check which contain Shopping campaigns.</li>
<li><b>Decide per portfolio</b> whether a lower effective ROAS for Shopping fits your margins.</li>
<li><b>Check the bid strategy report</b> after the change: Google shows the effective ROAS target there.</li>
<li><b>Tell clients or finance</b> that Shopping ROAS may shift from mid-January for a reason unrelated to performance.</li>
</ul>
<p>Related: <a href="google-ads-ai-max-feature-performance-search-insights.html">AI Max feature performance in Search insights</a>.</p>
""",
    faq=[
      ("What changes for Shopping campaigns on January 18, 2027?", "Shopping campaigns in a portfolio bid strategy with Smart Bidding Exploration on will inherit the portfolio's target ROAS tolerance. Today it only applies to Search."),
      ("How does the ROAS tolerance work?", "It lowers your target by the tolerance you choose. A 200% target ROAS with a 10% tolerance gives an effective target of 180%."),
      ("Are all Shopping campaigns affected?", "No. Only Shopping campaigns in portfolio bid strategies that have Exploration switched on. Campaigns with standard bid strategies aren't affected."),
      ("How can I avoid the change?", "Move Shopping campaigns to another bid strategy, or switch Exploration off in the portfolio, which also turns it off for Search."),
    ],
    sources=[
      ("Search Engine Land: Google expands Smart Bidding Exploration to Shopping campaigns", "https://searchengineland.com/google-expands-smart-bidding-exploration-to-shopping-campaigns-504597"),
      ("PPC News Feed: Smart Bidding Exploration to affect Shopping campaigns in 2027", "https://ppcnewsfeed.com/ppc-news/2026-12/smart-bidding-exploration-to-affect-shopping-campaigns-2027/"),
      ("Google Ads Help: About Smart Bidding Exploration", "https://support.google.com/google-ads/answer/16294612"),
    ],
),
dict(
    slug="openai-chatgpt-for-marketing-plugin",
    date="2026-12-20",
    modified="2026-12-20",
    platform="AI Agents",
    title="OpenAI launches ChatGPT for Marketing",
    seo_title="ChatGPT for Marketing: OpenAI's Marketing Plugin Explained (Dec 2026)",
    description="OpenAI launched ChatGPT for Marketing on December 18, 2026: a Marketing plugin that learns your brand guidelines, research and past campaigns, connects to dozens of tools like Canva, HubSpot and Supermetrics, and drafts briefs, emails, ads and videos.",
    image=None,
    takeaways=[
      "OpenAI introduced ChatGPT for Marketing and a Marketing plugin on December 18, 2026.",
      "The plugin draws on your customer research, brand guidelines and past campaigns to help plan, create and measure campaigns.",
      "It connects to dozens of tools, including Canva, Figma, Adobe, HubSpot, Semrush, Ahrefs, Supermetrics, Shopify and Mailchimp.",
      "Availability varies by plan, region and workspace settings.",
    ],
    body="""
<h2>What OpenAI launched</h2>
<p>On December 18, 2026, OpenAI introduced <b>ChatGPT for Marketing</b>. According to OpenAI, “the new Marketing plugin connects ChatGPT to the tools you already use and draws on your customer research, brand guidelines, and past campaigns to help you plan, create, and measure your next one.” It follows the launch of ChatGPT for Sales a month earlier.</p>

<h2>How to get started</h2>
<ol>
<li>Install the Marketing plugin and connect your tools.</li>
<li>Build your brand identity in a marketing <b>Space</b>: point ChatGPT to your brand guidelines, templates and past campaigns.</li>
<li>Review what it finds and choose what to save. Each time you use the plugin, it pulls in that context to keep work on brand.</li>
</ol>

<h2>The six workflow stages</h2>
<table class="tbl">
<tr><th>Stage</th><th>Example tools named by OpenAI</th></tr>
<tr><td>Gather brand guidelines and assets</td><td>Dropbox, Brandfolder, Notion, Slack</td></tr>
<tr><td>Research customers and markets</td><td>Ahrefs, Semrush, SurveyMonkey, Brandwatch</td></tr>
<tr><td>Plan campaigns and write briefs</td><td>Asana, Airtable, monday.com, Gamma</td></tr>
<tr><td>Design visuals and landing pages</td><td>Adobe Creative Cloud, Canva, Figma, Framer</td></tr>
<tr><td>Create videos, audio and ads</td><td>CapCut, Adobe Express, HeyGen, Runway</td></tr>
<tr><td>Manage channels and measure results</td><td>HubSpot, Salesforce Marketing Cloud, Supermetrics, Mailchimp, Shopify</td></tr>
</table>

<h2>What it can create</h2>
<p>Campaign briefs, on-brand emails, ads and videos. After launch, OpenAI says you can compare results with tools like Adobe Customer Journey Analytics and Supermetrics.</p>

<h2>Availability</h2>
<p>Availability varies by plan, region and workspace settings. Admins can manage it from OpenAI's admin controls.</p>

<h2>What this means for marketers</h2>
<ul>
<li><b>Context is the advantage.</b> The output is only as good as the brand guidelines, research and past campaigns you give it. Clean, up-to-date brand documents matter.</li>
<li><b>Test it on a real brief.</b> Compare a ChatGPT-drafted brief and ad concepts with your usual process for speed and quality.</li>
<li><b>Keep human review.</b> Check claims, offers and tone before anything goes live, especially for paid ads that must follow platform policies.</li>
<li><b>Watch the ecosystem.</b> With ChatGPT Ads, Business Agents and now a marketing workspace, OpenAI is building a full marketing stack. See our coverage of <a href="chatgpt-ads-3-billion-run-rate-cyber-monday.html">ChatGPT Ads' $3B run rate</a>.</li>
</ul>
""",
    faq=[
      ("What is ChatGPT for Marketing?", "OpenAI's offering for marketing teams, launched December 18, 2026. Its Marketing plugin connects ChatGPT to your tools and uses your research, brand guidelines and past campaigns to help plan, create and measure campaigns."),
      ("Which tools does ChatGPT for Marketing connect to?", "Dozens, including Canva, Figma, Adobe, HubSpot, Semrush, Ahrefs, Supermetrics, Shopify and Mailchimp."),
      ("What can it create?", "Campaign briefs, on-brand emails, ads and videos."),
      ("Who can use ChatGPT for Marketing?", "Availability varies by plan, region and workspace settings."),
    ],
    sources=[
      ("OpenAI: Market beyond your means (ChatGPT for Marketing)", "https://openai.com/index/market-beyond-your-means/"),
      ("CMSWire: OpenAI launches ChatGPT for Marketing with plugin for HubSpot, Canva and more", "https://www.cmswire.com/digital-marketing/openai-launches-chatgpt-for-marketing-with-plugin-for-hubspot-canva-and-more/"),
    ],
),
dict(
    slug="google-ads-ai-mode-ai-overviews-brazil-mexico",
    date="2026-12-16",
    modified="2026-12-16",
    platform="Google Ads",
    title="Google brings ads in AI Mode and AI Overviews to Brazil and Mexico",
    seo_title="Google Ads in AI Mode and AI Overviews Now in Brazil and Mexico (Dec 2026)",
    description="Google's VP of Global Ads Dan Taylor announced on December 16, 2026 that ads in AI Mode and AI Overviews are coming to users in Brazil and Mexico, following the English-language expansion in October. Existing Search, Shopping and PMax campaigns are eligible.",
    image=None,
    takeaways=[
      "Dan Taylor, VP of Global Ads at Google, announced on December 16, 2026 that Google is bringing ads in AI Mode and AI Overviews to users in Brazil and Mexico.",
      "Until now, the expansion of ads in AI Mode covered English-language ads. Google hasn't said whether the ads in Brazil and Mexico run in Portuguese and Spanish.",
      "Existing Search, Shopping and Performance Max campaigns can serve there without advertisers turning anything on.",
      "The UK, also planned for Q4 2026, was not part of this announcement.",
    ],
    body="""
<h2>What Google announced</h2>
<p>On December 16, 2026, <b>Dan Taylor</b>, Vice President of Global Ads at Google, wrote on X: “Today: We're bringing ads in AI Mode and AI Overviews to users in Brazil and Mexico!” He described it as part of taking Google's AI Search monetization footprint global.</p>

<h2>How we got here</h2>
<table class="tbl">
<tr><th>When</th><th>What happened</th></tr>
<tr><td>October 28, 2026</td><td>Google scaled English-language ads in AI Mode to 10 more countries: Australia, Canada, India, Kenya, Malaysia, New Zealand, Nigeria, Pakistan, the Philippines and Singapore. It said it planned to expand to Brazil, Mexico and the UK in Q4 2026.</td></tr>
<tr><td>December 16, 2026</td><td>Ads in AI Mode and AI Overviews come to users in Brazil and Mexico.</td></tr>
<tr><td>Still to come</td><td>The UK, also planned for Q4 2026, wasn't part of this announcement.</td></tr>
</table>

<h2>Why it matters</h2>
<p>The October expansion covered English-language ads. Portuguese is the main language in Brazil and Spanish in Mexico, but Google hasn't detailed which languages the ads run in, so check your own campaigns and reports.</p>

<h2>Which campaigns are eligible</h2>
<ul>
<li>Existing <b>Search, Shopping and Performance Max</b> campaigns can serve in AI Mode and AI Overviews without new setup.</li>
<li>Broad match, AI Max and Performance Max can match to longer, exploratory questions.</li>
<li>Exact and phrase match are eligible when the query shows direct commercial intent (see <a href="google-ads-exact-phrase-match-ai-overviews-ai-mode.html">our article</a>).</li>
</ul>

<h2>What advertisers should do</h2>
<ul>
<li><b>Check your search terms</b> in Brazil and Mexico over the coming weeks for new, longer queries.</li>
<li><b>Review negatives</b> so ads don't appear on conversational queries that don't fit your business.</li>
<li><b>Prepare your feeds and assets</b> in Portuguese and Spanish, since AI formats rely on product data and landing pages.</li>
<li><b>Watch performance by market</b>, since placements in AI Mode and AI Overviews are included in standard reporting.</li>
</ul>
""",
    faq=[
      ("Are Google ads available in AI Mode in Brazil and Mexico?", "Yes. Google's VP of Global Ads Dan Taylor announced on December 16, 2026 that Google is bringing ads in AI Mode and AI Overviews to users in Brazil and Mexico."),
      ("Do I need a new campaign for AI Mode ads?", "No. Existing Search, Shopping and Performance Max campaigns can serve there without advertisers turning anything on."),
      ("Are AI Mode ads in Spanish and Portuguese?", "Google hasn't detailed the languages. The earlier expansion covered English-language ads."),
      ("Is the UK included?", "Not in this announcement. Google had planned Brazil, Mexico and the UK for Q4 2026."),
    ],
    sources=[
      ("Search Engine Roundtable: Google brings ads to AI Mode and AI Overviews in Brazil and Mexico", "https://www.seroundtable.com/google-ads-ai-mode-overviews-brazil-mexico-42781.html"),
      ("PPC Land: Advertisers in 10 more countries can't opt out of Google's AI Mode ads", "https://ppc.land/advertisers-in-10-more-countries-cant-opt-out-of-googles-ai-mode-ads/"),
    ],
),
dict(
    slug="meta-pixel-automatic-events-opt-out-30-days",
    date="2026-12-16",
    modified="2026-12-16",
    platform="Meta Ads",
    title="Meta's automatic events turn on for eligible Pixels unless you opt out",
    seo_title="Meta Pixel Automatic Events: 30-Day Notice, Opt Out and What to Check (Dec 2026)",
    description="Meta is upgrading eligible Pixels to the new automatic events experience after 30 days' notice unless you opt out. Meta's AI adds standard events such as Purchase from your Pixel traffic. Here's how it works and what to check.",
    image=None,
    takeaways=[
      "Automatic events uses AI to identify conversion actions, such as purchases or leads, from website activity your Meta Pixel already reports, and adds them as standard events.",
      "For existing Pixels that are auto-upgraded, Meta turns it on after 30 days' notice unless you opt out. This applies to eligible Pixels using the earlier “Track events automatically without code” feature.",
      "Meta emails you when each new automatic event is ready. If you don't review it within seven days, it goes live.",
      "Automatic Purchase events don't include purchase value or currency.",
    ],
    body="""
<h2>What's happening</h2>
<p>Advertisers reported notices from Meta in mid-December 2026 that <b>automatic events</b> would be switched on for their Pixels. Meta's Help Center explains: “For existing pixels that are auto-upgraded, Meta turns it on after 30 days' notice unless you opt out before then.”</p>
<p>The upgrade applies to eligible Pixels using <b>Track events automatically without code</b>, the earlier version of automatic events. The notice names the Pixel and the date the setting turns on, so check yours in Events Manager.</p>

<h2>How automatic events work</h2>
<ul>
<li>Your Pixel reports activity such as page views and clicks on links or buttons. With automatic events on, Meta's AI analyses this activity to identify actions that may match standard events, such as purchases or leads.</li>
<li>For example, if someone selects “Buy now” and is taken to checkout, automatic events may identify that action as an Initiate checkout event.</li>
<li>Meta notifies you by email when each new automatic event is ready to review. You have <b>seven days</b> to review it in Events Manager. If you take no action, it goes live when the seven days end.</li>
<li>The feature adds standard events, not custom events.</li>
</ul>

<h2>What happens to your existing events</h2>
<ul>
<li>Events you set up are not changed or removed.</li>
<li>If your event and an automatic event report the same action, deduplication is designed to keep your event and discard the matching automatic event.</li>
<li>Automatic events may still report eligible actions your setup misses, so event counts can go up.</li>
</ul>

<h2>Things to watch</h2>
<table class="tbl">
<tr><th>Topic</th><th>What Meta says</th></tr>
<tr><td>Purchase value</td><td>Automatic events don't include event parameters. Purchase events added this way have no purchase value or currency.</td></tr>
<tr><td>Event counts</td><td>A higher event count does not always mean more unique conversions happened or that ad performance improved.</td></tr>
<tr><td>Turning it off</td><td>Stops Meta adding new automatic events. Automatic events already added keep reporting until you delete them.</td></tr>
</table>

<h2>What to do now</h2>
<ul>
<li><b>Check Events Manager</b> for a notice on each Pixel and note the switch-on date.</li>
<li><b>Decide per Pixel.</b> If your tracking is already complete and value-based, opting out keeps reporting clean. If your setup misses key actions, the feature may add useful signals.</li>
<li><b>Review new events within seven days</b> of Meta's email, so nothing goes live without a check.</li>
<li><b>Keep your own Purchase event</b> with value and currency if you optimise for value or ROAS. A solid Pixel and Conversions API setup is still the best foundation (see our <a href="gtm-tracking-implementation-with-claude.html">tracking guide</a>).</li>
</ul>
""",
    faq=[
      ("What are Meta automatic events?", "A feature that uses AI to identify conversion actions, such as purchases or leads, from activity your Meta Pixel already reports, and adds them as standard events without code."),
      ("Will Meta turn on automatic events for my Pixel?", "For eligible existing Pixels using the earlier “Track events automatically without code” feature, Meta turns it on after 30 days' notice unless you opt out."),
      ("How do I opt out of automatic events?", "In Events Manager. You can turn automatic events off for a Pixel at any time. Automatic events already added keep reporting until you delete them."),
      ("Do automatic Purchase events include value?", "No. Automatic events don't include event parameters, so Purchase events added this way have no value or currency."),
      ("Will automatic events change my existing events?", "No. Events you set up are not changed or removed, and deduplication keeps your event when both report the same action."),
    ],
    sources=[
      ("Meta Business Help Center: About automatic events", "https://www.facebook.com/business/help/1292598407460746"),
      ("Ads Uploader: Meta Ads updates, December 2026", "https://adsuploader.com/blog/meta-ads-updates"),
    ],
),
dict(
    slug="google-ads-ai-max-workflow-updates-filters-final-url-suffix",
    date="2026-12-16",
    modified="2026-12-16",
    platform="Google Ads",
    title="Google Ads rolls out 4 AI Max workflow updates",
    seo_title="AI Max Workflow Updates: New Filters, Final URL Suffix Banner and More (Dec 2026)",
    description="Google's Ads Liaison Ginny Marvin announced four AI Max workflow updates rolling out this week: new filters, a banner recommending Final URL suffix over tracking templates, live landing page links in reports, and faster text guidelines.",
    image=None,
    takeaways=[
      "New filters let you quickly find campaigns using AI Max or text customization, with no need for naming or labelling workarounds.",
      "When Final URL expansion or Page feeds are enabled, a banner guides you to use the Final URL suffix instead of a tracking template, to prevent tracking conflicts.",
      "Links in Search terms and Asset reports now open the live landing pages, making expanded Final URLs easier to audit.",
      "Text guidelines, which inform text customization, now take effect faster, with smoother asset previews. A Final URL expansion filter is coming soon.",
    ],
    body="""
<h2>What Google announced</h2>
<p>Ginny Marvin, Google's Ads Product Liaison, announced on LinkedIn and X that Google is rolling out four workflow updates this week to make AI Max campaigns easier to manage. She said each one was directly informed by advertiser feedback.</p>

<h2>The four updates</h2>
<ol>
<li><b>New filters for AI Max and text customization.</b> You can now quickly find campaigns that use AI Max or text customization, without relying on campaign names or labels.</li>
<li><b>A Final URL suffix banner.</b> To prevent tracking conflicts, a proactive banner guides you to use the <b>Final URL suffix</b> instead of a <b>tracking template</b> when Final URL expansion or Page feeds are enabled.</li>
<li><b>Live landing page links in reports.</b> Links in the Search terms and Asset reports now open the live landing pages, so expanded Final URLs are easier to audit. Campaign filters also now stay consistent.</li>
<li><b>Faster text guidelines.</b> Backend updates mean text guidelines, which inform text customization, take effect faster, with smoother asset previews.</li>
</ol>
<p>Marvin also shared that a <b>Final URL expansion filter</b> is coming soon.</p>

<h2>Why the tracking change matters</h2>
<p>With Final URL expansion or Page feeds, Google can send people to landing pages you didn't set as the final URL. A tracking template built around a specific URL can conflict with that. A Final URL suffix only appends parameters (such as UTM tags) to whichever landing page is used, which is why Google is now recommending it for these campaigns.</p>

<h2>What advertisers should do</h2>
<ul>
<li><b>Audit tracking first.</b> If you use Final URL expansion or Page feeds, check whether your campaigns rely on a tracking template, and test moving parameters to the Final URL suffix.</li>
<li><b>Use the new filters.</b> Build a quick view of every campaign using AI Max or text customization to review settings in one place.</li>
<li><b>Check expanded URLs.</b> Click through the landing pages in the Search terms and Asset reports and exclude pages that don't convert.</li>
<li><b>Review text guidelines.</b> Since changes now apply faster, it's a good time to tighten brand and wording rules for text customization.</li>
</ul>
<p>More on AI Max: <a href="google-ads-ai-max-feature-performance-search-insights.html">feature-level performance in Search insights</a> and <a href="google-ai-max-search-term-matchtype.html">the {search_term_matchtype} parameter</a>.</p>
""",
    faq=[
      ("What are the new AI Max workflow updates?", "New filters for AI Max and text customization, a banner recommending Final URL suffix over tracking templates, live landing page links in Search terms and Asset reports, and faster text guidelines."),
      ("Should I use a tracking template or Final URL suffix with AI Max?", "When Final URL expansion or Page feeds are enabled, Google's new banner guides you to use the Final URL suffix instead of a tracking template, to prevent tracking conflicts."),
      ("Is there a filter for Final URL expansion?", "Not yet. Google's Ads Liaison said a Final URL expansion filter is coming soon."),
      ("Who announced the updates?", "Ginny Marvin, Google's Ads Product Liaison, on LinkedIn and X."),
    ],
    sources=[
      ("Google Ads Liaison on X", "https://x.com/adsliaison/status/2132884043796553863"),
    ],
),
dict(
    slug="chatgpt-ads-chinese-brands-bluemedia-meetsocial-tec-do",
    date="2026-12-15",
    modified="2026-12-15",
    platform="ChatGPT Ads",
    title="Chinese brands are buying ChatGPT ads through BlueMedia, Meetsocial and Tec-Do",
    seo_title="OpenAI Sells ChatGPT Ads to Chinese Brands via BlueMedia, Meetsocial, Tec-Do",
    description="OpenAI confirmed to Bloomberg that it works with Chinese ad firms BlueMedia, Meetsocial Group and Tec-Do to sell ChatGPT ads to Chinese brands targeting users outside mainland China. Bloomberg saw ads from Trip.com and TCL.",
    image=None,
    takeaways=[
      "OpenAI has worked in recent months with three Chinese ad firms, BlueMedia, Meetsocial Group and Tec-Do, which place ads for Chinese companies in overseas markets.",
      "An OpenAI spokesperson confirmed the partnerships to Bloomberg, which reported the story on December 15, 2026.",
      "Bloomberg said it saw ChatGPT ads for travel agency Trip.com and electronics maker TCL.",
      "ChatGPT isn't available in mainland China and Hong Kong, so the ads target users in other markets.",
    ],
    body="""
<h2>What was reported</h2>
<p>On December 15, 2026, Bloomberg reported that OpenAI has been working with Chinese advertising firms to sell ChatGPT ads to Chinese brands that target users outside mainland China. An OpenAI spokesperson confirmed the partnerships to Bloomberg.</p>
<p>Bloomberg said it saw ChatGPT ads for the travel agency <b>Trip.com</b> and the electronics maker <b>TCL</b>.</p>

<h2>The three partners</h2>
<table class="tbl">
<tr><th>Partner</th><th>Based in</th><th>What they said</th></tr>
<tr><td>BlueMedia (unit of BlueFocus)</td><td>Beijing</td><td>Said in November 2026 that it had started ChatGPT ad campaigns for its first group of brand clients</td></tr>
<tr><td>Meetsocial Group</td><td>Shanghai</td><td>Announced a tie-up in November 2026</td></tr>
<tr><td>Tec-Do</td><td>Guangzhou</td><td>Said in July 2026 that it had become a technology partner for ChatGPT ads, after invite-only tests since June</td></tr>
</table>

<h2>Why the ads target users abroad</h2>
<p>OpenAI's models are unavailable in mainland China and Hong Kong. Businesses based there can still advertise to users in other markets through authorised advertising partners, which is the role these agencies play. Meta and Google have long worked with Chinese ad agencies in a similar way.</p>

<h2>What this means for advertisers</h2>
<ul>
<li><b>More competition in some auctions.</b> If you sell cross-border, especially in travel and consumer electronics, you may see new competitors in your ChatGPT auctions.</li>
<li><b>The advertiser base keeps growing.</b> OpenAI said in October that more than 100,000 advertisers have run campaigns, and the business recently passed a <a href="chatgpt-ads-3-billion-run-rate-cyber-monday.html">$3B annualized run rate</a> on Cyber Monday.</li>
<li><b>Watch your metrics.</b> Track CPCs and impression share in categories where Chinese brands are strong, and compare them over the coming weeks.</li>
</ul>
""",
    faq=[
      ("Can Chinese companies buy ChatGPT ads?", "Yes, through authorised partners. OpenAI confirmed to Bloomberg that it works with BlueMedia, Meetsocial Group and Tec-Do, which place ads for Chinese brands targeting users outside mainland China."),
      ("Which Chinese brands advertise on ChatGPT?", "Bloomberg said it saw ChatGPT ads for Trip.com and TCL."),
      ("Are ChatGPT ads shown in China?", "No. OpenAI's models are unavailable in mainland China and Hong Kong, so the ads target users in other markets."),
      ("What does this mean for my ChatGPT campaigns?", "If you sell cross-border, you may see more competition in your auctions. Keep an eye on CPCs and impression share."),
    ],
    sources=[
      ("Quartz: OpenAI taps Chinese advertising firms to boost revenue before its IPO", "https://qz.com/openai-chinese-ad-firms-chatgpt-revenue-ipo-121526"),
      ("Yahoo Finance: OpenAI enlists Chinese ad agencies to attract overseas advertisers", "https://uk.finance.yahoo.com/news/openai-enlists-chinese-ad-agencies-090000399.html"),
    ],
),
dict(
    slug="google-gemini-agent-shopping-deals-google-pay",
    date="2026-12-14",
    modified="2026-12-14",
    platform="AI Agents",
    title="Google's new Gemini agent can shop for your customers",
    seo_title="Google's Gemini Agent Monitors Deals and Checks Out with Google Pay (Dec 2026)",
    description="Google launched a new Gemini agent that can monitor any product for deals and check out with Google Pay when a promo hits. It's free for eligible users in the US, Canada, Australia and South Korea. Here's what it means for advertisers and retailers.",
    image=None,
    takeaways=[
      "Google launched a new Gemini agent, available through the “Agent” tab in the Gemini app, on December 14, 2026.",
      "Users can have Gemini monitor for deals on any product and check out with Google Pay when a promo hits. Google Pay checkout is only available in the US.",
      "It's available at no cost to eligible users in the US, Canada, Australia and South Korea, with more countries early next year.",
      "On eligible products, checkout will soon be powered by the Universal Commerce Protocol (UCP).",
    ],
    body="""
<h2>What Google launched</h2>
<p>On December 14, 2026, Google introduced a new <b>Gemini agent</b>, reached through the “Agent” tab in the Gemini app. According to Google, it is available at no cost to eligible users in the US, Canada, Australia and South Korea, with more countries coming early next year.</p>
<p>The agent handles everyday tasks across the web and Google's apps. Shopping is one of the headline features.</p>

<h2>What it can do for shoppers</h2>
<ul>
<li><b>Monitor deals:</b> “Have Gemini monitor for deals on any product and securely check out with Google Pay when a promo hits.” Google Pay checkout is only available in the US.</li>
<li><b>Research:</b> it can research products and prices across the web.</li>
<li><b>Agentic checkout:</b> “On eligible products, checkout will soon be powered by the Universal Commerce Protocol (UCP).”</li>
</ul>

<h2>Other things the agent can do</h2>
<ul>
<li>Pull deadlines or household emails onto Google Calendar and stage draft replies in Gmail.</li>
<li>Flag unpaid invoices, double-bookings and urgent emails.</li>
<li>Call businesses to compare quotes or book appointments (US, Canada, Australia and New Zealand only).</li>
<li>With permission, sign in through Google Password Manager.</li>
</ul>

<h2>Availability</h2>
<table class="tbl">
<tr><th>Feature</th><th>Where</th></tr>
<tr><td>Gemini agent</td><td>Free for eligible users in the US, Canada, Australia and South Korea; more countries early next year</td></tr>
<tr><td>Google Pay checkout</td><td>US only</td></tr>
<tr><td>Calling businesses</td><td>US, Canada, Australia, New Zealand</td></tr>
<tr><td>UCP checkout</td><td>Coming soon, on eligible products</td></tr>
</table>

<h2>What this means for advertisers and retailers</h2>
<ul>
<li><b>Your promos are now read by agents.</b> An agent watching for a price drop acts the moment your promotion goes live. Promotions need to be accurate and visible in your product data.</li>
<li><b>Your feed is your storefront.</b> Prices, availability and product details must be correct and up to date, because an agent may buy without the shopper ever visiting your product page.</li>
<li><b>UCP is becoming the standard.</b> Google is using the same Universal Commerce Protocol for checkout in AI Mode, the Gemini app and <a href="youtube-ads-checkout-google-pay-demand-gen-pmax.html">YouTube ads</a>. Retailers should watch how to become eligible.</li>
<li><b>Measurement gets harder.</b> Purchases completed by an agent may never touch your website, so plan how you'll attribute them.</li>
</ul>
<p>Related: AI shopping agents already <a href="ai-shopping-agents-black-friday-2026-datadome.html">grew faster than human visitors on Black Friday</a>, and Google is <a href="google-gemini-app-ads-deepmind-job-listing.html">hiring to bring ads to the Gemini app</a>.</p>
""",
    faq=[
      ("What is the new Gemini agent?", "An agent in the Gemini app, reached through the “Agent” tab, that can handle tasks like monitoring deals, researching products, managing email and calendar, and calling businesses."),
      ("Can Gemini buy products for users?", "Yes. Users can have Gemini monitor for deals on any product and check out with Google Pay when a promo hits. Google Pay checkout is only available in the US."),
      ("Is the Gemini agent free?", "Google says it's available at no cost to eligible users in the US, Canada, Australia and South Korea."),
      ("What does this mean for retailers?", "Accurate prices, promotions and stock in your product data matter more, because agents may act on them directly. UCP-powered checkout is coming soon on eligible products."),
    ],
    sources=[
      ("Google: Introducing the new Gemini agent", "https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/"),
    ],
),
dict(
    slug="ga4-generative-ai-report-ai-overviews-ai-mode",
    date="2026-12-14",
    modified="2026-12-14",
    platform="Tracking",
    title="GA4 now shows how your pages perform in AI Overviews and AI Mode",
    seo_title="GA4 Generative AI Report: AI Overviews and AI Mode Metrics (Dec 2026)",
    description="Google Analytics added a Generative AI report on December 10, 2026. It shows impressions, clicks and CTR for each page in AI Overviews and AI Mode, by country and device, for properties linked to Search Console.",
    image=None,
    takeaways=[
      "Google Analytics added a Generative AI report on December 10, 2026, showing how your website performs in AI Overviews and AI Mode in Google Search.",
      "It shows impressions, clicks and CTR for each page, with country and device breakdowns.",
      "You need to link your Search Console property to Google Analytics to see it.",
      "The AI metrics aren't combined with GA4 metrics such as sessions or key events, so you can't see what those visitors did next.",
    ],
    body="""
<h2>What's new</h2>
<p>Google's <b>What's new in Google Analytics</b> page has an entry dated December 10, 2026 titled “Google Search Generative AI metrics in Google Analytics”. It says: “You can now see how your website performs in generative AI features in Google Search (AI Overviews and AI Mode), directly in Google Analytics.”</p>
<p>A new <b>Generative AI pages report</b> shows impressions, clicks and click-through rate (CTR) for each of your pages, with breakdowns by country and device.</p>

<h2>How to see it</h2>
<ol>
<li><b>Link Search Console.</b> Google says: “To see the report, link your Search Console property to Google Analytics.”</li>
<li><b>Open the report.</b> After linking, the Generative AI report appears in the Search Console collection, under Reports &gt; Search Console &gt; Generative AI.</li>
</ol>

<h2>What the report shows</h2>
<table class="tbl">
<tr><th>Item</th><th>Details</th></tr>
<tr><td>Features covered</td><td>AI Overviews and AI Mode in Google Search</td></tr>
<tr><td>Metrics</td><td>Impressions, clicks, CTR</td></tr>
<tr><td>Dimension</td><td>Page (the URL shown or clicked in a generative AI feature)</td></tr>
<tr><td>Breakdowns</td><td>Country and device</td></tr>
<tr><td>Definitions</td><td>Match the Search Console Generative AI performance report</td></tr>
</table>

<h2>The limit</h2>
<p>Google's help page says AI Search metrics are displayed separately and aren't combined with Google Analytics metrics such as active users, sessions or key events. So you can see how often a page was shown and clicked in AI features, but not what those visitors did on your site afterwards.</p>

<h2>Background</h2>
<ul>
<li>Search Console got its own generative AI visibility reports on June 3, 2026, with impressions only.</li>
<li>Since December 9, 2026, the Search Console Search Analytics API can return performance for generative AI features only.</li>
<li>The GA4 report brings the same data into Google Analytics, so you don't need to switch tools.</li>
</ul>

<h2>What this means for marketers</h2>
<ul>
<li><b>Measure AI visibility per page.</b> See which pages appear in AI Overviews and AI Mode, and which ones get clicked.</li>
<li><b>Compare with organic.</b> Put AI impressions and CTR next to your regular organic search reports to see where clicks are shifting.</li>
<li><b>Link Search Console now.</b> If your GA4 property isn't linked yet, it only takes a few minutes.</li>
<li><b>Combine with paid data.</b> Pages that get AI visibility but few clicks can be candidates for paid coverage. Ads can also show in AI Overviews and AI Mode (see <a href="google-ads-exact-phrase-match-ai-overviews-ai-mode.html">our article on exact and phrase match</a>).</li>
</ul>
""",
    faq=[
      ("Can I see AI Overviews traffic in GA4?", "You can see impressions, clicks and CTR per page for AI Overviews and AI Mode in the new Generative AI report, once Search Console is linked. These metrics aren't combined with GA4 sessions or key events."),
      ("Where is the Generative AI report in GA4?", "Under Reports > Search Console > Generative AI, after you link your Search Console property."),
      ("When was the GA4 Generative AI report released?", "Google listed it on December 10, 2026 on the What's new in Google Analytics page."),
      ("Can I see conversions from AI Overviews in GA4?", "Not in this report. Google says AI Search metrics aren't combined with GA4 metrics such as sessions or key events."),
    ],
    sources=[
      ("Google Analytics Help: What's new in Google Analytics (December 10, 2026)", "https://support.google.com/analytics/answer/9164320"),
      ("PPC Land: Google Analytics shows AI search clicks, but not what visitors did next", "https://ppc.land/google-analytics-shows-ai-search-clicks-but-not-what-visitors-did-next/"),
    ],
),
dict(
    slug="chatgpt-ads-ask-brand-button-max-cpc-retirement",
    date="2026-12-14",
    modified="2026-12-14",
    platform="ChatGPT Ads",
    title="ChatGPT Ads adds an “Ask [brand]” button, and Max CPC retires in January",
    seo_title="ChatGPT Ads “Ask [brand]” Button, Feeds in ChatGPT and Max CPC Retirement",
    description="OpenAI told ChatGPT Ads advertisers about four updates: an “Ask [brand] a question” button on Business Agent ads, shareable agent links, product feed setup inside ChatGPT, and the retirement of Max Bid and Max CPC the week of January 4, 2027.",
    image=None,
    takeaways=[
      "Ads with a Business Agent now show an “Ask [brand] a question” button below the ad. Clicking the ad itself still goes to the website.",
      "A published Business Agent can be shared through a direct link, without running an ad campaign.",
      "Product feeds can be set up inside ChatGPT with the Ads Manager plugin, by CSV upload, hosted feed URL or SFTP.",
      "Max Bid and Max CPC retire the week of January 4, 2027. New campaigns already use Target CPA or Target CPC.",
    ],
    body="""
<h2>What OpenAI announced</h2>
<p>OpenAI emailed ChatGPT Ads advertisers four updates, which Search Engine Roundtable published on December 10, 2026 and Search Engine Land covered the same week.</p>

<h2>1. A new “Ask [brand] a question” button</h2>
<p>Ads that carry a Business Agent now include an <b>“Ask [brand] a question”</b> button below the ad. It starts a conversation with the brand's agent, while a click on the ad itself still takes people to the website.</p>
<p>To use the layout, agent chats must be enabled in a conversion campaign. Businesses that published their agent through Business Hub must first connect their Business Profile to their Ads Manager account. For the full setup, see our guide to <a href="chatgpt-ads-sponsored-business-agent-start-chat.html">Sponsored Business Agents</a>.</p>

<h2>2. Shareable Business Agent links</h2>
<p>A published Business Agent can now be shared through a direct link, so a brand can send people to its agent from its website, emails or social posts. OpenAI's email said: “You do not need to be running an ad campaign to have this feature.”</p>

<h2>3. Product feeds inside ChatGPT</h2>
<p>Advertisers can set up product feeds without leaving ChatGPT, using the Ads Manager plugin. Feeds can be added by CSV upload, a hosted feed URL or SFTP, and ChatGPT can help check feed imports.</p>

<h2>4. Max Bid and Max CPC retire the week of January 4</h2>
<p>OpenAI repeated that the Max Bid and Max CPC bidding strategies retire the week of January 4, 2027. Since November 9, 2026, new conversion campaigns use Target CPA and new click campaigns use Target CPC.</p>

<h2>What advertisers should do</h2>
<ul>
<li><b>Move bidding before January 4.</b> Switch campaigns still on Max Bid or Max CPC to Target CPA or Target CPC, and give them time to learn before the cut-off.</li>
<li><b>Test the agent button.</b> If you run a Business Agent, check how the new layout affects clicks to your site versus chats.</li>
<li><b>Use the share link.</b> The agent link can work on your own site and emails, with no ad spend.</li>
<li><b>Keep your feed clean.</b> With feeds managed inside ChatGPT, check imports for errors in titles, prices and availability.</li>
</ul>
<p>More ChatGPT Ads news: <a href="chatgpt-ads-3-billion-run-rate-cyber-monday.html">the $3B run rate</a> and <a href="chatgpt-ads-reach-frequency-metrics.html">Reach and Frequency metrics</a>.</p>
""",
    faq=[
      ("What is the “Ask [brand] a question” button in ChatGPT Ads?", "It appears below ads that carry a Business Agent and starts a chat with the brand's agent. Clicking the ad itself still goes to the website."),
      ("When do Max Bid and Max CPC retire in ChatGPT Ads?", "The week of January 4, 2027. Campaigns should move to Target CPA or Target CPC."),
      ("Do I need to run ads to share my Business Agent?", "No. OpenAI said: “You do not need to be running an ad campaign to have this feature.”"),
      ("How can I set up a product feed in ChatGPT?", "With the Ads Manager plugin inside ChatGPT, by CSV upload, hosted feed URL or SFTP."),
    ],
    sources=[
      ("Search Engine Land: ChatGPT Ads expands Business Agents and simplifies product feed management", "https://searchengineland.com/chatgpt-ads-expands-business-agents-and-simplifies-product-feed-management-504215"),
      ("OpenAI Help Center: Setting up a Sponsored Business Agent in Ads Manager", "https://help.openai.com/en/articles/20001651-setting-up-a-sponsored-business-agent-in-ads-manager"),
    ],
),
dict(
    slug="google-rebuilding-search-ads-ai-early-research-pilot",
    date="2026-12-14",
    modified="2026-12-14",
    platform="Google Ads",
    title="Google is rebuilding search ads for AI and piloting ads for early research",
    seo_title="Google Rebuilding Search Ads for AI: Nick Fox on the Early Research Ads Pilot",
    description="Google's Nick Fox said Google is piloting ads for early research questions in Search and rebuilding its search ads for AI, rather than placing today's formats inside AI answers. Here is what was said and what is still unknown.",
    image=None,
    takeaways=[
      "Nick Fox, Google's SVP of Knowledge and Information, said at Fortune Brainstorm AI on December 7, 2026 that Google started piloting ads for early research questions in Search in the past couple of weeks.",
      "He said the pilot is in “early stages” and that AI search is entering a second phase, monetization, which will take time.",
      "Fox said Google is rebuilding search ads for AI rather than placing standard ads inside AI answers.",
      "Not confirmed: Google has published no documentation, markets, advertisers or pricing for the pilot.",
    ],
    body="""
<h2>What Nick Fox said</h2>
<p>Nick Fox, Google's senior vice president of Knowledge and Information, spoke at <b>Fortune Brainstorm AI</b> in San Francisco on December 7, 2026. He said Google started piloting ads for early research questions in Search in the past couple of weeks, and that the pilot is in “early stages”.</p>
<p>Fox said Google has never really had a search ad product built for this earlier, research stage of the journey. He described Google's move to AI search in two phases: first the user side, and now a monetization phase that will take time.</p>

<h2>Rebuilding, not bolting on</h2>
<p>Fox said Google won't simply place today's search ads inside AI answers and hope for the best. Instead, it is rebuilding its search ads for AI search. He repeated the point in a post on X on December 8.</p>

<h2>A note on the name</h2>
<p>Some early reports called the pilot “discovery ads”. Search Engine Journal corrected its report on December 8: “discovery ads” was Fox's description of the pilot, not a Google product name.</p>

<h2>What is not confirmed</h2>
<ul>
<li>Google has published no official documentation of the pilot.</li>
<li>No markets, participating advertisers, formats or pricing have been shared.</li>
</ul>

<h2>What already exists</h2>
<p>Existing Search, Shopping and Performance Max campaigns are already eligible to serve ads in AI Overviews and AI Mode. Exact and phrase match keywords can also serve there for queries with direct commercial intent (see <a href="google-ads-exact-phrase-match-ai-overviews-ai-mode.html">our article</a>). Separately, a Google DeepMind job listing describes plans to <a href="google-gemini-app-ads-deepmind-job-listing.html">bring advertising to the Gemini app</a>.</p>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Search is moving up the funnel.</b> Ads for early research questions would reach people before they know which product they want.</li>
<li><b>Prepare your feeds and assets.</b> AI formats rely on product data, images and landing pages more than on keyword lists.</li>
<li><b>Test broad match and AI Max.</b> These already reach longer, exploratory questions in AI Overviews and AI Mode.</li>
<li><b>Wait for details.</b> Don't change strategy for a pilot with no public format or rollout yet.</li>
</ul>
""",
    faq=[
      ("Is Google testing ads for early research queries?", "Yes. Nick Fox said on December 7, 2026 that Google started piloting ads for early research questions in Search in the past couple of weeks. The pilot is in early stages."),
      ("Are “discovery ads” a new Google Ads product?", "No product with that name has been announced. Search Engine Journal clarified that “discovery ads” was Fox's description of the pilot, not a product name."),
      ("Can advertisers join the pilot?", "Google hasn't shared how advertisers are selected, or any markets or pricing."),
      ("Can my ads already show in AI Overviews and AI Mode?", "Yes. Existing Search, Shopping and Performance Max campaigns are eligible by default."),
    ],
    sources=[
      ("PPC Land: Google pilots Search ads for people who are just looking, Nick Fox says", "https://ppc.land/google-pilots-search-ads-for-people-who-are-just-looking-nick-fox-says/"),
      ("Search Engine Journal: Google tests ads for early research questions in Search", "https://www.searchenginejournal.com/google-nick-fox-discovery-ads-pilot/600671/"),
    ],
),
dict(
    slug="youtube-ads-checkout-google-pay-demand-gen-pmax",
    date="2026-12-14",
    modified="2026-12-14",
    platform="Google Ads",
    title="YouTube ads now have built-in checkout with Google Pay (US)",
    seo_title="YouTube Ads Checkout with Google Pay: Demand Gen and PMax (US, Dec 2026)",
    description="Google made checkout in YouTube ads, powered by the Universal Commerce Protocol (UCP), generally available in the US on mobile and connected TVs. Shoppers pay with Google Pay in Demand Gen and Performance Max ads, with products from your Merchant Center feed.",
    image=None,
    takeaways=[
      "UCP-powered checkout in YouTube ads is rolling out to general availability in the US, on mobile devices and connected TVs.",
      "Shoppers can buy directly from the ad with Google Pay, without visiting the retailer's website.",
      "It works in Demand Gen and Performance Max campaigns, through Google Ads and Display & Video 360.",
      "Products come from your Google Merchant Center feed, so your feed effectively becomes your YouTube creative.",
    ],
    body="""
<h2>What Google announced</h2>
<p>On December 10, 2026, Google expanded its <b>Universal Commerce Protocol (UCP)</b> to YouTube Ads. Checkout in YouTube ads is rolling out to general availability in the US, on both mobile devices and connected TVs. Ashish Gupta, Google's VP/GM of Merchant Shopping, announced it in a blog post.</p>

<h2>How it works</h2>
<ul>
<li>Shoppers complete purchases directly from the ad using <b>Google Pay</b>, without leaving YouTube.</li>
<li>Checkout is supported in <b>Demand Gen and Performance Max</b> campaigns, through Google Ads and Display & Video 360.</li>
<li>Products come from the advertiser's <b>Google Merchant Center feed</b>, so the ad reflects the current catalog and inventory.</li>
<li>The same checkout is already available in the Gemini app and Google's AI Mode.</li>
</ul>

<h2>Availability</h2>
<table class="tbl">
<tr><th>Topic</th><th>Details</th></tr>
<tr><td>Market</td><td>United States</td></tr>
<tr><td>Screens</td><td>Mobile and connected TV</td></tr>
<tr><td>Campaigns</td><td>Demand Gen and Performance Max (Google Ads and Display & Video 360)</td></tr>
<tr><td>Payment</td><td>Google Pay</td></tr>
<tr><td>Product data</td><td>Google Merchant Center feed</td></tr>
</table>

<h2>What this means for advertisers</h2>
<ul>
<li><b>YouTube becomes a point of sale.</b> A video ad can now take the order, not only drive traffic.</li>
<li><b>Your feed is your creative.</b> Titles, images, prices and stock from Merchant Center are what viewers see. Fix errors and disapprovals first.</li>
<li><b>Check measurement.</b> Purchases that happen inside the ad don't pass through your website, so review how they show up in your reporting.</li>
<li><b>US only for now.</b> Advertisers outside the US should keep an eye on future expansion.</li>
</ul>
""",
    faq=[
      ("Can people buy directly from YouTube ads?", "Yes, in the US. UCP-powered checkout lets shoppers pay with Google Pay directly from YouTube ads on mobile and connected TVs."),
      ("Which campaigns support YouTube ads checkout?", "Demand Gen and Performance Max, through Google Ads and Display & Video 360."),
      ("Where do the products in the ad come from?", "From the advertiser's Google Merchant Center feed, reflecting current catalog and inventory."),
      ("Is YouTube ads checkout available outside the US?", "Not yet. The general availability rollout covers the US."),
    ],
    sources=[
      ("Search Engine Land: Google brings direct checkout to YouTube Ads and expands ecommerce integrations", "https://searchengineland.com/google-brings-direct-checkout-to-youtube-ads-and-expands-ecommerce-integrations-504145"),
      ("MediaPost: Google places checkout directly inside YouTube ads", "https://www.mediapost.com/publications/article/420003/google-places-checkout-directly-inside-youtube-ads.html"),
    ],
),
dict(
    slug="eu-general-court-meta-behavioural-ads-consent-ruling",
    date="2026-12-14",
    modified="2026-12-14",
    platform="Meta Ads",
    title="EU court upholds the ban on Meta's behavioural ads without consent",
    seo_title="EU General Court Upholds Meta Behavioural Ads Ban (Case T-8/24, Dec 2026)",
    description="On December 9, 2026 the EU General Court dismissed Meta's challenge in Case T-8/24 and upheld the 2023 EDPB decision that bars Meta from using Facebook and Instagram data for behavioural ads on the basis of contract or legitimate interest.",
    image=None,
    takeaways=[
      "The EU General Court dismissed Meta's case T-8/24 on December 9, 2026 and upheld the European Data Protection Board's urgent binding decision of October 27, 2023.",
      "The decision bars Meta from relying on contract or legitimate interest to process Facebook and Instagram data for behavioural advertising in the EEA.",
      "The 2023 order is what pushed Meta to its pay-or-consent model in Europe.",
      "Meta can still appeal to the Court of Justice on points of law.",
    ],
    body="""
<h2>What the court decided</h2>
<p>On December 9, 2026, the <b>General Court of the European Union</b> dismissed Meta's challenge in Case T-8/24, Meta Platforms Ireland v European Data Protection Board. It upheld the EDPB's urgent binding decision of October 27, 2023.</p>
<p>That decision bars Meta from relying on its user contract or its own legitimate interests to process Facebook and Instagram data for behavioural advertising. It has applied across the European Economic Area since November 2023.</p>
<p>In its press release, the court said that users of Facebook and Instagram “could not reasonably expect Meta to massively collect their data and track their behavior to offer them targeted advertising without their consent.” It also found the EDPB's urgent intervention justified.</p>

<h2>Background</h2>
<table class="tbl">
<tr><th>When</th><th>What happened</th></tr>
<tr><td>September 26, 2023</td><td>Norway's data protection authority asks the EDPB for an urgent binding decision</td></tr>
<tr><td>October 27, 2023</td><td>The EDPB adopts the decision, applying across the EEA</td></tr>
<tr><td>November 2023</td><td>Meta moves to its pay-or-consent model in Europe</td></tr>
<tr><td>December 9, 2026</td><td>The General Court dismisses Meta's challenge</td></tr>
</table>

<h2>What happens next</h2>
<p>General Court judgments can be appealed to the Court of Justice of the EU on points of law. Meta hasn't said publicly whether it will appeal.</p>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Nothing changes overnight.</b> The ruling confirms rules that have applied since late 2023.</li>
<li><b>EU targeting signals stay limited.</b> Behavioural ads in the EEA depend on users who consent, so expect smaller pools of personal signals.</li>
<li><b>First-party data matters more.</b> A solid Conversions API setup with consented first-party data helps Meta's delivery and measurement.</li>
<li><b>Broad targeting and creative do more of the work.</b> With fewer signals, strong creative and broad audiences matter more in Europe.</li>
</ul>
""",
    faq=[
      ("What did the EU General Court decide about Meta?", "On December 9, 2026 it dismissed Meta's challenge (Case T-8/24) and upheld the EDPB's 2023 decision barring Meta from using contract or legitimate interest as the legal basis for behavioural ads based on Facebook and Instagram data."),
      ("Does this change Meta ads in Europe right away?", "No. The ruling confirms a decision that has applied across the EEA since November 2023."),
      ("Can Meta appeal?", "Yes. General Court judgments can be appealed to the Court of Justice of the EU on points of law."),
      ("What should advertisers do?", "Keep a strong Conversions API setup with consented first-party data, and rely more on broad targeting and creative in the EEA."),
    ],
    sources=[
      ("The Next Web: Meta loses EU court fight over ban on its targeted advertising", "https://thenextweb.com/news/meta-loses-eu-court-targeted-advertising-ban"),
      ("PPC Land: Meta loses EU court fight on ad data", "https://ppc.land/meta-loses-eu-court-fight-on-ad-data-as-claude-climbs-googles-2026-lists/"),
    ],
),
dict(
    slug="ga4-multi-source-event-deduplication-transaction-id",
    date="2026-12-14",
    modified="2026-12-14",
    platform="Tracking",
    title="GA4 now deduplicates purchases from tags and uploads by transaction ID",
    seo_title="GA4 Multi-Source Event Deduplication by Transaction ID (Dec 2026)",
    description="Google Analytics now reconciles purchases uploaded through data import or server-to-server with purchases from website tags and SDKs, using transaction IDs, so the same sale isn't counted twice.",
    image=None,
    takeaways=[
      "Google's release note of December 11, 2026 says multi-source event deduplication using transaction IDs is now available in Google Analytics.",
      "Purchases uploaded through data import or server-to-server are matched to tag and SDK events by transaction ID, preventing duplicate counts.",
      "The transaction ID must match exactly. Never send an empty transaction ID.",
      "Events named exactly “refund” are excluded from this deduplication.",
    ],
    body="""
<h2>What changed</h2>
<p>Google's <b>What's new in Google Analytics</b> page lists a release on December 11, 2026 called “Multi-source event deduplication”. Google says: “Support for multi-source event deduplication using transaction IDs is now available in Google Analytics.”</p>
<p>When you upload purchase events using data import or server-to-server solutions, unique transaction IDs reconcile that data with events collected from your website tags or SDKs. Matching transaction IDs prevent duplicate counts in your reports.</p>

<h2>Why it matters</h2>
<p>Many businesses send purchases to GA4 from more than one place: the website tag, plus a CRM upload or a server-side integration that catches orders the tag missed. Without deduplication, the same order could be counted twice and revenue looks higher than it is.</p>

<h2>Rules to know</h2>
<ul>
<li><b>Use the same transaction ID everywhere.</b> The ID sent from your server or CRM must match the one on the website exactly.</li>
<li><b>Never send an empty transaction ID.</b> Google's help page warns that GA4 deduplicates all purchase events with an empty transaction_id against each other.</li>
<li><b>Refunds are excluded.</b> According to Google's documentation, standard refund events (where the event name is exactly “refund”) are excluded from multi-source deduplication.</li>
<li><b>Web streams.</b> Google's existing help page notes that transaction ID deduplication works for data collected through web streams, not app streams.</li>
</ul>

<h2>What to check now</h2>
<ul>
<li><b>Audit your transaction IDs.</b> Compare the IDs sent by your tag and by your server or CRM for the same orders.</li>
<li><b>Recheck revenue.</b> If you send purchases from several sources, your GA4 revenue may drop to the real number. That's a fix, not a loss.</li>
<li><b>Tell your team.</b> A change in reported revenue after December 11 may come from deduplication, not performance.</li>
</ul>
<p>Need help with tracking? See our guide to <a href="gtm-tracking-implementation-with-claude.html">GTM tracking for Google Ads, Meta and GA4</a>.</p>
""",
    faq=[
      ("What is multi-source event deduplication in GA4?", "It reconciles purchases uploaded through data import or server-to-server with purchases from website tags and SDKs, using transaction IDs, so the same sale isn't counted twice."),
      ("When was it released?", "Google listed it on December 11, 2026 on the What's new in Google Analytics page."),
      ("What do I need for it to work?", "A unique transaction ID that matches exactly across your tag and your uploads or server-side events."),
      ("Are refunds deduplicated?", "No. Events named exactly “refund” are excluded from multi-source deduplication."),
    ],
    sources=[
      ("Google Analytics Help: What's new in Google Analytics (December 11, 2026)", "https://support.google.com/analytics/answer/9164320"),
      ("Google Analytics Help: Minimize duplicate key events with transaction IDs", "https://support.google.com/analytics/answer/12313109"),
      ("PPC Land: Google Analytics drops duplicate purchases across tags and uploads", "https://ppc.land/google-analytics-drops-duplicate-purchases-across-tags-and-uploads/"),
    ],
),
dict(
    slug="microsoft-ads-copilot-audience-generation-available",
    date="2026-12-13",
    modified="2026-12-13",
    platform="Microsoft Ads",
    title="Microsoft Ads: Copilot now builds audiences from a plain-language description",
    seo_title="Microsoft Ads Copilot Audience Generation: Now Available in 6 Markets (Dec 2026)",
    description="Microsoft Advertising's Copilot audience generation, which turns a plain-language customer description into Audience ads targeting, is now reported live in the UK, Ireland, Australia, Canada, New Zealand and India. US pilot sign-ups are open until January.",
    image=None,
    takeaways=[
      "Copilot audience generation lets advertisers describe their ideal customer in plain language and turns that into ready-to-use audience targeting.",
      "It is reported live for all advertisers in the UK, Ireland, Australia, Canada, New Zealand and India. In the US, pilot sign-ups are open until January.",
      "It works with Audience ads only for now. Add a landing page URL and Copilot suggests a starting prompt you can edit.",
      "You can review and edit the generated targeting or switch to manual targeting at any time. It isn't available for restricted categories such as gambling, adult content, health and wellness, and pharmaceuticals.",
    ],
    body="""
<h2>What's new</h2>
<p>Microsoft Advertising's <b>Copilot audience generation</b> is now available to all advertisers in the UK, Ireland, Australia, Canada, New Zealand and India, according to PPC News Feed (December 11, 2026). In the US, pilot sign-ups are open until January. Microsoft hasn't published a blog post about the wider launch yet, so we'll update this article if more details come out.</p>
<p>The feature turns a plain-language description of your ideal customer into audience targeting you can use straight away.</p>

<h2>How it works</h2>
<ol>
<li><b>Describe your audience.</b> In an Audience campaign, describe your ideal customer in plain language. An illustrative example (ours, not Microsoft's): “small business owners in the UK looking for accounting software”.</li>
<li><b>Or start from your landing page.</b> Add a landing page URL and Copilot suggests a starting prompt, which you can refine before you click Generate.</li>
<li><b>Review the targeting.</b> Copilot generates the audience targeting. You can review and edit it, choose what to activate, or switch to manual targeting at any time. Using the Copilot audience is optional.</li>
<li><b>Track results.</b> Reporting for the Copilot audience appears in the Audiences tab. API users can access existing Copilot audiences in the Audience library.</li>
</ol>

<h2>Availability and limits</h2>
<table class="tbl">
<tr><th>Topic</th><th>Details</th></tr>
<tr><td>Live markets</td><td>UK, Ireland, Australia, Canada, New Zealand, India</td></tr>
<tr><td>United States</td><td>Pilot sign-ups open until January</td></tr>
<tr><td>Campaign types</td><td>Audience ads only for now; more types are planned</td></tr>
<tr><td>Not available for</td><td>Restricted categories and sensitive verticals, including gambling, adult content, health and wellness, and pharmaceuticals</td></tr>
</table>

<h2>How we got here</h2>
<table class="tbl">
<tr><th>When</th><th>Status</th></tr>
<tr><td>April 2026</td><td>Microsoft introduces Audience generation, “our AI-powered audience assistant that helps advertisers express audience attributes using natural language”, in pilot in the US and Canada for Audience ads.</td></tr>
<tr><td>September 2026</td><td>Closed beta for Audience campaigns in the US, Canada, the UK and Australia.</td></tr>
<tr><td>December 2026</td><td>Available to all advertisers in six markets; US pilot sign-ups open until January.</td></tr>
</table>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Faster audience setup.</b> Turning a customer brief into targeting takes minutes instead of hand-picking segments.</li>
<li><b>Test it against manual targeting.</b> Run a Copilot audience next to your manual setup in the same Audience campaign structure and compare CPA or ROAS.</li>
<li><b>Write specific prompts.</b> The more specific the description (who, where, what they need), the more useful the targeting is likely to be. Always review what Copilot selects before you launch.</li>
<li><b>Check your vertical.</b> If you're in a restricted category, the feature isn't available to you.</li>
</ul>
<p>For more Microsoft Ads news, see our articles on <a href="microsoft-ads-automated-bidding-upgrade.html">the automated bidding upgrade</a> and <a href="microsoft-advertising-pinterest-integration.html">the Pinterest integration</a>.</p>
""",
    faq=[
      ("What is Copilot audience generation in Microsoft Ads?", "It is a Copilot feature that turns a plain-language description of your ideal customer into audience targeting for Audience ads."),
      ("Where is Copilot audience generation available?", "It is reported live for all advertisers in the UK, Ireland, Australia, Canada, New Zealand and India. In the US, pilot sign-ups are open until January."),
      ("Which campaigns support it?", "Audience ads only for now. More campaign types are planned."),
      ("Can I edit the audience Copilot creates?", "Yes. You can review and edit the generated targeting, choose what to activate, or switch to manual targeting at any time."),
      ("Is it available for every industry?", "No. It isn't available for restricted categories and sensitive verticals such as gambling, adult content, health and wellness, and pharmaceuticals."),
    ],
    sources=[
      ("PPC News Feed: Microsoft's Copilot audience generation is now generally available", "https://ppcnewsfeed.com/ppc-news/2026-12/microsoft-copilot-tool-generates-audiences/"),
      ("Microsoft Advertising: An ads ecosystem built for the AI era (April 2026)", "https://about.ads.microsoft.com/en/blog/post/april-2026/an-ads-ecosystem-built-for-the-ai-era"),
      ("PPC News Feed: Microsoft Advertising tests Copilot audience generation (September 2026)", "https://ppcnewsfeed.com/ppc-news/2026-09/microsoft-advertising-tests-copilot-audience-generation/"),
    ],
),
dict(
    slug="google-ads-ai-max-feature-performance-search-insights",
    date="2026-12-12",
    modified="2026-12-12",
    platform="Google Ads",
    title="Google Ads now shows how each AI Max feature performs",
    seo_title="AI Max Feature Performance Breakdown in Search Insights (Google Ads, Dec 2026)",
    description="Google Ads Search insights now breaks the Google AI row down by AI Max feature: search term matching, text customization and final URL expansion, alone, in pairs and all three together, with clicks, cost, conversions and ROAS.",
    image=None,
    takeaways=[
      "In Insights and reports > Search insights, the Performance card has an expandable “Google AI” row (labelled “AI Max” in Search-only views).",
      "Expanding it shows seven buckets: each AI Max feature alone, each pair, and all 3 features together.",
      "Metrics include impressions, clicks, CTR, CPC, cost, conversions, conversion rate, conversion value and ROAS.",
      "The breakdown shows contribution, not incrementality. Use experiments to prove whether AI Max drives conversions you wouldn't otherwise get.",
    ],
    body="""
<h2>What's new</h2>
<p>Google Ads has added more granular AI performance reporting to the <b>Search insights</b> report. Advertisers can now see how individual AI Max features, and combinations of them, contribute to campaign performance. Search Engine Land reported the update on December 11, 2026, after it was spotted in accounts by a paid search specialist, and Google's help page for Search insights describes the breakdown.</p>

<h2>Where to find it</h2>
<ol>
<li>In Google Ads, go to <b>Insights and reports &gt; Search insights</b>.</li>
<li>At the top of the report, the <b>Performance</b> card splits metrics into “All” and “Google AI”. For Search-only views, the label is “AI Max”.</li>
<li>Expand the <b>Google AI</b> row to see the feature breakdown. ROAS is available under “Columns”.</li>
</ol>

<h2>The seven feature buckets</h2>
<table class="tbl">
<tr><th>Bucket</th><th>What it isolates</th></tr>
<tr><td>Search term matching only</td><td>Traffic from AI Max matching new search terms, with no AI-modified text or URL</td></tr>
<tr><td>Text customization only</td><td>Impressions where Google AI customized the ad text</td></tr>
<tr><td>Final URL expansion only</td><td>Impressions where Google AI sent people to a different landing page</td></tr>
<tr><td>Search term matching + Text customization</td><td>Both features on the same impression</td></tr>
<tr><td>Search term matching + Final URL expansion</td><td>Both features on the same impression</td></tr>
<tr><td>Text customization + Final URL expansion</td><td>Both features on the same impression</td></tr>
<tr><td>All 3 features</td><td>Matching, customized text and expanded URL together</td></tr>
</table>
<p>According to Google, an impression counts toward Google AI if any individual element of the ad impression is generated or modified by Google AI, for example a customized headline or an expanded final URL.</p>

<h2>Metrics available</h2>
<ul>
<li>Impressions, clicks and CTR</li>
<li>Average CPC, average CPM and cost</li>
<li>Conversions and conversion rate</li>
<li>Conversion value and conversion value/cost (ROAS)</li>
</ul>

<h2>Which campaigns</h2>
<p>Google says Search insights is currently available for Search campaigns, AI Max for Search campaigns and Performance Max campaigns. For AI Max and Performance Max, the Performance card shows the expandable row for AI-driven traffic.</p>

<h2>What it does not show</h2>
<p>The breakdown shows how each feature contributes to the results you see. It doesn't prove incrementality. It can hint at whether AI features capture new demand or take traffic your keywords would have caught anyway, but controlled experiments are still needed to show whether those conversions would not otherwise have happened.</p>
<p>Google hasn't published rollout details, so the breakdown may not be in every account yet.</p>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Audit each feature.</b> Compare CPA and ROAS per bucket. If final URL expansion only converts poorly, check the landing pages Google picks and use URL exclusions, or turn the feature off.</li>
<li><b>Check text customization.</b> If customized text underperforms, review your brand guidelines and the assets Google generates.</li>
<li><b>Look at the “All 3” bucket.</b> It shows whether AI Max works best as a full package in your account.</li>
<li><b>Prove it with experiments.</b> Use a Google Ads experiment (AI Max on vs. off) before scaling budget based on this report alone.</li>
</ul>
<p>For more on AI Max reporting, see our articles on <a href="google-ai-max-search-term-matchtype.html">the {search_term_matchtype} parameter</a> and <a href="google-ads-exact-phrase-match-ai-overviews-ai-mode.html">exact and phrase match in AI Overviews and AI Mode</a>.</p>
""",
    faq=[
      ("Where can I see AI Max feature performance in Google Ads?", "Go to Insights and reports > Search insights and expand the Google AI row in the Performance card. In Search-only views the row is labelled AI Max."),
      ("Which AI Max features are broken down?", "Search term matching, text customization and final URL expansion: each alone, each pair, and all 3 features together."),
      ("What metrics does the breakdown show?", "Impressions, clicks, CTR, average CPC, average CPM, cost, conversions, conversion rate, conversion value and conversion value/cost (ROAS)."),
      ("Does the breakdown prove AI Max is incremental?", "No. It shows how each feature contributes to results, not whether those conversions would have happened anyway. Use experiments for that."),
      ("Which campaigns does Search insights cover?", "Google says Search insights is currently available for Search campaigns, AI Max for Search campaigns and Performance Max campaigns."),
    ],
    sources=[
      ("Google Ads Help: About the Search insights report", "https://support.google.com/google-ads/answer/18986070"),
      ("Search Engine Land: Google Ads adds AI feature performance breakdowns to Search Insights", "https://searchengineland.com/google-ads-adds-ai-feature-performance-breakdowns-to-search-insights-504222"),
    ],
),
dict(
    slug="chatgpt-ads-sponsored-business-agent-start-chat",
    date="2026-12-10",
    modified="2026-12-10",
    platform="ChatGPT Ads",
    title="ChatGPT ads can now open a chat with your brand's AI agent",
    seo_title="ChatGPT Ads Sponsored Business Agents: “Start chat” Setup Guide (Dec 2026)",
    description="OpenAI's new help guide explains how to build a Sponsored Business Agent in Ads Manager and add a “Start chat” button to ChatGPT ads. Conversion optimization campaigns only, rolling out to eligible advertisers over the coming weeks. Advertisers get aggregated insights, not transcripts.",
    image="chatgpt-ads-enable-agent-chats.png",
    shot_label="ChatGPT Ads Manager",
    caption="ChatGPT Ads Manager: the new “Enable agent chats” setting in campaign settings",
    takeaways=[
      "A Sponsored Business Agent lets people start a chat from an eligible ad in ChatGPT, ask about your products or services, compare options or follow a link to your website.",
      "You build the agent in Ads Manager (Business agent > Agent builder), then turn on “Enable agent chats” in a campaign with the Conversion optimization objective.",
      "The ad shows two buttons: “Start chat” and “Visit site”. There is no separate charge for agent chats or messages.",
      "Advertisers don't receive individual chats or transcripts. Where available, the Insights tab shows patterns such as frequently asked questions.",
      "The feature is rolling out to eligible advertisers over the coming weeks, and access isn't guaranteed.",
    ],
    body="""
<h2>What's new</h2>
<p>OpenAI first announced Sponsored Agents in September 2026 as a test with select advertisers in the United States. Its help guide <b>“Setting up a Sponsored Business Agent in Ads Manager”</b>, revised in December, now explains how advertisers can build the agent themselves in Ads Manager and add it to their campaigns. According to OpenAI, Sponsored Business Agents are rolling out to eligible advertisers in Ads Manager over the coming weeks.</p>
<p>A Sponsored Business Agent lets people start a chat from an eligible ad in ChatGPT. They can ask about your products or services, compare options or follow a link to your website. OpenAI says ads do not influence ChatGPT's answers, and the sponsored conversation is clearly labeled and separate from ChatGPT's own answers.</p>

<h2>How to set it up</h2>
<ol>
<li><b>Open Agent builder.</b> When your ad account has access, go to Business agent &gt; Agent builder in the Ads Manager sidebar.</li>
<li><b>Draft the agent.</b> You can ask the ChatGPT Ads Manager plugin to draft Business info and Guidelines from your website, for example: “Help me create a Sponsored Business Agent for [website URL].” Review the drafts and paste them into their fields, or select “Continue manually”.</li>
<li><b>Business info:</b> describe your offerings, audience and availability, and link to product pages, your privacy policy and support.</li>
<li><b>Guidelines:</b> set the agent's tone, when it should ask questions and what to do when it can't answer. Keep private business information, customer data, passwords and payment details out of both fields.</li>
<li><b>Product feed (optional):</b> for catalog recommendations, select an available product feed and confirm it's indexed.</li>
<li><b>Branding:</b> set the agent name, header color, a one-sentence tagline and optional conversation starters.</li>
<li><b>Test, then publish.</b> Use Preview or “Test in ChatGPT”. Check that recommendations are real options, policy answers and links are correct, and nothing unannounced is presented as confirmed.</li>
<li><b>Add it to a campaign.</b> Choose a campaign with the <b>Conversion optimization</b> objective, turn on <b>“Enable agent chats”</b> and select your published agent. Publishing the agent alone does not start ad delivery.</li>
</ol>

<h2>What users see</h2>
<p>The ad shows two buttons side by side: <b>“Start chat”</b> to ask a question, and <b>“Visit site”</b> to go to your website. The chat is an extra option, not a replacement for the website link.</p>

<h2>Data, insights and billing</h2>
<table class="tbl">
<tr><th>Topic</th><th>What OpenAI says</th></tr>
<tr><td>Metrics</td><td>Impressions and clicks are visible in Ads Manager.</td></tr>
<tr><td>Transcripts</td><td>Advertisers don't receive individual chats or transcripts.</td></tr>
<tr><td>Insights</td><td>Where available, the Insights tab shows patterns such as frequently asked questions. After more than 25 conversations, an insights agent can help explore them.</td></tr>
<tr><td>Billing</td><td>No separate charge for agent chats or individual messages. The campaign setting says agent chats use the same campaign budget as your website ads.</td></tr>
<tr><td>Campaigns</td><td>Only the Conversion optimization objective is eligible.</td></tr>
</table>

<h2>Limitations</h2>
<ul>
<li>You can't bring your own agent or connect your own plugin to a sponsored agent.</li>
<li>Business Hub and Ads Manager settings don't sync yet, so business info and guidelines must be recreated in Agent builder.</li>
<li>Access isn't guaranteed during the rollout. Ads Manager support can confirm whether your account has it.</li>
<li>The guide lists no markets.</li>
</ul>

<h2>What this means for advertisers</h2>
<ul>
<li><b>The agent speaks for your brand.</b> Every answer it gives is your brand talking. Test it hard on prices, policies, stock and edge cases before publishing.</li>
<li><b>Your website content matters more.</b> The agent is drafted from your website and product feed, so outdated pages or feeds lead to wrong answers.</li>
<li><b>Measure on conversions.</b> You won't see the chats themselves, so judge the feature on conversion results in a Conversion optimization campaign, plus the aggregated insights.</li>
<li><b>Use insights as research.</b> Frequently asked questions from the Insights tab can feed your ad copy, landing pages and FAQs.</li>
</ul>
<p>For more on ChatGPT Ads, see our articles on <a href="chatgpt-ads-3-billion-run-rate-cyber-monday.html">the $3B run rate</a> and <a href="chatgpt-ads-reach-frequency-metrics.html">Reach and Frequency metrics</a>.</p>
""",
    faq=[
      ("What is a Sponsored Business Agent in ChatGPT Ads?", "It is an AI agent you build in Ads Manager. People can start a chat with it from an eligible ad in ChatGPT to ask about your products or services, compare options or go to your website."),
      ("How do I add a Start chat button to ChatGPT ads?", "Build and publish an agent in Ads Manager (Business agent > Agent builder), then turn on “Enable agent chats” in a campaign with the Conversion optimization objective and select your agent."),
      ("Can advertisers read the chat transcripts?", "No. Advertisers don't receive individual chats or transcripts. Where available, the Insights tab shows patterns such as frequently asked questions."),
      ("Do agent chats cost extra?", "No. OpenAI says there is no separate charge for agent chats or individual messages. Your campaign billing settings apply."),
      ("Can I use my own AI agent?", "No. You can't bring your own agent or connect your own plugin. The agent is built in Ads Manager's Agent builder."),
      ("Is it available to all advertisers?", "Not yet. Sponsored Business Agents are rolling out to eligible advertisers over the coming weeks, and access isn't guaranteed."),
    ],
    sources=[
      ("OpenAI Help Center: Setting up a Sponsored Business Agent in Ads Manager", "https://help.openai.com/en/articles/20001651-setting-up-a-sponsored-business-agent-in-ads-manager"),
      ("OpenAI: Reimagining advertising with AI (Sponsored Agents announcement)", "https://openai.com/index/reimagining-advertising-with-ai/"),
      ("PPC Land: ChatGPT ads get a Start chat button, but advertisers don't see the chats", "https://ppc.land/chatgpt-ads-get-a-start-chat-button-but-advertisers-dont-see-the-chats/"),
    ],
),
dict(
    slug="google-ads-exact-phrase-match-ai-overviews-ai-mode",
    date="2026-12-08",
    modified="2026-12-08",
    platform="Google Ads",
    title="Exact and phrase match can now show ads inside Google's AI answers",
    seo_title="Exact & Phrase Match Now Eligible in AI Overviews and AI Mode (Google Ads)",
    description="Google's help page now says exact and phrase match keywords on Search are eligible to serve ads inside AI Overviews and AI Mode when a query expresses direct commercial intent. Before, these placements needed broad match or keywordless targeting.",
    image=None,
    takeaways=[
      "Google updated its help page on ads in AI-powered experiences on October 28, 2026: exact and phrase match keywords on Search are now eligible for ads inside AI Overviews and AI Mode.",
      "The condition: the query must express direct commercial intent, such as “pool vacuum cleaners”. Exact and phrase match aren't eligible for contextual matching on broader exploratory questions.",
      "Before, ads inside AI Overviews required broad match keywords or keywordless targeting (Performance Max, AI Max for Search or Dynamic Search Ads).",
      "Google confirmed to Search Engine Roundtable on December 4 that the change is live. Negative keywords, asset pinning and brand exclusions still apply.",
    ],
    body="""
<h2>What changed</h2>
<p>Google's help page <b>“About ads in AI-powered experiences in Google Search”</b> now says: “Exact and phrase match keywords on Search are eligible when a user's query expresses direct commercial intent.” The ads can show in both <b>AI Overviews and AI Mode</b>.</p>
<p>Google rewrote the page on October 28, 2026, the same day it expanded ads in AI Mode to more countries. The announcement linked to the page but didn't mention the match type change. It became widely known after an advertiser spotted it on December 3, and Google confirmed to Search Engine Roundtable on December 4 that the change is live.</p>

<h2>Direct intent vs. exploratory questions</h2>
<p>Google describes two ways ads are matched in AI Overviews and AI Mode:</p>
<ul>
<li><b>Direct matching:</b> when the search itself shows commercial intent, Google matches ads directly to that query. Exact and phrase match are now eligible here.</li>
<li><b>Contextual matching:</b> for longer, exploratory questions, ads are matched to both the query and the AI response. Exact and phrase match are not eligible here.</li>
</ul>
<table class="tbl">
<tr><th>Search</th><th>Type</th><th>Exact &amp; phrase match</th><th>Broad match, AI Max, PMax</th></tr>
<tr><td>“pool vacuum cleaners”</td><td>Direct commercial intent</td><td>Eligible</td><td>Eligible</td></tr>
<tr><td>“why is my pool green and how do I clean it?”</td><td>Exploratory question (contextual matching)</td><td>Not eligible</td><td>Eligible</td></tr>
</table>

<h2>What it was before</h2>
<p>Previously, ads inside AI Overviews required broad match keywords for Search, or keywordless targeting through Performance Max, AI Max for Search or Dynamic Search Ads. Exact and phrase match were excluded, which pushed advertisers who wanted these placements towards broad match and AI Max.</p>

<h2>What stays the same</h2>
<ul>
<li>No new campaign or budget is needed. Existing Search, Shopping and Performance Max campaigns can serve there.</li>
<li>Negative keywords, asset pinning and brand exclusions still apply.</li>
<li>You can't target AI Overviews or AI Mode on their own, or opt out of them while staying on the rest of Search.</li>
<li>Performance from these placements is included in your standard reports and can't be separated out.</li>
</ul>

<h2>Where ads in AI Overviews and AI Mode run</h2>
<p>Ads inside AI Overviews and AI Mode run in English in the US, Australia, Canada, India, Indonesia (AI Overviews only), Kenya, Malaysia, New Zealand, Nigeria, Pakistan (text ads only), the Philippines and Singapore. Ads above or below AI Overviews appear in over 200 countries.</p>

<h2>What is not clear yet</h2>
<ul>
<li>Google doesn't define “direct commercial intent” beyond the pool example.</li>
<li>There are no figures on how often exact and phrase match keywords win these placements.</li>
</ul>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Keyword control reaches AI answers.</b> Tightly controlled exact and phrase match campaigns can now appear inside AI Overviews and AI Mode for clearly commercial searches, without switching to broad match.</li>
<li><b>Broad match and AI Max still own exploratory questions.</b> If you want to show up on longer, research-style questions, you still need broad match, AI Max or Performance Max.</li>
<li><b>Check your search terms.</b> You can't isolate AI placement data, so watch search terms and conversion rates after this change. For more context on match types in AI Max, see our article on <a href="google-ai-max-search-term-matchtype.html">the new {search_term_matchtype} parameter</a>, which shows when an “exact” click was really an AI Max expansion.</li>
</ul>
""",
    faq=[
      ("Can exact match keywords show ads in AI Overviews?", "Yes. Google's help page says exact and phrase match keywords on Search are eligible to serve ads in AI Overviews and AI Mode when a user's query expresses direct commercial intent."),
      ("What is direct commercial intent?", "Google's example is a search like “pool vacuum cleaners”, where the query itself shows buying intent. Google doesn't give a fuller definition."),
      ("Can exact match show on long, exploratory questions in AI Mode?", "No. Exact and phrase match aren't eligible for contextual matching on broader exploratory questions such as “why is my pool green and how do I clean it?”. Broad match, AI Max and Performance Max are."),
      ("Do I need a new campaign for ads in AI Overviews?", "No. Existing Search, Shopping and Performance Max campaigns can serve there. Negative keywords, asset pinning and brand exclusions still apply."),
      ("When did this change?", "Google updated the help page on October 28, 2026 and confirmed to Search Engine Roundtable on December 4, 2026 that the change is live."),
    ],
    sources=[
      ("Google Ads Help: About ads in AI-powered experiences in Google Search", "https://support.google.com/google-ads/answer/18826097"),
      ("Search Engine Roundtable: Google Ads exact & phrase match eligible for AI Overviews & AI Mode", "https://www.seroundtable.com/google-ads-exact-phrase-match-ai-42680.html"),
      ("PPC Land: Google lets exact and phrase match ads into its AI answers", "https://ppc.land/google-lets-exact-and-phrase-match-ads-into-its-ai-answers/"),
    ],
),
dict(
    slug="google-gemini-app-ads-deepmind-job-listing",
    date="2026-12-08",
    modified="2026-12-08",
    platform="Google Ads",
    title="Google is hiring to bring ads to the Gemini app",
    seo_title="Gemini App Ads: What Google's DeepMind Job Listing Reveals (Dec 2026)",
    description="A Google DeepMind job listing seeks a director of engineering to “bring advertising to the Gemini app”, covering intent detection, auction integration and generative creative. Google hasn't confirmed a launch. Here is what is known and what it means for advertisers.",
    image=None,
    takeaways=[
      "A Google DeepMind job listing for a director of engineering says the role will set a multi-year strategy to “bring advertising to the Gemini app”.",
      "The listing covers intent detection across multi-turn conversations, retrieval, auction integration, generative creative rendering and low-latency serving.",
      "After The Bureau of Investigative Journalism contacted Google on December 1, the job title changed from “GeminiApp Ads” to “GeminiApp Monetization”. The description stayed the same.",
      "Not confirmed: Google has announced no launch date, ad formats or markets, and declined to comment directly. Gemini Apps chats are not used to show ads by default today.",
    ],
    body="""
<h2>What the job listing says</h2>
<p>Google DeepMind posted a listing in late November 2026 for a <b>Director, Engineering</b> to build advertising into the standalone Gemini app. The person hired would set and execute a multi-year technical strategy to “bring advertising to the Gemini app”.</p>
<p>According to reports on the listing, the role covers:</p>
<ul>
<li><b>Intent detection:</b> models that identify commercial intent across multi-turn conversations, so the context of a chat helps decide which ads are relevant.</li>
<li><b>Retrieval, ranking and relevance modelling</b> to pick the right ads.</li>
<li><b>Auction integration</b> and low-latency ad serving.</li>
<li><b>Generative creative rendering</b>, meaning ad creative produced or adapted by AI.</li>
<li><b>Advertiser measurement.</b></li>
<li>Safety, policy compliance, transparency and privacy built into the ads pipeline, so sponsored content stays clearly separate from Gemini's own answers.</li>
</ul>
<p>The role is based in Mountain View, asks for 15 years of software engineering experience and lists a pay range of $307,000 to $427,000.</p>

<h2>The title change</h2>
<p>The Bureau of Investigative Journalism (TBIJ) reported the listing on December 1, 2026. After it contacted Google, the job title changed from “Director, Engineering, GeminiApp Ads” to “Director, Engineering, GeminiApp Monetization”. The description itself was not changed. Google declined to comment directly and pointed to earlier remarks from its executives.</p>

<h2>How Google's position has moved</h2>
<table class="tbl">
<tr><th>When</th><th>What Google said</th></tr>
<tr><td>December 2025</td><td>Dan Taylor, VP of Global Ads, responding to an Adweek report: “There are no ads in the Gemini app, and there are no current plans to change that.”</td></tr>
<tr><td>January 2026</td><td>Google DeepMind CEO Demis Hassabis, at Davos: no plans for ads in Gemini.</td></tr>
<tr><td>April 2026</td><td>Chief Business Officer Philipp Schindler: Google is “open-minded about exploring the possibility of ads inside the Gemini app.” Nick Fox, SVP of Knowledge and Information, said he is “not ruling them out”.</td></tr>
<tr><td>Late November 2026</td><td>DeepMind job listing to “bring advertising to the Gemini app”.</td></tr>
</table>

<h2>What is not confirmed</h2>
<ul>
<li>There are <b>no ads in the Gemini app today</b>. A job listing describes plans, not a live product.</li>
<li>Google has not announced a launch date, ad formats, markets or how advertisers would buy them.</li>
<li>Google's Gemini Apps Privacy Hub says Gemini Apps chats are not used to show ads by default.</li>
<li>This is separate from ads in <b>AI Overviews and AI Mode</b> in Google Search, which already exist.</li>
</ul>

<h2>What this means for advertisers</h2>
<ul>
<li><b>Chat-based ads are becoming a real channel.</b> OpenAI says ChatGPT Ads reached a $3 billion annualized run rate on Cyber Monday. If Google follows in Gemini, conversational ads move from one platform to two.</li>
<li><b>Intent from conversations, not keywords.</b> The listing describes reading commercial intent across a whole conversation. That points to targeting closer to AI Max and broad match than to classic exact-match keywords.</li>
<li><b>AI-generated creative.</b> “Generative creative rendering” suggests ads may be assembled from your assets, as in Performance Max and AI Max. Good product data, images and landing pages will matter.</li>
<li><b>No action needed yet.</b> Nothing can be bought today. The useful step now is testing conversational ads where they exist (ChatGPT Ads, ads in AI Mode) and keeping your feeds and assets in good shape.</li>
</ul>
<p>We will update this page if Google confirms ads in the Gemini app.</p>
""",
    faq=[
      ("Are there ads in the Gemini app?", "Not today. A Google DeepMind job listing describes plans to bring advertising to the Gemini app, but Google has not announced a launch."),
      ("What does the Gemini ads job listing say?", "It seeks a director of engineering to set a multi-year strategy to “bring advertising to the Gemini app”, covering intent detection across conversations, retrieval, auction integration, generative creative rendering and low-latency serving."),
      ("Did Google change the job listing?", "Yes. After The Bureau of Investigative Journalism contacted Google on December 1, 2026, the title changed from “GeminiApp Ads” to “GeminiApp Monetization”. The description stayed the same."),
      ("Didn't Google say there would be no ads in Gemini?", "In December 2025 Google said there were “no current plans” for ads in the Gemini app, and Demis Hassabis repeated that in January 2026. In April 2026 Google said it was “open-minded” about exploring ads in the app."),
      ("Are Gemini chats used for ad targeting?", "Google's Gemini Apps Privacy Hub says Gemini Apps chats are not used to show ads by default. The job listing describes using conversation context for future ads, but nothing is live."),
    ],
    sources=[
      ("PPC Land: Google hires to bring ads into the Gemini app", "https://ppc.land/nielsen-splits-in-four-as-google-hires-to-bring-ads-into-the-gemini-app/"),
      ("Android Authority: Google Gemini job listing details plans for ads based on your chats", "https://www.androidauthority.com/google-job-listing-gemini-app-ads-3743703/"),
      ("OfficeChai: A Google DeepMind job posting suggests that ads could be coming to Gemini", "https://officechai.com/ai/gemini-ads-job-posting/"),
      ("Search Engine Roundtable: Google says ads are not coming to the Gemini app (Dec 2025)", "https://www.seroundtable.com/google-ads-gemini-app-40570.html"),
      ("9to5Google: Google DeepMind CEO reiterates 'no plans' for Gemini ads (Jan 2026)", "https://9to5google.com/2026/01/21/google-reiterates-gemini-wont-have-ads/"),
      ("Search Engine Land: Google leaves door open to ads in Gemini", "https://searchengineland.com/google-leaves-door-open-to-ads-in-gemini-471504"),
    ],
),
dict(
    slug="chatgpt-ads-3-billion-run-rate-cyber-monday",
    date="2026-12-07",
    modified="2026-12-07",
    platform="ChatGPT Ads",
    title="ChatGPT Ads hits a $3B annualized run rate, based on Cyber Monday",
    seo_title="ChatGPT Ads $3B Run Rate: What OpenAI's CFO Said (Dec 2026)",
    description="OpenAI CFO Sarah Friar said ChatGPT Ads hit a $3 billion annualized run rate on Cyber Monday, less than a month after reaching $2 billion. The figure is one day of ad sales scaled to a year. Here is what it means for advertisers.",
    image=None,
    takeaways=[
      "OpenAI CFO Sarah Friar said ChatGPT Ads hit a $3 billion annualized run rate, speaking at Axios' AI+ Summit in San Francisco on December 3, 2026.",
      "The figure is based on a single day of ad sales, Cyber Monday, scaled to a full year. Friar said herself she didn't want to oversell it.",
      "It came less than a month after the business reached a $2 billion run rate, and about three months after the $1 billion milestone announced in August.",
      "OpenAI says more than 100,000 advertisers have run campaigns on ChatGPT, and ads are available in around 90 countries.",
    ],
    body="""
<h2>What OpenAI announced</h2>
<p>At Axios' AI+ Summit in San Francisco on December 3, 2026, OpenAI's chief financial officer Sarah Friar said the ChatGPT Ads business had reached a <b>$3 billion annualized run rate</b>.</p>
<p>She qualified the number in the same answer. According to the quote reported by several outlets, Friar said the figure came from Cyber Monday: “it is taking a one day, so I don't wanna oversell it, but we annualized a three billion dollar run rate in less than a month from when we hit two billion.” She added that it will take a bit for that to become a steady run rate.</p>

<h2>What a “run rate” means here</h2>
<p>A run rate takes revenue from a short period and projects it over a full year. It is not revenue already earned. In this case the period is a single day, and Cyber Monday is one of the busiest retail advertising days of the year, so the figure is a peak, not an average.</p>
<p>As a rough guide, a $3 billion yearly pace works out to about $8.2 million of ad revenue per day.</p>

<h2>How fast ChatGPT Ads has grown</h2>
<table class="tbl">
<tr><th>Milestone</th><th>When</th><th>Source</th></tr>
<tr><td>Ads launch in ChatGPT</td><td>February 2026</td><td>OpenAI</td></tr>
<tr><td>$1B annualized run rate, “in less than 200 days after launch”</td><td>August 2026</td><td>OpenAI</td></tr>
<tr><td>100,000+ advertisers have run campaigns; ads in 89 countries</td><td>October 21, 2026</td><td>OpenAI</td></tr>
<tr><td>$2B annualized run rate</td><td>Less than a month before Cyber Monday</td><td>Sarah Friar, Axios AI+</td></tr>
<tr><td>$3B annualized run rate (Cyber Monday, one day)</td><td>Announced December 3, 2026</td><td>Sarah Friar, Axios AI+</td></tr>
</table>

<h2>The advertiser numbers, read carefully</h2>
<p>OpenAI's own wording is that over 100,000 advertisers <b>have run campaigns</b> on ChatGPT. That counts everyone who has ever launched a campaign, not how many advertise today or how much they spend. For comparison, The Information reported about 60,000 active advertisers in early October, citing New Street Research.</p>
<p>On October 21 OpenAI expanded ChatGPT Ads to 26 new countries, for a total of 89. Reports after the Axios event put the count at 90.</p>

<h2>What this means for advertisers</h2>
<ul>
<li><b>ChatGPT is now a real ad channel.</b> Even as a one-day peak, the figure shows that advertisers spent heavily on ChatGPT during the biggest shopping period of the year.</li>
<li><b>Treat the $3B as a peak.</b> The steady pace is lower. The Cyber Monday number tells you about demand during peak retail, not your average CPC or competition on a normal week.</li>
<li><b>Test early and measure properly.</b> If you sell online, a small, well-tracked test is the sensible way to find out whether ChatGPT Ads works for your margins. Use the platform's reporting (including the new Reach and Frequency metrics) and compare it against your own conversion data.</li>
<li><b>Expect more competition.</b> With more advertisers joining every month, early auction prices may not last.</li>
</ul>
""",
    faq=[
      ("How much revenue does ChatGPT Ads make?", "OpenAI CFO Sarah Friar said on December 3, 2026 that ChatGPT Ads hit a $3 billion annualized run rate. That number is Cyber Monday ad sales projected over a full year, not revenue already earned."),
      ("Is the $3 billion figure a yearly revenue number?", "No. It is a run rate based on a single day, Cyber Monday. Friar said herself that it will take a bit for that to become a steady run rate."),
      ("How many advertisers use ChatGPT Ads?", "OpenAI said on October 21, 2026 that more than 100,000 advertisers have run campaigns on ChatGPT. That includes everyone who has ever run a campaign, not only active advertisers."),
      ("In how many countries are ChatGPT Ads available?", "OpenAI listed 89 countries after its October 21, 2026 expansion. Reports after the Axios AI+ Summit in December put the figure at 90."),
      ("When did ChatGPT Ads launch?", "Ads launched in ChatGPT in February 2026. OpenAI said the business passed a $1 billion run rate in less than 200 days after launch."),
    ],
    sources=[
      ("Search Engine Land: ChatGPT Ads hits $3 billion annualized revenue run rate", "https://searchengineland.com/chatgpt-ads-hits-3-billion-annualized-revenue-run-rate-503815"),
      ("The Next Web: ChatGPT ads hit a $3bn run rate on Cyber Monday, OpenAI's CFO says", "https://thenextweb.com/news/chatgpt-ads-3bn-run-rate-cyber-monday-friar"),
      ("OpenAI: ChatGPT Ads expands to 26 new countries as over 100,000 advertisers have used the platform", "https://openai.com/index/chatgpt-ads-expands-26-new-countries/"),
      ("OpenAI: Expanding access to AI with ChatGPT Ads", "https://openai.com/index/expanding-access-to-ai-with-chatgpt-ads/"),
      ("AdExchanger: ChatGPT Ads is expanding to new markets", "https://www.adexchanger.com/marketers/chatgpt-ads-is-expanding-to-new-markets-and-exploring-new-ad-formats"),
    ],
),
  dict(
    slug="performance-max-image-extraction-default-december-2026",
    date="2026-12-07",
    modified="2026-12-07",
    platform="Google Ads",
    title="New Performance Max campaigns now use images from your website by default",
    seo_title="PMax Image Extraction On by Default from December 4, 2026: What Changed & How to Opt Out",
    description="Since December 4, 2026, image extraction is on by default for new Performance Max campaigns, even when dynamic images are off at account level. Existing campaigns keep their settings. Here's what changed and how to opt out.",
    image=None,
    takeaways=[
      "Since December 4, 2026, image extraction is on by default for newly created Performance Max campaigns.",
      "The new default applies even when Dynamic Image Extensions are disabled at account level.",
      "Existing Performance Max campaigns keep their current settings.",
      "Advertisers can opt out at campaign level.",
    ],
    body="""
<p>Google announced on the Google Ads Developer Blog on <strong>October 21, 2026</strong> a change to image extraction in Performance Max. Starting <strong>December 4, 2026</strong>, image extraction is enabled by default for <strong>newly created Performance Max campaigns</strong>, in the Google Ads API, the Google Ads UI and Google Ads Editor.</p>

<h2>What changed</h2>
<ul>
  <li><strong>New default:</strong> image extraction, which lets Google use images from your website in your ads, is opted in by default for new Performance Max campaigns.</li>
  <li><strong>Account-level setting no longer decides:</strong> according to Google, the new campaign-level default applies even when Dynamic Image Extensions are disabled at account level. Before, campaigns without their own setting inherited the account-level setting.</li>
  <li><strong>Reach:</strong> Google says extracted images can expand reach across Search, YouTube, Display, Discover, Gmail and Maps.</li>
</ul>

<h2>What stays the same</h2>
<div class="tbl"><table>
  <thead><tr><th>Campaign</th><th>Image extraction</th></tr></thead>
  <tbody>
    <tr><td>New Performance Max campaigns (from Dec 4, 2026)</td><td>On by default, at campaign level</td></tr>
    <tr><td>Existing Performance Max campaigns</td><td>Keep their current configuration</td></tr>
    <tr><td>Existing campaigns with no campaign-level setting</td><td>Still follow the account-level setting</td></tr>
  </tbody>
</table></div>
<p>The account-level setting is found under Campaigns → Assets → More → Account-level automated assets → Advanced settings → Dynamic images.</p>

<h2>How to opt out</h2>
<ul>
  <li><strong>In the Google Ads UI or Editor:</strong> turn image extraction off in the campaign's asset automation settings when you create each new Performance Max campaign.</li>
  <li><strong>In the Google Ads API:</strong> set <code>GENERATE_IMAGE_EXTRACTION</code> to <code>OPTED_OUT</code> in the campaign's <code>asset_automation_settings</code>. Because this field is a list, an update replaces the whole list, so include your other settings, such as <code>TEXT_ASSET_AUTOMATION</code>, to avoid clearing them.</li>
  <li><strong>To audit:</strong> query <code>asset_automation_settings</code> on the campaign resource with GAQL, filtered to Performance Max.</li>
</ul>
""",
    faq=[
      ("Is image extraction on by default in Performance Max?",
       "Yes, for Performance Max campaigns created from December 4, 2026. Existing campaigns keep their current settings."),
      ("Does the account-level Dynamic images setting still apply?",
       "Not for new campaigns: Google says the new campaign-level default applies even when Dynamic Image Extensions are disabled at account level. Existing campaigns without a campaign-level setting still follow the account-level setting."),
      ("How do I turn off image extraction for a new PMax campaign?",
       "Turn it off at campaign level. In the API, set GENERATE_IMAGE_EXTRACTION to OPTED_OUT in the campaign's asset_automation_settings."),
    ],
    sources=[
      ("Google Ads Developer Blog: Upcoming changes to image extraction in Performance Max campaigns starting December 4, 2026 (October 21, 2026)", "https://developers.google.com/ads/blog/posts/2026/10/upcoming-changes-to-image-extraction-in"),
    ],
  ),
  dict(
    slug="microsoft-ads-rsa-headlines-as-sitelinks",
    date="2026-12-07",
    modified="2026-12-07",
    platform="Microsoft Ads",
    title="Microsoft Ads can now show unused RSA headlines as sitelinks",
    seo_title="Microsoft Ads: Unused RSA Headlines Can Now Serve as Sitelinks (Serving Placement Report)",
    description="Microsoft Advertising may now use eligible responsive search ad headlines that aren't serving in the ad as sitelinks pointing to the ad's final URL. Pinned headlines are excluded, and a new Serving Placement breakdown shows headline vs sitelink results.",
    image=None,
    takeaways=[
      "Microsoft Advertising may use eligible RSA headlines that aren't serving in the ad as sitelinks.",
      "These sitelinks point to the ad's final URL.",
      "Pinned headlines are excluded.",
      "A new Serving Placement breakdown in the Asset Performance report separates headline and sitelink results.",
    ],
    body="""
<p>Microsoft Advertising has updated its help page <strong>“About Responsive Search ads”</strong>: <em>“Responsive Search ad headlines can now serve as sitelinks.”</em> According to Microsoft, it <em>“may use eligible, advertiser-provided headlines that aren't serving in your Responsive Search ad as sitelink extensions, giving customers more ways to engage with your ad.”</em> PPC News Feed reported the change on December 3, 2026.</p>

<h2>How it works</h2>
<ul>
  <li><strong>Which headlines:</strong> eligible headlines you wrote for a responsive search ad (RSA) that aren't serving in the ad itself.</li>
  <li><strong>Destination:</strong> the sitelinks point to the ad's final URL, as reported by PPC News Feed.</li>
  <li><strong>Pinned headlines:</strong> Microsoft says pinned headlines won't be used.</li>
</ul>

<h2>How to see the results</h2>
<p>Microsoft says: <em>“To view performance by placement, open the Asset Performance report and use the new Serving Placement breakdown to view headline and sitelink results.”</em></p>

<h2>Similar to Google Ads</h2>
<p>Google Ads introduced a similar feature for RSA headlines in February 2025, according to PPC News Feed.</p>

<h2>What is not stated</h2>
<ul>
  <li>Whether advertisers can opt out.</li>
  <li>Which markets the feature is available in.</li>
  <li>How Microsoft decides which headlines are eligible.</li>
</ul>

<h2>What to check</h2>
<ol>
  <li>Review your RSA headlines: any headline that isn't pinned could appear on its own as a sitelink to the ad's final URL.</li>
  <li>Check the new Serving Placement breakdown in the Asset Performance report to compare headline and sitelink results.</li>
</ol>
""",
    faq=[
      ("Can Microsoft Ads show RSA headlines as sitelinks?",
       "Yes. Microsoft may use eligible headlines that aren't serving in your responsive search ad as sitelink extensions."),
      ("Are pinned headlines used as sitelinks?",
       "No. Microsoft says pinned headlines won't be used."),
      ("Where do these sitelinks link to?",
       "According to PPC News Feed, they point to the ad's final URL."),
      ("How can I see sitelink results from RSA headlines?",
       "Open the Asset Performance report and use the new Serving Placement breakdown to view headline and sitelink results."),
    ],
    sources=[
      ("Microsoft Advertising Help: About Responsive Search ads", "https://help.ads.microsoft.com/#apex/ads/en/60037/0"),
      ("PPC News Feed: Microsoft can now serve unused RSA headlines as sitelinks (December 3, 2026)", "https://ppcnewsfeed.com/ppc-news/2026-12/microsoft-can-now-serve-unused-rsa-headlines-as-sitelinks/"),
    ],
  ),
  dict(
    slug="google-shopping-ads-italy-removed-december-16",
    date="2026-12-04",
    modified="2026-12-04",
    platform="Google Ads",
    title="Google is temporarily removing Shopping ads in Italy from December 16, 2026",
    seo_title="Google Shopping Ads Removed in Italy from December 16, 2026: What Advertisers Need to Know",
    description="By the morning of December 16, 2026, Google will temporarily remove Merchant Shopping ads, CSS Shopping ads and local inventory ads in Italy, in response to an application for an interim injunction. Free listings stay, and Google is working on an updated Shopping ad experience for the EEA in January 2027.",
    image=None,
    takeaways=[
      "By the morning of December 16, 2026 (Italy time), Google will temporarily remove Merchant Shopping ads, CSS Shopping ads and local inventory ads in Italy.",
      "The removal covers Google Search, Google Images and Google Lens, in response to an application for an interim injunction on Shopping ads.",
      "Free listings on Google Search and Shopping ads in all other markets are not affected.",
      "Google is working towards an updated Shopping ad experience across the EEA, including Italy, in January 2027.",
    ],
    body="""
<p>Google has told advertisers that it will <strong>temporarily remove Shopping ads in Italy</strong>, nine days before Christmas. Google's help page “About Shopping ads” now states: <em>“In response to an application for an interim injunction on Shopping ads, by the morning of Wednesday, 16 December 2026 (local time Italy), we are temporarily removing Merchant Shopping ads, Comparison Shopping Service (CSS) Shopping ads, and Local Inventory Ads across Google Search, Google Image Search, and Google Lens in Italy.”</em> Google also emailed advertisers running Shopping ads in Italy on December 3, 2026.</p>

<h2>What is removed, and where</h2>
<div class="tbl"><table>
  <thead><tr><th>In Italy, from December 16, 2026</th><th>Status</th></tr></thead>
  <tbody>
    <tr><td>Merchant Shopping ads</td><td>Temporarily removed</td></tr>
    <tr><td>Comparison Shopping Service (CSS) Shopping ads</td><td>Temporarily removed</td></tr>
    <tr><td>Local inventory ads</td><td>Temporarily removed</td></tr>
    <tr><td>Free listings on Google Search</td><td>Not affected</td></tr>
    <tr><td>Shopping ads in all other European and global markets</td><td>Running as normal</td></tr>
  </tbody>
</table></div>
<p>The removal applies on <strong>Google Search, Google Image Search and Google Lens</strong> in Italy.</p>

<h2>Why</h2>
<p>Google cites <strong>an application for an interim injunction on Shopping ads</strong>: a request for a temporary court measure. Google has not named who filed the application.</p>

<h2>What Google recommends</h2>
<p>In its email to advertisers, Google said its priority is helping businesses reach peak seasonal demand in Italy through other formats, including Search text ads, YouTube Shopping and display ads. Google's recommendations:</p>
<ul>
  <li><strong>Budgets:</strong> review performance and budgets, and consider moving spend to other formats or campaigns such as Search, YouTube, Display or app campaigns.</li>
  <li><strong>Bidding:</strong> use demand-led budgets and flexible ROAS targets. Advertisers using manual bidding should review and adjust their bids.</li>
  <li><strong>Product feeds:</strong> keep Google Merchant Center feeds up to date, since they power free listings and feed-based YouTube and Display campaigns.</li>
</ul>

<h2>What's next: January 2027</h2>
<p>Google says it is <em>“actively working towards introducing an updated Shopping ad experience across the European Economic Area, including in Italy, in January 2027.”</em> Google has not shared details of the new experience yet.</p>
""",
    faq=[
      ("When will Google remove Shopping ads in Italy?",
       "By the morning of Wednesday, December 16, 2026, local time in Italy. Google describes the removal as temporary."),
      ("Which ads are affected?",
       "Merchant Shopping ads, Comparison Shopping Service (CSS) Shopping ads and local inventory ads, on Google Search, Google Image Search and Google Lens in Italy."),
      ("Are free listings affected?",
       "No. Google says free listings on Google Search remain unaffected."),
      ("Why is Google removing Shopping ads in Italy?",
       "Google cites an application for an interim injunction on Shopping ads. It has not named who filed it."),
      ("When will Shopping ads come back in Italy?",
       "Google says it is working towards an updated Shopping ad experience across the EEA, including Italy, in January 2027."),
    ],
    sources=[
      ("Google Ads Help: About Shopping ads", "https://support.google.com/google-ads/answer/2454022?hl=en-GB"),
      ("Search Engine Roundtable: Google Shopping Ads being removed from Italy on Dec. 16", "https://www.seroundtable.com/google-shopping-ads-italy-removal-42672.html"),
      ("Search Engine Land: Google to temporarily remove Shopping ads in Italy (December 3, 2026)", "https://searchengineland.com/google-to-temporarily-remove-shopping-ads-in-italy-503673"),
    ],
  ),
  dict(
    slug="google-analytics-eea-ip-addresses-google-ads-2027",
    date="2026-12-04",
    modified="2026-12-04",
    platform="Google Ads",
    title="From February 1, 2027, Google Analytics will pass EEA, UK and Swiss visitor IPs to Google Ads",
    seo_title="GA4 IP Addresses to Google Ads in the EEA, UK & Switzerland from Feb 1, 2027",
    description="From February 1, 2027, IP addresses collected by the Google Analytics tag and Firebase SDK from users in the EEA, UK and Switzerland can flow, encrypted, to linked Google Ads accounts for ads measurement and personalization. Here's what changes and what Google requires.",
    image=None,
    takeaways=[
      "From February 1, 2027, Google Ads can use IP addresses collected by a linked Google Analytics property from users in the EEA, UK and Switzerland.",
      "The IPs come from the Google Analytics tag and the Firebase SDK, and are encrypted.",
      "Google Ads can use them for ads measurement and personalization, under your Google Ads settings and terms.",
      "Google requires legally valid consent where required from users in the EEA, UK and Switzerland.",
    ],
    body="""
<p>Google has notified Google Analytics users of a change for Europe. In an email dated <strong>December 2, 2026</strong>, titled “Use Google Analytics signals for Google Ads in Europe, the UK, and Switzerland”, the Google Analytics Team wrote: <em>“Starting February 01, 2027, Google Ads can use IP addresses collected from your linked Google Analytics property for measurement and personalization.”</em> PPC Land reported the email on December 3.</p>

<h2>What changes on February 1, 2027</h2>
<ul>
  <li><strong>Data:</strong> IP addresses collected by the <strong>Google Analytics tag</strong> on websites and the <strong>Firebase SDK</strong> in apps.</li>
  <li><strong>Users:</strong> visitors in the <strong>European Economic Area (EEA), the UK and Switzerland</strong>.</li>
  <li><strong>Condition:</strong> the Google Analytics property must be <strong>linked to a Google Ads account</strong>.</li>
  <li><strong>Use:</strong> ads measurement and personalization, “in accordance with your Google Ads setting and terms of service.”</li>
  <li><strong>Security:</strong> according to the email, “IP addresses are always encrypted and stored with privacy enhancing technologies.”</li>
</ul>

<h2>What stays the same in Google Analytics</h2>
<p>Google Analytics continues to use these IP addresses only to derive approximate location. The email states: <em>“After geolocation processing, IP addresses are not logged or stored within Google Analytics.”</em></p>

<h2>Google's consent requirements</h2>
<ul>
  <li>Businesses must <em>“obtain legally valid consent where required from end users in the EEA, the UK, and Switzerland.”</em></li>
  <li>They must include <em>“a prominent link in your disclosures”</em> explaining how Google processes end-user data.</li>
  <li>Google's EU User Consent Policy FAQ says consent obligations apply, for example, to the use of IP addresses for ads personalization or ads measurement.</li>
</ul>

<h2>Controls</h2>
<p>According to PPC Land, the email describes no new toggle, opt-in or opt-out. The only control it names is truncating or redacting IP addresses with server-side Google Tag Manager.</p>

<h2>Still unclear</h2>
<ul>
  <li>Whether IPs from visitors who decline consent will flow to Google Ads.</li>
  <li>How long the IPs are retained, and which privacy-enhancing technology is used.</li>
  <li>Whether any setting other than server-side truncation stops the flow.</li>
</ul>

<h2>What to check before February 1</h2>
<ol>
  <li>Which Google Analytics properties are linked to Google Ads accounts.</li>
  <li>Your consent banner and Consent Mode setup for EEA, UK and Swiss visitors.</li>
  <li>Your privacy policy disclosures about Google's data processing.</li>
</ol>
<p>This article is for information only and is not legal advice.</p>
""",
    faq=[
      ("When will Google Analytics send EEA IP addresses to Google Ads?",
       "From February 1, 2027, for Google Analytics properties linked to a Google Ads account."),
      ("Which regions are affected?",
       "The European Economic Area (EEA), the UK and Switzerland."),
      ("Does Google Analytics store European IP addresses?",
       "No. According to Google, after geolocation processing, IP addresses are not logged or stored within Google Analytics."),
      ("Can I opt out?",
       "Google's email describes no new opt-out setting. The only control it names is truncating or redacting IP addresses with server-side Google Tag Manager."),
    ],
    sources=[
      ("PPC Land: Google Ads gets European visitor IP addresses from Analytics in 2027 (December 3, 2026)", "https://ppc.land/google-ads-gets-european-visitor-ip-addresses-from-analytics-in-2027/"),
      ("Google: EU User Consent Policy help", "https://www.google.com/about/company/user-consent-policy-help/"),
      ("Google Analytics Help: EU, Switzerland, or UK-focused data and privacy", "https://support.google.com/analytics/answer/12017362?hl=en"),
    ],
  ),
  dict(
    slug="google-ads-featured-actions-landing-page-bar",
    date="2026-12-03",
    modified="2026-12-03",
    platform="Google Ads",
    title="Google Ads featured actions: a Call, WhatsApp or Request demo bar on your landing page",
    seo_title="Google Ads Featured Actions: Contact Bar on Your Landing Page, On by Default",
    description="Google Ads featured actions show a communication bar with actions like Call, WhatsApp or Request demo at the top of your website when people arrive from a Search ad in the Google Search app. It's on by default for eligible campaigns. Here's who it affects and how to switch it off.",
    image=None,
    takeaways=[
      "Featured actions show a communication bar at the top of your website when people arrive from your Search ad in the Google Search app.",
      "Google picks a relevant action per visitor, for example Call, WhatsApp or Request demo.",
      "It's on by default for eligible campaigns.",
      "Switch it off in Admin → Account settings → Featured actions.",
    ],
    body="""
<p>Google Ads has published a new help page, <strong>“About featured actions”</strong>. According to Google, <em>“Featured actions show a communication bar on your website when visitors arrive from your search ad.”</em> Search Engine Roundtable reported the new help document on December 1, 2026.</p>

<h2>How featured actions work</h2>
<ul>
  <li><strong>Where:</strong> when someone taps your ad headline in the <strong>Google Search app</strong>, your landing page opens with a banner at the top.</li>
  <li><strong>Which actions:</strong> Google gives “Call”, “WhatsApp” and “Request demo” as examples. Dynamic selection picks a relevant action for each visitor.</li>
  <li><strong>Tracking:</strong> conversions are tracked automatically, without adding tag code.</li>
  <li><strong>Cost:</strong> you pay nothing extra when visitors tap the banner, only for the initial ad click.</li>
</ul>

<h2>On by default for eligible campaigns</h2>
<p>Google states: <em>“Featured actions turn on by default for eligible campaigns.”</em> A campaign is eligible if:</p>
<ul>
  <li>it has at least one biddable communication conversion action, such as phone call leads, leads from messages or submitted lead forms,</li>
  <li>it doesn't use website call tracking through the Google tag, and</li>
  <li>the account hasn't opted out in its account settings.</li>
</ul>

<h2>How to switch featured actions off</h2>
<ol>
  <li>In Google Ads, open the <strong>Admin</strong> menu and go to <strong>Account settings</strong>.</li>
  <li>Expand the <strong>Featured actions</strong> section.</li>
  <li>Select <strong>Off</strong> for each action you don't want to show.</li>
</ol>

<h2>What is not stated</h2>
<ul>
  <li>Which countries the feature is available in, and the rollout timing.</li>
  <li>Whether it applies to mobile, desktop or both, beyond the Google Search app.</li>
  <li>A full list of possible actions.</li>
</ul>
""",
    faq=[
      ("What are featured actions in Google Ads?",
       "A communication bar that Google Ads shows at the top of your website when people arrive from your Search ad in the Google Search app, with an action such as Call, WhatsApp or Request demo."),
      ("Are featured actions on by default?",
       "Yes. Google says featured actions turn on by default for eligible campaigns."),
      ("How do I turn off featured actions?",
       "Go to Account settings in the Admin menu, expand the Featured actions section and select Off for each action."),
      ("Do clicks on the featured actions bar cost extra?",
       "No. According to Google, you pay nothing extra when visitors tap the banner, only for the initial ad click."),
    ],
    sources=[
      ("Google Ads Help: About featured actions", "https://support.google.com/google-ads/answer/18952588?hl=en"),
      ("Search Engine Roundtable: New Google Ads Featured Actions", "https://www.seroundtable.com/google-ads-featured-actions-42655.html"),
    ],
  ),
  dict(
    slug="ai-shopping-agents-black-friday-2026-datadome",
    date="2026-12-02",
    modified="2026-12-02",
    platform="AI Agents",
    title="AI shopping agents grew faster than human visitors on Black Friday 2026",
    seo_title="AI Shopping Agents on Black Friday 2026: +47% Agent Traffic vs +28% Humans (DataDome)",
    description="DataDome reports that AI agent traffic to the retailers it protects rose 47% on Black Friday 2026, against 28% for human traffic. Agent requests to cart and checkout pages rose 77%, and Meta's Muse made up 53% of agent traffic.",
    image=None,
    takeaways=[
      "AI agent traffic to retailers protected by DataDome rose 47% on Black Friday, compared with the days before the sales. Human traffic rose 28%.",
      "Agent requests to cart and checkout pages rose 77%.",
      "Meta's Muse made up 53% of AI agent traffic on retail sites on Black Friday.",
      "The figures are early, percentage-only and unaudited, and they cover requests, not purchases.",
    ],
    body="""
<p>AI shopping agents grew faster than human visitors on <strong>Black Friday 2026</strong> (November 27), according to <strong>DataDome</strong>, a bot-security company. DataDome shared early figures on November 30, 2026, and published its report on December 1, based on its network data for retail sites from November 22 to 30, 2026.</p>

<h2>The numbers</h2>
<p>Compared with the pre-sale baseline, on retail websites protected by DataDome:</p>
<div class="tbl"><table>
  <thead><tr><th>Metric</th><th>Change on Black Friday</th></tr></thead>
  <tbody>
    <tr><td>AI agent traffic</td><td>+47%</td></tr>
    <tr><td>Human traffic</td><td>+28%</td></tr>
    <tr><td>AI agent requests to cart and checkout pages</td><td>+77%</td></tr>
  </tbody>
</table></div>

<p>According to DataDome, other bot traffic stayed close to baseline on Black Friday, so the increase was specific to AI agents.</p>

<h2>Meta's Muse led the agent traffic</h2>
<ul>
  <li><strong>53%</strong> of AI agent traffic on retail sites on Black Friday came from Meta's Muse.</li>
  <li><strong>49%</strong> of agent cart and checkout requests on Black Friday came from Muse.</li>
  <li><strong>58%</strong> of agent cart and checkout requests over the following weekend came from Muse.</li>
</ul>
<h2>Other AI agents at checkout</h2>
<ul>
  <li><strong>Claude (Anthropic):</strong> 27% of agent cart and checkout requests, more than double its share of overall agent traffic.</li>
  <li><strong>Instinct:</strong> 13% of cart and checkout requests.</li>
  <li><strong>ChatGPT (OpenAI):</strong> about a fifth of agent requests overall, but under a tenth of checkout requests.</li>
</ul>

<h2>AI-referred shopping sessions</h2>
<p>Separately from agents browsing on their own, AI-referred shopping sessions (people clicking through from an AI assistant) grew 44% on Black Friday compared with the days before. ChatGPT drove 95.3% of them, Gemini 3.8% and Perplexity 0.7%.</p>

<h2>Cyber Monday</h2>
<div class="tbl"><table>
  <thead><tr><th>Cyber Monday (Nov 30) vs Nov 22–25 average</th><th>Change</th></tr></thead>
  <tbody>
    <tr><td>AI agent traffic</td><td>+27%</td></tr>
    <tr><td>Human traffic</td><td>+24%</td></tr>
    <tr><td>Other bots</td><td>+11%</td></tr>
    <tr><td>Agent checkout and payment requests</td><td>+52%</td></tr>
  </tbody>
</table></div>

<p>Meta's Muse is an AI agent that can shop on a person's behalf. On November 24, 2026, Walmart announced that Muse can help shoppers find items, build a basket and complete their purchase.</p>

<h2>What the data doesn't show</h2>
<ul>
  <li><strong>No purchases:</strong> the figures are requests to pages, not orders. DataDome reports no orders, conversions or revenue.</li>
  <li><strong>Baseline:</strong> the dates of the Black Friday baseline are not specified, and the comparison is not year-over-year.</li>
  <li><strong>Sample:</strong> the data covers retailers protected by DataDome. The number of retailers, their names and their countries have not been disclosed.</li>
  <li><strong>Definitions:</strong> the report doesn't formally define AI agents or say whether crawlers are included, and it doesn't explain how Muse traffic was identified.</li>
  <li><strong>Source:</strong> these are early, percentage-only figures from a vendor that sells traffic management products, and they have not been independently audited.</li>
</ul>

<h2>What it means for measurement</h2>
<p>AI agents that browse product pages and reach cart and checkout pages can appear in website analytics alongside human visitors, or be filtered out as bots, depending on the setup. When traffic, add-to-cart or checkout numbers change, it's worth checking how your analytics tools and bot filters classify agent sessions.</p>
""",
    faq=[
      ("How much did AI agent traffic grow on Black Friday 2026?",
       "According to DataDome, AI agent traffic to the retailers it protects rose 47% on Black Friday compared with the days before the sales, while human traffic rose 28%."),
      ("Which AI agent drove the most Black Friday traffic?",
       "Meta's Muse, which made up 53% of AI agent traffic on retail sites on Black Friday, according to DataDome."),
      ("Did AI agents make purchases?",
       "DataDome's figures cover requests to cart and checkout pages, which rose 77%. It reported no orders, conversions or revenue."),
      ("How reliable is the data?",
       "The figures are early and percentage-only, from a bot-security vendor, and have not been independently audited."),
    ],
    sources=[
      ("DataDome: AI Agents Outpaced Humans During Black Friday 2026 (December 1, 2026)", "https://datadome.co/threat-research/ai-agents-outpaced-humans-during-black-friday-2026/"),
      ("PPC Land: AI agents outgrew human visitors 47% to 28% on Black Friday, DataDome finds", "https://ppc.land/ai-agents-outgrew-human-visitors-47-to-28-on-black-friday-datadome-finds/"),
      ("Walmart: Black Friday deals with Meta Muse (November 24, 2026)", "https://corporate.walmart.com/news/2026/11/black-friday-deals-with-meta-muse"),
    ],
  ),
  dict(
    slug="google-ads-manager-accounts-limit-3",
    date="2026-12-01",
    modified="2026-12-01",
    platform="Google Ads",
    title="Google Ads now caps each client account at 3 linked manager accounts",
    seo_title="Google Ads Manager Account (MCC) Limit: 3 per Client Account, Down from 5",
    description="Google Ads Help now says a client account can have up to 3 manager accounts (MCCs) linked directly to it, down from 5. Google hasn't said when the limit took effect or what happens to accounts with more than 3 managers.",
    image=None,
    takeaways=[
      "Google Ads Help now says a client account can have up to 3 manager accounts linked directly to it.",
      "The previous version of the help page gave the limit as 5.",
      "The page does not say when the new limit took effect.",
      "It also doesn't say what happens to client accounts that already have more than 3 managers linked.",
    ],
    body="""
<p>Google has updated its Google Ads help documentation on manager accounts. The help page <strong>“About manager linking and unlinking errors”</strong> now says: <em>“Client accounts can only have up to 3 manager accounts linked directly to them.”</em> According to The PPC Times, which detected the change on <strong>November 24, 2026</strong>, the previous version of the page gave the limit as <strong>5</strong>.</p>

<h2>What changed</h2>
<div class="tbl"><table>
  <thead><tr><th></th><th>Before</th><th>Now</th></tr></thead>
  <tbody>
    <tr><td>Manager accounts linked directly to one client account</td><td>Up to 5</td><td>Up to 3</td></tr>
  </tbody>
</table></div>

<h2>What is not stated yet</h2>
<ul>
  <li><strong>Effective date:</strong> the help page does not say when the new limit took effect.</li>
  <li><strong>Existing links:</strong> it does not say what happens to client accounts that already have more than 3 manager accounts linked.</li>
</ul>

<h2>Who it affects</h2>
<p>Manager accounts (often called MCCs) are used by agencies, freelancers and in-house teams to manage several Google Ads accounts. A client account that works with several partners, for example a media agency, a tracking partner and an in-house team, each with its own manager account, now has less room for additional links.</p>

<h2>How to check your manager links</h2>
<ol>
  <li>In the client's Google Ads account, open <strong>Admin → Access and security</strong>.</li>
  <li>Open the <strong>Managers</strong> tab to see which manager accounts are linked.</li>
  <li>Remove links that are no longer needed, for example from former agencies or partners.</li>
</ol>
""",
    faq=[
      ("How many manager accounts can be linked to a Google Ads account?",
       "According to Google Ads Help, a client account can have up to 3 manager accounts linked directly to it."),
      ("What was the previous limit?",
       "The previous version of the help page gave the limit as 5 manager accounts."),
      ("When does the new limit apply?",
       "Google's help page does not say when the new limit took effect."),
      ("What happens if my account already has more than 3 managers?",
       "Google hasn't said. The help page doesn't address accounts that already have more than 3 manager accounts linked."),
    ],
    sources=[
      ("Google Ads Help: About manager linking and unlinking errors", "https://support.google.com/google-ads/answer/9626114?hl=en"),
      ("The PPC Times: Google Ads Help now caps client accounts at 3 linked manager accounts", "https://ppctimes.com/news/google-ads-manager-accounts-per-client-limit-3"),
    ],
  ),
  dict(
    slug="chatgpt-ads-reach-frequency-metrics",
    date="2026-11-27",
    modified="2026-11-27",
    platform="ChatGPT Ads",
    title="ChatGPT Ads now reports Reach & Frequency, plus 7 more audience metrics",
    seo_title="ChatGPT Ads Reach & Frequency: 9 New Audience Metrics in Ads Manager (Nov 2026)",
    description="OpenAI added Reach, Frequency and 7 more audience metrics to ChatGPT Ads Manager and the Ads API. The same update adds a default “Learn more” link to single-image ads, Business Agents outside the US and an option to hide sale prices.",
    image=None,
    takeaways=[
      "ChatGPT Ads Manager and the Ads API now report Reach and Frequency, plus 7 related audience metrics.",
      "Reach estimates unique people who saw an ad at least once. Frequency is total impressions divided by Reach.",
      "Single-image ads now show a “Learn more” link by default.",
      "Business Agents are open to eligible businesses in supported markets outside the US.",
    ],
    body="""
<p>OpenAI sent ChatGPT advertisers a <strong>“ChatGPT Ads Product Update”</strong> email on <strong>November 25, 2026</strong>, first reported by Search Engine Roundtable. The biggest change: <strong>Reach and Frequency</strong> reporting in Ads Manager and the Ads API.</p>

<h2>Reach and Frequency</h2>
<ul>
  <li><strong>Reach:</strong> for the selected date range, estimates how many unique people saw your ads at least once.</li>
  <li><strong>Frequency:</strong> estimates how many times those people saw your ads on average, calculated as total impressions divided by Reach for the same period.</li>
</ul>

<h2>The 7 other new audience metrics</h2>
<div class="tbl"><table>
  <thead><tr><th>Metric</th></tr></thead>
  <tbody>
    <tr><td>Click Reach</td></tr>
    <tr><td>Click Frequency</td></tr>
    <tr><td>Total Reach</td></tr>
    <tr><td>Total Frequency</td></tr>
    <tr><td>Unique CTR</td></tr>
    <tr><td>Unique CPC</td></tr>
    <tr><td>Cost per 1,000 Reached</td></tr>
  </tbody>
</table></div>
<p>OpenAI named these metrics in the email but did not define them.</p>

<h2>How to add the metrics in Ads Manager</h2>
<ol>
  <li>Open your ChatGPT Ads Manager report and click <strong>Edit columns</strong>.</li>
  <li>Select the metrics under <strong>Ad Viewers</strong>.</li>
  <li>Click <strong>Save changes</strong>.</li>
</ol>
<p>The metrics are also available in the Ads API.</p>

<h2>Other changes in the update</h2>
<ul>
  <li><strong>“Learn more” link:</strong> single-image ads now show a “Learn more” link below the description by default. It opens the landing page already set in Ads Manager, so no extra setup is needed.</li>
  <li><strong>Business Agents outside the US:</strong> eligible ecommerce and online service businesses in supported non-US markets can create and publish a Business Agent in the ChatGPT Business Hub, and add it to a campaign as a Sponsored Business Agent. OpenAI did not name the markets.</li>
  <li><strong>Hide sale prices:</strong> for product-feed ad groups, advertisers can hide sale prices in Ads Manager, so the regular price shows again after a promotion ends.</li>
  <li><strong>Policy Center details:</strong> review messages for rejected ads now show more context on which policy applies. OpenAI said its ad approval guidelines have not changed.</li>
</ul>

<p>For more on how ChatGPT ads are bought and measured, see our <a href="/chatgpt-ads.html">ChatGPT Ads page</a>.</p>
""",
    faq=[
      ("Does ChatGPT Ads report reach and frequency?",
       "Yes. Since OpenAI's November 25, 2026 update, Ads Manager and the Ads API report Reach and Frequency, plus 7 related audience metrics."),
      ("How is Frequency calculated in ChatGPT Ads?",
       "Frequency is total impressions divided by Reach for the same reporting period."),
      ("How do I add Reach and Frequency columns in ChatGPT Ads Manager?",
       "Click Edit columns, select the metrics under Ad Viewers, then click Save changes."),
      ("Do single-image ChatGPT ads have a call-to-action?",
       "Yes. Single-image ads now show a “Learn more” link by default, which opens the landing page set in Ads Manager."),
    ],
    sources=[
      ("Search Engine Roundtable: ChatGPT Ads new call-to-actions, Business Agents expand, more audience metrics (November 25, 2026)", "https://www.seroundtable.com/chatgpt-ads-updates-42623.html"),
      ("PPC Land: ChatGPT ad reports add 9 metrics built on how many people see the ads", "https://ppc.land/chatgpt-ad-reports-add-9-metrics-built-on-how-many-people-see-the-ads/"),
    ],
  ),
  dict(
    slug="gtm-tracking-implementation-with-claude",
    date="2026-11-26",
    modified="2026-11-26",
    platform="Tracking",
    title="GTM tracking with Claude: Google Ads, Meta, GA4 and more",
    seo_title="GTM Tracking with Claude: Google Ads, Meta & GA4 Conversion Setup (2026)",
    description="How Claude can audit and build Google Tag Manager tracking for Google Ads, Meta, GA4 and more: how it connects to each platform, what it can do, what to watch out for, and what we learned from a recent implementation.",
    image=None,
    takeaways=[
      "Claude can audit and build GTM tracking for Google Ads, Meta, GA4 and more, through connectors.",
      "Meta offers official Ads AI Connectors for Claude, in open beta since April 29, 2026.",
      "Google's official Google Ads API MCP server is read-only, for analysis and diagnostics.",
      "Google Tag Manager and GA4 connect through third-party connectors, since Claude's directory has no first-party Google Ads, GA4 or Meta Ads connector.",
    ],
    body="""
<p>Conversion tracking is one of the most error-prone parts of paid media: wrong conversion values, sales counted twice, or tags firing before consent. Small mistakes lead to budget decisions based on bad data.</p>
<p>AI assistants such as <strong>Claude</strong> can now take on much of the repetitive work in <strong>Google Tag Manager (GTM)</strong> tracking for Google Ads, Meta, GA4 and other platforms. This guide covers how Claude connects to each platform, what it can audit and build, and what to watch out for, based on the platforms' own announcements and documentation.</p>

<h2>How Claude connects to ad platforms</h2>
<p>Claude connects to external tools through <strong>connectors</strong> built on the Model Context Protocol (MCP), an open standard that Anthropic launched in November 2024. Each platform is connected differently:</p>
<div class="tbl"><table>
  <thead><tr><th>Platform</th><th>Connection</th><th>Access</th></tr></thead>
  <tbody>
    <tr><td>Meta Ads</td><td>Meta's official Ads AI Connectors (open beta since April 29, 2026)</td><td>Reporting, campaign management, catalog management and signal diagnostics</td></tr>
    <tr><td>Google Ads</td><td>Google's open-source Google Ads API MCP server (released October 7, 2025)</td><td>Read-only, for analysis and diagnostics</td></tr>
    <tr><td>Google Tag Manager &amp; GA4</td><td>Third-party connectors</td><td>Depends on the connector: some can audit, build and clean up GTM containers</td></tr>
  </tbody>
</table></div>
<p>Several guides note that Claude's connector directory currently has no first-party Google Ads, GA4 or Meta Ads connector. Meta's connector is added separately, and Google's MCP server is set up by developers.</p>

<h2>Meta: official AI connectors</h2>
<p>Meta announced the open beta of its <strong>Meta Ads AI Connectors</strong> on April 29, 2026, for AI agents from Anthropic (Claude) and OpenAI. They cover reporting, campaign management, catalog management and <strong>signal diagnostics</strong>: access to signal health and quality information, which helps prioritise Conversions API setup.</p>

<h2>Google Ads: official MCP server, read-only</h2>
<p>Google released the open-source <strong>Google Ads API MCP server</strong> on October 7, 2025. The initial version is <strong>read-only</strong>, designed for diagnostics and analytics: it can list accessible accounts and run Google Ads Query Language (GAQL) queries for campaign metrics, budgets and status. It cannot change accounts.</p>

<h2>What Claude can do for tracking</h2>
<ul>
  <li><strong>Audit:</strong> review GTM containers, tags, triggers and variables, GA4 events and conversion setups across Google Ads and Meta.</li>
  <li><strong>Build:</strong> with connectors that have write access, create GA4 events, GTM tags and triggers, Google Ads conversion tracking and Meta Pixel + Conversions API setups.</li>
  <li><strong>Check:</strong> consent setup, duplicate events between platforms, and conversion values, currency and order IDs.</li>
  <li><strong>Clean up:</strong> find outdated or duplicate tags and triggers in old containers.</li>
</ul>

<h2>From our recent implementation</h2>
<p>Zenshin Digital recently implemented a full GTM tracking setup for Google Ads, Meta and GA4 with Claude. The implementation was successful. One result stood out: by comparing the live website code with the planned attribution setup, Claude identified a gap and it was fixed before the first conversion was recorded.</p>

<h2>What to watch out for</h2>
<ul>
  <li><strong>Check permissions:</strong> know whether a connector can only read data or can also make changes.</li>
  <li><strong>Review before publishing:</strong> keep GTM changes in a workspace draft and test them in Preview mode before publishing.</li>
  <li><strong>Verify after launch:</strong> confirm that conversions arrive in Google Ads, Meta Events Manager and GA4 with the right values.</li>
  <li><strong>Consent and privacy:</strong> tracking still has to follow consent requirements and data processing agreements, whoever sets it up.</li>
</ul>
""",
    faq=[
      ("Can Claude set up Google Ads conversion tracking?",
       "Yes, through connectors. Google's official Google Ads API MCP server is read-only, so building conversion tracking requires connectors with write access to Google Tag Manager and Google Ads."),
      ("Does Meta have an official connector for Claude?",
       "Yes. Meta announced the open beta of its Meta Ads AI Connectors on April 29, 2026, for AI agents from Anthropic and OpenAI, covering reporting, campaign management, catalog management and signal diagnostics."),
      ("Is there an official Google Ads connector in Claude's directory?",
       "Not currently. Google publishes an open-source Google Ads API MCP server for developers, but Claude's connector directory has no first-party Google Ads, GA4 or Meta Ads connector."),
      ("Is it safe to let AI change my tracking setup?",
       "Keep changes in a GTM workspace draft, test them in Preview mode, and verify that conversions arrive correctly in each platform before and after publishing."),
    ],
    sources=[
      ("PPC Land: Meta opens its ad system to Claude and ChatGPT with new AI connectors", "https://ppc.land/meta-opens-its-ad-system-to-claude-and-chatgpt-with-new-ai-connectors/"),
      ("Google Ads Developer Blog: Open Source Google Ads API MCP Server (October 7, 2025)", "https://developers.google.com/ads/blog/posts/2025/10/open-source-google-ads-api-mcp-server"),
      ("Google Ads API: Google Ads MCP server developer guide", "https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server"),
      ("Search Engine Land: Google open-sources ads API MCP server", "https://searchengineland.com/google-open-sources-ads-api-mcp-server-463219"),
    ],
  ),
  dict(
    slug="amazon-black-friday-ads-chatgpt",
    date="2026-11-25",
    modified="2026-11-25",
    platform="ChatGPT Ads",
    title="Amazon is running Black Friday ads in ChatGPT",
    seo_title="Amazon Runs Black Friday Ads in ChatGPT (US): Format & What's Unclear",
    description="According to Digiday, Amazon is running a new round of Black Friday ads in ChatGPT in the US, in ChatGPT's standard ad format. It's unclear whether the ads were bought directly from OpenAI or through Amazon DSP.",
    image=None,
    takeaways=[
      "Digiday reports that Amazon is running a new round of Black Friday ads in ChatGPT in the US.",
      "The ads use ChatGPT's standard format, separate from the conversation, with a favicon, headline, description and “Learn more” button.",
      "It's unclear whether Amazon bought them directly from OpenAI or through Amazon DSP.",
      "Amazon and OpenAI declined to comment.",
    ],
    body="""
<p>Amazon is running a new round of <strong>Black Friday ads in ChatGPT</strong> in the US, according to <strong>Digiday</strong>, which reported on <strong>November 24, 2026</strong> that it had seen the ads. Neither company has confirmed it: Amazon and OpenAI both declined to comment on Digiday's article.</p>

<h2>What the ads look like</h2>
<ul>
  <li><strong>Format:</strong> the same format as typical ChatGPT ads, separate from the user conversation, with a favicon, headline, description and a “Learn more” call to action.</li>
  <li><strong>Content:</strong> the ads promote Amazon Black Friday deals.</li>
  <li><strong>Destination:</strong> they direct users to Amazon to complete their purchases.</li>
  <li><strong>Market:</strong> the US.</li>
</ul>

<h2>How Amazon bought the ads is unclear</h2>
<p>Digiday says it is unclear whether Amazon bought its ChatGPT ads <strong>directly from OpenAI</strong> or through its own <strong>Amazon DSP</strong>.</p>
<p>In September, Amazon Ads announced a partnership that lets advertisers buy ChatGPT inventory through Amazon DSP. According to Digiday, the integration initially gives <strong>select US advertisers</strong> access to ChatGPT's ad inventory.</p>

<h2>ChatGPT's shopping results</h2>
<p>Separately from the ads, Digiday reports that ChatGPT's shopping experience links to Amazon search results, drawing on third-party deal-tracking websites to identify products, discounts and up-to-date pricing.</p>

<h2>How ChatGPT ads can be bought</h2>
<p>For more on buying options in ChatGPT, see our <a href="/chatgpt-ads.html">ChatGPT Ads page</a>.</p>
""",
    faq=[
      ("Is Amazon advertising in ChatGPT?",
       "According to Digiday, which saw the ads, Amazon is running Black Friday ads in ChatGPT in the US. Amazon and OpenAI declined to comment."),
      ("What do the Amazon ads in ChatGPT look like?",
       "They use ChatGPT's standard ad format: separate from the conversation, with a favicon, headline, description and a “Learn more” call to action."),
      ("Can advertisers buy ChatGPT ads through Amazon DSP?",
       "Amazon Ads announced in September a partnership that initially gives select US advertisers access to ChatGPT's ad inventory through Amazon DSP."),
    ],
    sources=[
      ("Digiday: Amazon is buying ChatGPT ads (November 24, 2026)", "https://digiday.com/marketing/amazon-is-buying-chatgpt-ads-while-blocking-openai-crawlers/"),
    ],
  ),
  dict(
    slug="microsoft-advertising-pinterest-integration",
    date="2026-11-24",
    modified="2026-11-24",
    platform="Microsoft Ads",
    title="Microsoft Advertising campaigns are coming to Pinterest",
    seo_title="Microsoft Advertising x Pinterest Integration: Where Ads Run, Markets & Details",
    description="Pinterest and Microsoft Advertising announced an integration that lets eligible Microsoft Advertising campaigns extend to Pinterest's home feed, search and related Pins, starting in North America, Australia and New Zealand, without new buying tools.",
    image=None,
    takeaways=[
      "Eligible Microsoft Advertising campaigns can extend to Pinterest's visual search and shopping inventory.",
      "Ads run in Pinterest's open-auction inventory across the home feed, search and related Pins.",
      "No new buying tools are required: advertisers use their usual Microsoft buying and measurement workflows.",
      "The integration starts in North America, Australia and New Zealand.",
    ],
    body="""
<p>Pinterest announced on <strong>November 23, 2026</strong> a new integration with <strong>Microsoft Advertising</strong>. It lets Microsoft Advertising customers extend eligible campaigns to Pinterest's visual search and shopping inventory, without new buying tools.</p>

<h2>How the integration works</h2>
<ul>
  <li><strong>Inventory:</strong> Pinterest's open-auction inventory across the <strong>home feed, search and related Pins</strong>.</li>
  <li><strong>Bidding:</strong> Pinterest describes a custom contextual bidding model built on Pinterest search queries, contextual signals and first-party intent data.</li>
  <li><strong>Buying:</strong> no new buying tools are needed. The integration runs on programmatic infrastructure, and advertisers use familiar buying and measurement workflows.</li>
  <li><strong>Demand:</strong> comes from Microsoft's first-party ecosystem, which Pinterest lists as Bing, MSN, Xbox, Microsoft Casual Games and Microsoft Outlook.</li>
  <li><strong>Markets:</strong> “The integration will be available in North America, Australia, and New Zealand to start.”</li>
</ul>

<h2>What Pinterest and Microsoft said</h2>
<p>Jason Fairchild, GM of Programmatic and Affiliate at Pinterest: <em>“We're bringing premium inventory and Pinterest intent signals into the workflows advertisers already use.”</em></p>
<p>Jason Mckay, general manager of Microsoft Advertising Global Partnerships, said the integration lets advertisers <em>“extend campaigns into Pinterest inventory using familiar buying and measurement workflows.”</em></p>

<h2>Pinterest's audience numbers</h2>
<div class="tbl"><table>
  <thead><tr><th>Metric</th><th>Pinterest's figure</th></tr></thead>
  <tbody>
    <tr><td>Monthly active users</td><td>661 million</td></tr>
    <tr><td>Monthly searches</td><td>80 billion, more than half with commercial intent</td></tr>
    <tr><td>Unbranded text searches</td><td>More than 96%</td></tr>
  </tbody>
</table></div>

<h2>What is not specified yet</h2>
<ul>
  <li><strong>Eligible campaign types:</strong> the announcement says “eligible Microsoft Advertising campaigns” but does not name which ones.</li>
  <li><strong>Opt-in or opt-out:</strong> not addressed.</li>
  <li><strong>Reporting:</strong> the announcement mentions familiar measurement tools, but no placement-level reporting details.</li>
  <li><strong>Other markets:</strong> no dates beyond the starting markets.</li>
</ul>
""",
    faq=[
      ("Can Microsoft Ads campaigns run on Pinterest?",
       "Pinterest and Microsoft Advertising announced an integration that lets eligible Microsoft Advertising campaigns extend to Pinterest's home feed, search and related Pins. Pinterest says it will be available in North America, Australia and New Zealand to start."),
      ("Where is the Microsoft Advertising and Pinterest integration available?",
       "In North America, Australia and New Zealand to start."),
      ("Do I need a Pinterest Ads account or a new tool?",
       "Pinterest says the integration works without requiring new buying tools, using familiar Microsoft buying and measurement workflows."),
      ("Which Microsoft campaign types are eligible?",
       "The announcement refers to “eligible Microsoft Advertising campaigns” without naming specific campaign types."),
    ],
    sources=[
      ("Pinterest Newsroom: Pinterest and Microsoft Advertising integration (November 23, 2026)", "https://newsroom.pinterest.com/news/pinterest-microsoft-advertising-integration-2026/"),
    ],
  ),
  dict(
    slug="youtube-shorts-ads-likes-engaged-view-conversions",
    date="2026-11-23",
    modified="2026-11-23",
    platform="Google Ads",
    title="YouTube Shorts ads: a like, comment or share now counts for engaged-view conversions",
    seo_title="YouTube Shorts Ads: Likes, Comments & Shares Now Count for Engaged-View Conversions",
    description="Google now counts a like, comment or share on a YouTube Shorts ad the same way as 5 seconds of viewing when deciding whether a later conversion gets engaged-view credit. Here's what changed and how other Shorts metrics count.",
    image=None,
    takeaways=[
      "A like, comment or share on a YouTube Shorts ad now qualifies for an engaged-view conversion (EVC), like 5 seconds of viewing or a call-to-action click.",
      "The viewer still has to convert within the engaged-view conversion window.",
      "Likes, comments and shares also count as engagements and TrueView views on Shorts ads.",
      "In Video view campaigns billed per view, those interactions can be billable events.",
    ],
    body="""
<p>Google has changed what it takes for a <strong>YouTube Shorts ad</strong> to earn an <strong>engaged-view conversion (EVC)</strong>. A like, comment or share on the ad now counts the same way as five seconds of viewing. The change appears in Google's help page “About YouTube ads and view metrics”, and was reported this week by PPC Land and by Adriaan Dekker.</p>

<h2>The new engaged-view conversion definition</h2>
<p>Google's help page now reads: <em>“YouTube Shorts engaged view conversion (EVC) counted, when a viewer watches 5 seconds of the ad, clicks the call-to-action on the video ad, or the user clicks the like, comment, or share button on the video ad, and then converts within the Engaged-view conversion window.”</em></p>
<div class="tbl"><table>
  <thead><tr><th>Engaged-view conversion on Shorts</th><th>Before</th><th>Now</th></tr></thead>
  <tbody>
    <tr><td>Viewer watches 5 seconds</td><td>Yes</td><td>Yes</td></tr>
    <tr><td>Viewer clicks the call-to-action</td><td>Yes</td><td>Yes</td></tr>
    <tr><td>Viewer likes, comments or shares</td><td>No</td><td>Yes</td></tr>
  </tbody>
</table></div>
<p>In all cases, the viewer must then convert within the engaged-view conversion window.</p>

<h2>Other Shorts metrics</h2>
<p>Google's help page also lists likes, comments and shares for these Shorts ad metrics:</p>
<ul>
  <li><strong>Engagements:</strong> counted when viewers watch 5 seconds, click the call-to-action, or click like, comment or share.</li>
  <li><strong>TrueView views:</strong> counted when a viewer watches 10 seconds or until the end of the video (whichever comes first), clicks the call-to-action, or clicks like, comment or share.</li>
  <li><strong>Billing:</strong> according to Google's FAQ, “For Video View campaigns billed to views, views, clicks on the like, comment, or share button would become billable events.”</li>
</ul>

<h2>What it means for reporting</h2>
<p>Because more interactions now qualify, Shorts ads can record more engaged-view conversions than before for the same activity. When comparing EVC numbers before and after the change, the new definition is a factor to take into account.</p>
""",
    faq=[
      ("What is an engaged-view conversion on YouTube Shorts?",
       "A conversion counted when a viewer watches 5 seconds of a Shorts ad, clicks its call-to-action, or clicks like, comment or share, and then converts within the engaged-view conversion window."),
      ("Does a like on a Shorts ad count as a view?",
       "Yes. On Shorts ads, a TrueView view is counted when a viewer clicks the like, comment or share button, as well as after 10 seconds of viewing (or the full video if shorter) or a call-to-action click."),
      ("Can likes on Shorts ads cost money?",
       "In Video view campaigns billed per view, Google says clicks on the like, comment or share button can become billable events."),
    ],
    sources=[
      ("Google Ads Help: About YouTube ads and view metrics", "https://support.google.com/google-ads/answer/2375431"),
      ("Google Ads Help: Frequently asked questions", "https://support.google.com/google-ads/answer/16041383"),
      ("PPC Land: Google lets a like stand in for 5 seconds of viewing in Shorts conversions", "https://ppc.land/google-lets-a-like-stand-in-for-5-seconds-of-viewing-in-shorts-conversions/"),
    ],
  ),
  dict(
    slug="google-ads-under-re-review-status",
    date="2026-11-22",
    modified="2026-11-22",
    platform="Google Ads",
    title="Google explains the “Under re-review” ad status: why approved ads stop serving",
    seo_title="Google Ads “Under re-review” Status Explained: Triggers, Duration & Appeals",
    description="Google has updated its policy documentation to explain the “Under re-review” status: previously approved ads can be re-reviewed when the ad, landing page or account is flagged. The ads show “Eligible (limited)” and don't serve, typically for up to 48 hours.",
    image=None,
    takeaways=[
      "Previously approved ads or assets can be re-reviewed if they, their landing page or the associated account get flagged.",
      "During a re-review, the ad shows as “Eligible (limited)” and does not serve.",
      "Re-reviews typically conclude within 48 hours, though this is not guaranteed.",
      "The re-review itself can't be appealed, because it is not a policy decision. A resulting disapproval or suspension can be.",
    ],
    body="""
<p>Google has updated its policy documentation to explain the <strong>“Under re-review”</strong> ad status, according to PPC News Feed, which reported the change on <strong>November 21, 2026</strong>. The update was spotted by Hana Kobzová. The status itself is not new: advertisers first spotted it in their accounts in August 2026. What's new is Google's official explanation.</p>

<h2>What triggers a re-review</h2>
<p>Ads and assets that were already approved can be reviewed again. According to the updated documentation, a re-review can happen when any of these gets flagged:</p>
<ul>
  <li>the <strong>ad or asset</strong> itself</li>
  <li>its <strong>destination</strong> (the landing page)</li>
  <li>the <strong>associated account</strong></li>
</ul>

<h2>What happens during the re-review</h2>
<div class="tbl"><table>
  <thead><tr><th>Question</th><th>Answer</th></tr></thead>
  <tbody>
    <tr><td>Which status is shown?</td><td>“Eligible (limited)”</td></tr>
    <tr><td>Does the ad serve?</td><td>No. Ads under re-review do not serve.</td></tr>
    <tr><td>How long does it take?</td><td>Re-reviews typically conclude within 48 hours. This is typical, not guaranteed.</td></tr>
    <tr><td>Can I appeal?</td><td>Not the re-review itself, because it is not a policy decision. If it ends in a disapproval or suspension, those decisions can be appealed.</td></tr>
  </tbody>
</table></div>

<h2>Why it matters this week</h2>
<p>Black Friday falls on <strong>November 27, 2026</strong>. Because an ad under re-review does not serve while it shows “Eligible (limited)”, an approved ad can stop delivering without being disapproved, and there is no appeal to speed it up.</p>

<h2>How to check your ads</h2>
<ol>
  <li>In Google Ads, open <strong>Campaigns → Ads</strong> (or <strong>Assets</strong>) and look at the <strong>Status</strong> column.</li>
  <li>Hover over an “Eligible (limited)” status to see the reason: it can mean a re-review or a policy restriction, such as location or age limits.</li>
  <li>If an ad or asset is under re-review, there is no appeal for the re-review itself. If it ends in a disapproval, you can fix the ad or appeal the decision from the <strong>Policy manager</strong>.</li>
</ol>
""",
    faq=[
      ("What does “Under re-review” mean in Google Ads?",
       "A previously approved ad or asset is being reviewed again because the ad, its landing page or the associated account was flagged."),
      ("Does an ad under re-review still serve?",
       "No. During the re-review the ad shows “Eligible (limited)” and does not serve."),
      ("How long does a Google Ads re-review take?",
       "Re-reviews typically conclude within 48 hours, but this is not guaranteed."),
      ("Can I appeal a re-review?",
       "No. The re-review is not a policy decision, so it can't be appealed. If it ends in a disapproval or suspension, you can appeal that decision."),
    ],
    sources=[
      ("PPC News Feed: Google explains “Under re-review” ad status (November 21, 2026)", "https://ppcnewsfeed.com/ppc-news/2026-11/google-explains-under-re-review-ad-status/"),
      ("Google Ads Help: About the ad review process", "https://support.google.com/adspolicy/answer/1722120"),
    ],
  ),
  dict(
    slug="microsoft-ads-bing-ai-overviews-november-2026",
    date="2026-11-20",
    modified="2026-11-20",
    platform="Microsoft Ads",
    title="Microsoft Ads now shows ads in Bing's AI Overviews, plus 5 more November updates",
    seo_title="Microsoft Ads in Bing AI Overviews + What's New in November 2026",
    description="Ads in AI Overviews on Bing are now available in all markets except China, served through existing campaigns including Performance Max and AI Max. Plus AI Max URL inclusions, Discover feed ads, AI content labels, Xbox Video for Brands and the Microsoft Advertising MCP server.",
    image=None,
    takeaways=[
      "Ads can now appear next to AI Overviews on Bing, in all markets except China.",
      "No separate campaign is needed: ads serve through existing campaigns, including Performance Max and AI Max.",
      "AI Max now supports URL inclusions, to choose which site sections it can use.",
      "AI content transparency controls, to declare AI-generated images and videos, are generally available.",
      "Microsoft also announced ads in its new Discover feed and Xbox Video for Brands.",
    ],
    body="""
<p>Microsoft Advertising published its monthly product update on <strong>November 19, 2026</strong>. The biggest change: <strong>ads in AI Overviews on Bing</strong> are now available in all markets except China. Here is everything in the update.</p>

<h2>Ads in AI Overviews on Bing</h2>
<p>AI Overviews are AI-generated summaries in Bing search results. Ads can now appear next to them when an advertiser's offer is relevant. Microsoft's example: a travel offer shown beside an AI-generated itinerary for Snowdonia National Park.</p>
<ul>
  <li><strong>Markets:</strong> “Ads in AI Overviews are now available in all markets except China.”</li>
  <li><strong>Campaigns:</strong> no separate campaign setup is required. Ads serve through existing campaigns, including <strong>Performance Max</strong> and <strong>AI Max</strong>.</li>
  <li><strong>Context:</strong> the placement follows <strong>ads in Copilot</strong>, Microsoft's ads in its AI assistant.</li>
  <li><strong>Not covered in the announcement:</strong> reporting for the placement and specific ad formats.</li>
</ul>

<h2>AI Max URL inclusions</h2>
<p>Rolling out now. Advertisers can specify which sections of their website AI Max can use, both as traffic destinations and as sources for ad text and search term matching. Microsoft's example: adding holiday gift guide pages. It builds on the messaging guidelines Microsoft added to AI Max in October 2026.</p>

<h2>Ads in Discover</h2>
<p>Discover is Microsoft's new AI-powered content feed on the Microsoft Edge desktop new tab page and in Windows. According to Microsoft:</p>
<ul>
  <li>It is backed by trusted publishers and more than 3,500 creators.</li>
  <li>It shows 35% fewer ads per page than classic MSN (October 2026 internal data).</li>
  <li>Ads in Discover show 35% higher viewability and 8–12% higher click-through rates.</li>
  <li>It is live in the US, Canada, UK, Australia and India. Advertisers should contact their account team.</li>
</ul>

<h2>AI content transparency controls</h2>
<p>Now generally available. Advertisers can declare whether images or videos are AI-generated and choose a visible watermark where supported.</p>
<ul>
  <li>Declarations can be managed in bulk through the Ads Studio Library, the APIs and product feeds.</li>
  <li>Microsoft's AI detection signals are available as a reference, but advertisers remain responsible for their declarations.</li>
  <li>Covered: Product Ads, Multimedia Ads, Audience Ads, Display Ads, Video Ads and Performance Max assets.</li>
</ul>

<h2>Xbox Video for Brands</h2>
<p>Introduced earlier in November: full-screen, non-skippable video ads that play before cloud gaming sessions and help eligible players unlock access, without interrupting active gameplay. Advertisers can reuse existing premium video or CTV creative.</p>

<h2>Microsoft Advertising MCP server</h2>
<p>The MCP server connects AI assistants such as Copilot, ChatGPT and Claude to a Microsoft Advertising account, to ask plain-language questions about performance, creative, conversion tracking, targeting and policy reviews, and to make account changes. It has been in open pilot since July 2026.</p>

<h2>Automated bidding upgrade</h2>
<p>The update also recaps the bidding upgrade announced earlier in the week: bids meet CPA and ROAS targets more consistently, adjust nearly twice as fast after target changes, and pace budgets more evenly. <a href="/blog/microsoft-ads-automated-bidding-upgrade.html">Read our full article on the bidding upgrade</a>.</p>
""",
    faq=[
      ("Where are ads in AI Overviews on Bing available?",
       "In all markets except China, according to Microsoft Advertising's November 2026 update."),
      ("Do I need a new campaign to show ads in Bing AI Overviews?",
       "No. Microsoft says no separate campaign setup is required. Ads serve through existing campaigns, including Performance Max and AI Max."),
      ("What are AI Max URL inclusions?",
       "A setting that lets advertisers choose which sections of their website AI Max can use as landing pages and as sources for ad text and search term matching."),
      ("Where is Microsoft's Discover feed available?",
       "On the Microsoft Edge desktop new tab page and in Windows, live in the US, Canada, UK, Australia and India."),
    ],
    sources=[
      ("Microsoft Advertising blog: What's new in Microsoft Advertising this November", "https://about.ads.microsoft.com/en/blog/post/november-2026/put-ai-to-work-engaging-customers-in-more-places-whats-new-in-microsoft-advertising-this-november"),
    ],
  ),
  dict(
    slug="microsoft-ads-automated-bidding-upgrade",
    date="2026-11-19",
    modified="2026-11-19",
    platform="Microsoft Ads",
    title="Microsoft Ads rolls out its biggest bidding upgrade in a decade",
    seo_title="Microsoft Ads Automated Bidding Upgrade: tCPA, tROAS & Pacing (Nov 2026)",
    description="Microsoft Advertising is upgrading its automated bidding models: bids adjust nearly twice as fast to new CPA and ROAS targets, hit targets more consistently and pace budgets more evenly. Here are the details, Microsoft's data and its recommendations.",
    image=None,
    takeaways=[
      "Microsoft Advertising calls it its “biggest upgrade to bidding models in a decade”.",
      "Bids adjust nearly twice as quickly when advertisers change a CPA or ROAS target.",
      "Bids meet CPA and ROAS targets more consistently, and budgets pace more evenly through the day.",
      "The upgrade is applied automatically and is rolling out to more accounts over time.",
      "Microsoft recommends changing targets in 15% steps and not using maximum CPC limits.",
    ],
    body="""
<p>Microsoft Advertising announced on <strong>November 18, 2026</strong> what it calls its <strong>“biggest upgrade to bidding models in a decade”</strong>. The announcement, by Carlo Buchmann, Principal Product Manager at Microsoft Advertising, covers automated bid strategies including <strong>Maximize Conversion Value, Target ROAS, Target CPA</strong> (Maximize Conversions with a CPA target) and <strong>Enhanced CPC</strong>.</p>
<p>The upgrade is applied automatically. Microsoft describes it as “the first stage” of its updates, with improvements rolling out to more accounts over time and “more to come in 2027”.</p>

<h2>What changes</h2>
<ul>
  <li><strong>Speed:</strong> “Bids adjust nearly twice as quickly when advertisers update a CPA or ROAS target.”</li>
  <li><strong>Consistency:</strong> bids meet CPA and ROAS targets more consistently, without sacrificing volume or value.</li>
  <li><strong>Pacing:</strong> budgets pace more evenly throughout the day, and campaigns ramp up to full budget faster.</li>
</ul>

<h2>Microsoft's reported results</h2>
<p>Microsoft shared these figures from its own internal data:</p>
<div class="tbl"><table>
  <thead><tr><th>Bid strategy</th><th>Result</th><th>Data</th></tr></thead>
  <tbody>
    <tr><td>Maximize Conversion Value or Target ROAS</td><td>About 10% more conversion value per click at similar ROAS</td><td>Global, Search and Audience Network, August 2026</td></tr>
    <tr><td>Search campaigns moving from Target CPA to Target ROAS</td><td>About 8% more conversion value on average at similar ROAS</td><td>Global, August–September 2026</td></tr>
    <tr><td>Moving from Enhanced CPC to Maximize Conversions with a CPA target</td><td>About 18% more conversions at a similar cost per action</td><td>Global, June–July 2026</td></tr>
  </tbody>
</table></div>

<h2>Microsoft's recommendations</h2>
<ol>
  <li><strong>Set up conversion tracking.</strong> Automated bidding needs it. Microsoft recommends Universal Event Tracking (UET), with the Conversions API alongside it for broader coverage. Offline conversion import is another option.</li>
  <li><strong>Pick the strategy based on conversion volume.</strong> With at least 5 conversions, start with a conversion-based strategy instead of Enhanced CPC. With fewer than 5, start with Enhanced CPC to build conversion history, then move to Maximize Conversions (with a target CPA) or Maximize Conversion Value (with a target ROAS).</li>
  <li><strong>Change targets in 15% steps.</strong> Targets can be changed at any time, but large CPA increases or ROAS decreases can cause short-term volatility while the system recalibrates. Microsoft recommends changes of 15% at a time, reviewed after one conversion cycle.</li>
  <li><strong>Don't use maximum CPC limits.</strong> According to Microsoft, a max CPC overrides CPA and ROAS targets and can cause missed goals, even when the cap is above the average CPC. Microsoft suggests budgets, bid targets and conversion value rules instead.</li>
  <li><strong>Evaluate at the right level.</strong> Ideally wait for 30 conversions in 30 days, review 1–2 conversion cycles after major changes, and judge results at campaign or portfolio level by conversions and CPA or ROAS, not by keyword CPCs.</li>
</ol>

<h2>Changes that cause volatility</h2>
<p>According to Microsoft, major changes such as launching a new campaign, switching bid strategy, or adding or removing conversion goals tend to cause volatility while the bidding system calibrates.</p>
""",
    faq=[
      ("Do I need to opt in to the new Microsoft Ads bidding models?",
       "No. Microsoft applies the upgrade automatically and is rolling it out to more accounts over time."),
      ("Which bid strategies are affected?",
       "Microsoft's announcement names Maximize Conversion Value, Target ROAS, Target CPA (Maximize Conversions with a CPA target) and Enhanced CPC."),
      ("How much should I change my CPA or ROAS target at once?",
       "Microsoft recommends changing targets in 15% increments and reviewing the results after one conversion cycle."),
      ("Should I use a maximum CPC with automated bidding?",
       "Microsoft does not recommend it: a max CPC overrides CPA and ROAS targets and can cause missed goals, even when it is set above the average CPC."),
    ],
    sources=[
      ("Microsoft Advertising blog: Building the next generation of automated bidding at Microsoft Advertising", "https://about.ads.microsoft.com/en/blog/post/november-2026/building-the-next-generation-of-automated-bidding-at-microsoft-advertising"),
    ],
  ),
  dict(
    slug="meta-ads-5-existing-posts-one-ad",
    date="2026-11-18",
    modified="2026-11-18",
    platform="Meta Ads",
    title="Meta Ads Manager now lets you add up to 5 existing posts in one ad",
    seo_title="Meta Ads: Up to 5 Existing Posts in One Ad (New Ads Manager Option)",
    description="Meta Ads Manager is showing a new option to add up to 5 published posts to a single ad, with Meta showing each person the post they're most likely to engage with. Here's what is confirmed and what is still unknown.",
    image="meta-ads-5-posts-screenshot.jpg",
    shot_label="Meta Ads Manager",
    caption="Meta Ads Manager: the new “0 of 5 posts selected” field under Ad creative",
    takeaways=[
      "Under “Use existing posts”, advertisers can now select up to 5 published posts in one ad.",
      "Meta shows each person the post it predicts they're most likely to engage with.",
      "Before, this setup allowed 1 existing post per ad.",
      "Meta has not published an announcement, help page or rollout details yet.",
    ],
    body="""
<p>Meta Ads Manager is showing a new option for ads built from existing posts: instead of one published post per ad, advertisers can now select <strong>up to 5 posts in a single ad</strong>. The option was shared on LinkedIn by Bram Van der Hallen (Edge.be) on November 17, 2026, and reported by PPC Land the same day. We can also see it in our own Meta Ads Manager account, as the screenshot above shows.</p>
<p>Meta has not announced the change or documented it in its Business Help Center yet, so some details are still unknown. This article covers what can be confirmed from Ads Manager itself.</p>

<h2>Where to find the new option in Ads Manager</h2>
<ol>
  <li>Create or edit an ad and go to the <strong>ad level</strong>.</li>
  <li>Under <strong>Ad setup</strong>, choose <strong>“Use existing posts”</strong>.</li>
  <li>In the <strong>Ad creative</strong> section, the <strong>Posts</strong> field now shows a counter, for example “0 of 5 posts selected”.</li>
  <li>Click <strong>“Select posts”</strong> to pick up to 5 published posts, or enter a post ID.</li>
</ol>
<p>In the accounts where it has appeared, Ads Manager shows this notice: <em>“Now you can select up to 5 posts, and we'll show each person the one they're most likely to engage with.”</em></p>

<h2>How it works</h2>
<p>All selected posts sit inside one ad. For each person who sees the ad, Meta chooses the post it predicts that person is most likely to engage with. Until now, promoting 5 existing posts under the same setup required 5 separate ads.</p>
<p>Ads that use existing posts are different from new ad creatives: they run the original organic post, so the reactions, comments and shares the post already has stay visible on the ad.</p>

<h2>What is still unknown</h2>
<p>Because Meta has not published documentation, these points are not confirmed:</p>
<ul>
  <li><strong>Rollout:</strong> which countries and accounts have the option, and when it will reach everyone.</li>
  <li><strong>Eligibility:</strong> which campaign objectives and placements support it.</li>
  <li><strong>Reporting:</strong> whether results can be broken down per post.</li>
  <li><strong>Selection signal:</strong> Meta describes the choice only as the post a person is “most likely to engage with”. It's not stated whether this follows the ad set's optimisation goal, such as traffic, leads or sales.</li>
  <li><strong>Ad limits:</strong> whether an ad with 5 posts counts as 1 ad towards a Page's ad limit.</li>
  <li><strong>API:</strong> whether the option is available in the Marketing API.</li>
</ul>

<h2>Related Meta features</h2>
<p>The new option sits next to other Meta formats that test several assets inside one ad:</p>
<ul>
  <li><strong>Flexible format ads</strong> let advertisers add up to 10 images and videos to one ad, and Meta chooses which to show.</li>
  <li><strong>Advantage+ creative</strong> enhancements appear in the same Ad creative section of Ads Manager.</li>
</ul>
<p>The difference: flexible format ads use new media files, while this option uses posts that are already published on the Page or Instagram account.</p>
""",
    faq=[
      ("How many existing posts can I add to one Meta ad?",
       "Up to 5, under “Use existing posts” in the Ad creative section of Ads Manager. Previously the limit was 1 post per ad."),
      ("How does Meta choose which post to show?",
       "Meta shows each person the post it predicts they're most likely to engage with. Meta has not published more detail on the selection."),
      ("Is the option available in all accounts?",
       "Not confirmed. Meta has not announced a rollout, so it may only appear in some accounts for now."),
      ("Can I see results per post?",
       "Not confirmed. Meta has not documented per-post reporting for this option yet."),
    ],
    sources=[
      ("PPC Land: One Meta ad can now carry up to 5 existing posts", "https://ppc.land/one-meta-ad-can-now-carry-up-to-5-existing-posts/"),
      ("Screenshot from our Meta Ads Manager account (November 18, 2026)", None),
    ],
  ),

  dict(
    slug="amazon-ads-price-claims-policy",
    date="2026-11-17",
    modified="2026-11-18",
    platform="Amazon Ads",
    title="Amazon Ads bans claims like “Best price” and “Unbeatable price” in ads",
    seo_title="Amazon Ads Pricing Policy Update: “Best Price” Claims Banned (Nov 2026)",
    description="Amazon Ads updated its Pricing and promotions policy on November 15, 2026. Price superlatives like “Best price”, “Unbeatable price” and “Wholesale price” are not allowed on Amazon's own placements. Here are the new rules by placement.",
    image=None,
    takeaways=[
      "Amazon Ads updated its “Pricing and promotions” policy page on November 15, 2026.",
      "Price superlatives and unprovable price claims, like “Best price” or “Unbeatable price”, are not allowed on Amazon retail or non-retail placements.",
      "On Amazon retail, numerical prices or savings are only allowed when Amazon renders them dynamically in the ad.",
      "The page gives no effective date or transition period.",
    ],
    body="""
<p>Amazon Ads updated its <strong>“Pricing and promotions”</strong> policy page on <strong>November 15, 2026</strong>. The page is part of the Policies and guidelines section of the Amazon Ads Support Center, and it sorts the rules by where the ad runs (supply type) instead of by ad product. It gives no effective date, changelog or transition period.</p>
<p>Several other Amazon Ads policy pages show the same update date: Claims and substantiation, Real estate, News and journalism, Animal related products and services, and Gambling and games.</p>

<h2>Price claims that are no longer allowed</h2>
<p>The policy prohibits price superlatives and competitive, misleading or unprovable price claims on Amazon retail and non-retail placements. Amazon lists these as examples (the list is not complete):</p>
<ul>
  <li>“Best price” or “Top price”</li>
  <li>“Unbeatable price”</li>
  <li>“Competitive price”</li>
  <li>“Best possible price”</li>
  <li>“Introductory price”</li>
  <li>“Wholesale price”</li>
  <li>“Never before seen price”</li>
  <li>“Price advantage”</li>
</ul>

<h2>Rules for Amazon retail placements</h2>
<p>Amazon retail covers Amazon.com retail placements and Whole Foods Market digital placements. Here the policy states:</p>
<ul>
  <li><strong>Prices and savings:</strong> “Numerical prices or savings are only permitted when rendered dynamically in the ad by Amazon.” Prices or savings written into the creative itself are not allowed.</li>
  <li><strong>Landing page match:</strong> pricing, savings and promotional claims must match the landing page for the full campaign.</li>
  <li><strong>Multi-product pages and Brand Stores:</strong> when an ad links to a page with several products, at least 10% of the products (or the share required in that country) must carry the maximum saving claimed in the ad.</li>
  <li><strong>Deal teasing</strong> is not allowed.</li>
  <li><strong>Urgency language</strong> that pressures a decision, such as “buy now or regret later”, is not allowed.</li>
</ul>

<h2>Rules for non-retail Amazon placements</h2>
<p>Non-retail supply covers <strong>IMDb, Fire TV and Streaming TV</strong>. Here, claims must be available for the full campaign and must disclose material conditions, such as exclusions, delivery costs, subscriptions or bundles. The ban on price superlatives and unprovable claims also applies.</p>

<h2>Rules for the open internet</h2>
<p>For ads on third-party publisher sites and apps, the advertiser is responsible for accuracy, for complying with applicable laws, and for meeting the publisher's own requirements. The page gives no list of banned wording for this supply type.</p>

<h2>How to check your Amazon ads against the new rules</h2>
<ol>
  <li>Search your headlines, custom images and video copy for the phrases listed above.</li>
  <li>For ads on Amazon retail, remove prices or savings written into the creative. Only prices Amazon shows dynamically are allowed.</li>
  <li>Check that every price, saving or promotion in the ad matches the landing page for the whole campaign.</li>
  <li>For ads that link to a Brand Store or multi-product page, check that at least 10% of the products carry the maximum saving you claim.</li>
  <li>For IMDb, Fire TV and Streaming TV ads, add any material conditions, such as delivery costs or subscriptions.</li>
</ol>
""",
    faq=[
      ("When did Amazon Ads update its pricing policy?",
       "The Pricing and promotions policy page shows an update date of November 15, 2026. Amazon has not given a separate effective date or transition period."),
      ("Can I write prices in my Amazon ad creative?",
       "On Amazon retail placements, numerical prices or savings are only allowed when Amazon renders them dynamically in the ad. Prices written into the creative are not allowed there."),
      ("Which placements does the ban on “Best price” claims cover?",
       "Amazon retail (Amazon.com and Whole Foods Market digital) and non-retail Amazon supply (IMDb, Fire TV and Streaming TV)."),
      ("Is the list of banned phrases complete?",
       "No. Amazon gives the phrases as examples. Any price superlative or competitive, misleading or unprovable price claim is covered."),
    ],
    sources=[
      ("Amazon Ads: Creative acceptance policies", "https://advertising.amazon.com/ad-specs/en/policy/creative-acceptance"),
      ("PPC Land: Amazon bans “best price” claims in ads on its store, IMDb and Fire TV", "https://ppc.land/amazon-bans-best-price-claims-in-ads-on-its-store-imdb-and-fire-tv/"),
    ],
  ),

  dict(
    slug="google-ai-max-search-term-matchtype",
    date="2026-11-16",
    modified="2026-11-18",
    platform="Google Ads",
    title="Google Ads {search_term_matchtype}: how to track AI Max expansion clicks",
    seo_title="Google Ads {search_term_matchtype}: Track AI Max Expansion Clicks",
    description="Google Ads added the {search_term_matchtype} ValueTrack parameter. Here's what each value means and how to separate AI Max expansion clicks from real exact, phrase and broad match clicks.",
    image=None,
    takeaways=[
      "{search_term_matchtype} records the match type of the search term that triggered your ad.",
      "Values: e (exact), p (phrase), b (broad), a (AI Max).",
      "When AI Max expands a keyword, {matchtype} still shows the keyword's match type, while {search_term_matchtype} shows “a”.",
      "It can be used in final URLs, tracking templates and custom parameters.",
    ],
    body="""
<p>Google Ads has added a new ValueTrack parameter, <code>{search_term_matchtype}</code>, to its help documentation. It records the match type of the <strong>search term</strong> that triggered your ad, and it makes it possible to see which clicks came from <strong>AI Max for Search</strong> expansions, even when they were credited to an exact or phrase match keyword.</p>
<p>The parameter was first reported on November 11, 2026 by PPC News Feed. Google has not published a separate announcement or a launch date.</p>

<h2>{matchtype} vs. {search_term_matchtype}</h2>
<p>Google's ValueTrack documentation defines the two parameters like this:</p>
<ul>
  <li><code>{matchtype}</code>: “The match type of the keyword that triggered your ad.”</li>
  <li><code>{search_term_matchtype}</code>: “The match type of the search term that triggered your ad.”</li>
</ul>
<p>Both return the same set of values:</p>
<div class="tbl"><table>
  <thead><tr><th>Value</th><th>{matchtype}</th><th>{search_term_matchtype}</th></tr></thead>
  <tbody>
    <tr><td><code>e</code></td><td>Exact</td><td>Exact</td></tr>
    <tr><td><code>p</code></td><td>Phrase</td><td>Phrase</td></tr>
    <tr><td><code>b</code></td><td>Broad</td><td>Broad</td></tr>
    <tr><td><code>a</code></td><td>AI Max (keywordless match)</td><td>AI Max (expansions and keywordless matches)</td></tr>
  </tbody>
</table></div>

<h2>Why the new parameter matters for AI Max</h2>
<p>With AI Max for Search, Google can match a keyword to search terms beyond its own match type. In that case, <code>{matchtype}</code> still reports the keyword's match type, for example <code>e</code> for an exact match keyword. <code>{search_term_matchtype}</code> reports <code>a</code>, showing the click actually came from an AI Max expansion.</p>
<p>Combined with <code>{targetid}</code> (keywords start with “kwd”, AI Max keywordless matches with “kwl”) and <code>{keyword}</code> (empty for keywordless matches), the parameters separate three types of traffic:</p>
<div class="tbl"><table>
  <thead><tr><th>Traffic type</th><th>{matchtype}</th><th>{search_term_matchtype}</th><th>{keyword}</th></tr></thead>
  <tbody>
    <tr><td>Standard keyword match</td><td>e, p or b</td><td>e, p or b</td><td>Filled</td></tr>
    <tr><td>AI Max expansion of a keyword</td><td>e, p or b</td><td>a</td><td>Filled</td></tr>
    <tr><td>AI Max keywordless match</td><td>a</td><td>a</td><td>Empty</td></tr>
  </tbody>
</table></div>
<p>The scale of AI Max expansions is growing. According to Smarter Ecommerce data reported by PPC Land, the share of exact match impressions served through AI Max expansions rose from about 0% in January 2025 to nearly 29% by July 2026, across 383 million EMEA ecommerce Search impressions with AI Max active. With <code>{matchtype}</code> alone, all of those clicks would have looked like exact match.</p>

<h2>How to set it up</h2>
<ol>
  <li>In Google Ads, open the tracking template at account, campaign or ad group level. ValueTrack parameters can also go in the final URL or in custom parameters.</li>
  <li>Add the parameters to your template. For example:
    <pre><code>{lpurl}?keyword={keyword}&amp;matchtype={matchtype}&amp;search_term_matchtype={search_term_matchtype}</code></pre>
    Keep <code>{lpurl}</code> at the start. Google's AI Max guidance recommends this, because final URL expansion can send clicks to other pages of your site.</li>
  <li>Test the template with the “Test” option in Google Ads before saving.</li>
  <li>In your analytics or CRM, filter the URL parameters:
    <ul>
      <li><strong>AI Max expansion traffic:</strong> matchtype is e, p or b, and search_term_matchtype is a.</li>
      <li><strong>Standard keyword traffic:</strong> search_term_matchtype is e, p or b.</li>
    </ul>
  </li>
</ol>

<h2>AI Max for Search: timeline</h2>
<ul>
  <li><strong>May 2025:</strong> Google launches AI Max for Search campaigns, with search term matching, text customisation and final URL expansion.</li>
  <li><strong>July 2025:</strong> a “Search terms match type” segment is added to the Keywords report.</li>
  <li><strong>September 1, 2026:</strong> Google starts upgrading broad match and automatically created assets campaigns to AI Max for Search.</li>
  <li><strong>November 2026:</strong> <code>{search_term_matchtype}</code> appears in Google's ValueTrack documentation.</li>
</ul>
""",
    faq=[
      ("What does “a” mean in {search_term_matchtype}?",
       "“a” means the search term was matched by AI Max for Search, either as an expansion of one of your keywords or as a keywordless match."),
      ("What is the difference between {matchtype} and {search_term_matchtype}?",
       "{matchtype} is the match type of your keyword. {search_term_matchtype} is the match type of the search term that actually triggered the ad. They differ when AI Max expands a keyword."),
      ("Where can I use {search_term_matchtype}?",
       "Like other ValueTrack parameters, in the final URL, the tracking template or custom parameters."),
      ("Does {search_term_matchtype} work in Performance Max?",
       "Google's help page does not list it for Performance Max. It is documented for Search campaigns, including AI Max for Search."),
    ],
    sources=[
      ("Google Ads Help: Set up tracking with ValueTrack parameters", "https://support.google.com/google-ads/answer/6305348"),
      ("Google Ads Help: About ValueTrack parameters", "https://support.google.com/google-ads/answer/2375447"),
      ("PPC Land: Google's new parameter shows when an “exact” click was really AI Max", "https://ppc.land/googles-new-parameter-shows-when-an-exact-click-was-really-ai-max/"),
    ],
  ),
]
