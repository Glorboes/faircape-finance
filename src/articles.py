"""Articles ("The Logbook") and plain-language guides for Fair Cape Finance.

Each entry is rendered by build.py into its own page. Body text is simple HTML:
<h2> headings become the "In this article" contents automatically.

IMPORTANT: these are starter articles drafted for Fair Cape Finance's advisers to
review, edit and approve before the site goes live. They are general information,
not personalised advice, and figures that change each year are deliberately left out.
"""

CATEGORIES = [
    ("markets", "Markets &amp; economy"),
    ("retirement", "Retirement"),
    ("tax", "Tax"),
    ("estates", "Wills &amp; estates"),
    ("safety", "Staying safe"),
]
CAT_LABEL = dict(CATEGORIES)

AUTHOR = "The Fair Cape Finance team"

ARTICLES = [
    {
        "slug": "article-riding-out-the-squall",
        "cat": "markets",
        "title": "Riding out the squall: <em>why we don't change course every time markets wobble</em>",
        "plain": "Riding out the squall: why we don't change course every time markets wobble",
        "standfirst": "Sharp market falls make headlines and keep people awake at night. Here's how we think about them, and why the calmest response is usually the right one.",
        "date": "2026-12-04", "minutes": 5, "art": "squall", "topic": "investments",
        "short": [
            "Market falls are a normal part of investing, not a sign that something is broken.",
            "Selling after a fall turns a temporary dip on paper into a permanent loss.",
            "The real protection is set up before the storm: the right mix of investments and enough cash on hand.",
        ],
        "body": """
<h2>Squalls are part of the weather</h2>
<p>Anyone who has sailed off the Cape knows the feeling. The sky darkens, the wind picks up, and for a while everything feels uncertain. Then it passes. Squalls are frightening, but they are also a normal part of being at sea.</p>
<p>Share markets behave in much the same way. Every few years something sends prices tumbling: a global crisis, an election, a run of bad economic news. The headlines get louder, and so does the temptation to <em>do something</em>.</p>

<h2>Why selling in a storm rarely helps</h2>
<p>When markets fall, the value of your investments drops on paper. Nothing is lost for good unless you sell. If you sell after a fall, you lock in that loss, and you then face a second, harder decision: when to get back in.</p>
<p>History suggests that some of the strongest days in the market tend to come soon after the worst ones. Investors who sit on the sidelines waiting for the all-clear often miss the very recovery they were hoping for.</p>
<blockquote class="pull">We can't control the wind. We can make sure the boat was built for it before you left the harbour.</blockquote>

<h2>The real work happens before the storm</h2>
<p>A good skipper doesn't start reefing the sails once the squall arrives. The preparation happens beforehand. In investing, that means:</p>
<ul>
  <li><strong>The right mix for your stage of life.</strong> Money you need soon shouldn't be exposed to the ups and downs of the share market.</li>
  <li><strong>Enough cash on hand.</strong> If you're drawing an income, having a year or two of spending set aside means you're never forced to sell at a bad time.</li>
  <li><strong>Spreading your risk.</strong> Different kinds of investments, and different parts of the world, rarely all fall at once.</li>
</ul>

<h2>When a change of course does make sense</h2>
<p>Holding steady doesn't mean never adjusting. If your circumstances have changed, if you've retired, if you need the money sooner than planned, or if a fall has shown you're carrying more risk than you can sleep with, then it's worth reviewing your plan. The key is to make that decision calmly and on purpose, not in a panic on the worst day of the year.</p>
""",
        "takeaway": "If a market fall has unsettled you, don't act on the headlines. Call us instead. We'll look at what you actually hold, how much of it you need in the next few years, and whether your plan still fits your life.",
        "questions": ["How much of my money is exposed to the share market?", "Do I have enough cash set aside so I'm never forced to sell?", "Is my current mix still right for my stage of life?"],
    },
    {
        "slug": "article-before-the-tax-year-ends",
        "cat": "tax",
        "title": "Before the tax year ends: <em>five allowances worth a second look</em>",
        "plain": "Before the tax year ends: five allowances worth a second look",
        "standfirst": "South Africa's tax year closes at the end of February. A short check now can mean keeping more of your money working for you, quite legally.",
        "date": "2026-11-27", "minutes": 4, "art": "tax", "topic": "tax",
        "short": [
            "The tax year runs from 1 March to the end of February. Some allowances can't be carried forward.",
            "Tax-free savings, retirement annuities and the interest exemption are the most commonly under-used.",
            "Limits change from year to year, so always check the current figures before you act.",
        ],
        "body": """
<h2>Catch the wind while it's blowing</h2>
<p>Some tax allowances work like a favourable wind: if you don't use them in the current tax year, they're gone. With the tax year ending in February, the months before are a sensible time to look over what's available to you.</p>
<p>Here are five areas we most often find people haven't made full use of.</p>

<h2>1. Tax-free savings accounts</h2>
<p>Growth, interest and dividends inside a tax-free savings account aren't taxed at all. There is an annual contribution limit and a lifetime limit of R500,000. Unused annual allowance <strong>does not roll over</strong>, and going over the limit attracts a heavy penalty, so it pays to keep track if you hold more than one account.</p>

<h2>2. Retirement annuity contributions</h2>
<p>Contributions to a retirement annuity, pension or provident fund are tax-deductible up to 27.5% of your income, within an annual cap. For many people, especially those with income from investments or self-employment, a top-up before February can reduce this year's tax bill.</p>

<h2>3. The interest exemption</h2>
<p>A portion of the interest you earn in South Africa each year is tax-free, and the exemption is higher once you turn 65. If you hold a lot of cash, it's worth checking whether some of it would be better placed elsewhere.</p>

<h2>4. Capital gains, little by little</h2>
<p>A portion of capital gains each year is excluded from tax. Rather than selling a large investment all at once, spreading sales across tax years can sometimes reduce the tax payable. This needs careful thought, so talk to us before you sell.</p>

<h2>5. Medical expenses</h2>
<p>Medical scheme contributions and qualifying out-of-pocket medical expenses earn tax credits, and the rules are more generous for people over 65. Keep your receipts together; they can make a real difference when your return is assessed.</p>
<blockquote class="pull">Tax planning isn't about clever tricks. It's about not leaving money on the table that the law says is yours.</blockquote>
""",
        "takeaway": "We don't print allowance limits here because they change with each Budget. Book a short year-end review and we'll check your position against the current rules from SARS before the February deadline.",
        "questions": ["Have I used this year's tax-free savings allowance?", "Would a retirement annuity top-up reduce my tax this year?", "Am I holding more cash than makes sense, given the interest exemption?"],
    },
    {
        "slug": "article-two-pot-think-twice",
        "cat": "retirement",
        "title": "The two-pot system: <em>think twice before dipping into your savings pot</em>",
        "plain": "The two-pot system: think twice before dipping into your savings pot",
        "standfirst": "Since September 2024, many retirement savers can withdraw part of their savings each year. Just because you can doesn't always mean you should.",
        "date": "2026-11-13", "minutes": 5, "art": "pots", "topic": "retirement",
        "short": [
            "Contributions are now split: one-third to a savings pot you can access, two-thirds to a retirement pot you can't touch until retirement.",
            "Withdrawals from the savings pot are taxed at your marginal rate, often more than people expect.",
            "Every rand withdrawn today is a rand, plus its growth, that won't be there when you retire.",
        ],
        "body": """
<h2>What the two-pot system is</h2>
<p>South Africa's two-pot retirement system started on 1 September 2024. Since then, new contributions to most retirement funds are split in two:</p>
<ul>
  <li><strong>The savings pot</strong> receives one-third of contributions. You can make one withdrawal a year (a minimum of R2,000) before retirement.</li>
  <li><strong>The retirement pot</strong> receives two-thirds. It stays locked until retirement and must be used to provide an income.</li>
</ul>
<p>Savings built up before September 2024 sit in a separate <strong>vested pot</strong>, which follows the old rules.</p>

<h2>A safety valve, not a spending account</h2>
<p>The system was designed to help people in genuine financial emergencies without them having to resign to get at their savings. That's a real improvement. But it also makes it very easy to borrow from your future self.</p>
<p>Withdrawals are added to your income and taxed at your marginal rate. For someone in a middle or higher tax bracket, a significant part of the withdrawal goes straight to SARS. Some funds also charge an administration fee for each withdrawal.</p>
<blockquote class="pull">A small leak below the waterline doesn't seem urgent. Over twenty years, it can be the difference between a comfortable passage and a difficult one.</blockquote>

<h2>The cost you don't see</h2>
<p>The bigger cost is the growth you give up. Money left invested for another ten or fifteen years can grow to several times its current value. Withdraw it now, and that future growth disappears with it.</p>

<h2>When a withdrawal might make sense</h2>
<p>There are times when using your savings pot is a reasonable choice: to settle expensive debt, to deal with a genuine emergency, or to avoid something worse. The point is to make the decision deliberately, with the full cost in view, not on impulse.</p>
""",
        "takeaway": "Before you submit a withdrawal claim, ask us to work out what it will actually cost you in tax and lost growth, and whether there's a better way to meet the need.",
        "questions": ["How much would I actually receive after tax?", "What could this money grow to if I leave it invested?", "Is there a cheaper way to cover this expense?"],
    },
    {
        "slug": "article-rand-weather-vane",
        "cat": "markets",
        "title": "The rand as a weather vane: <em>what currency swings mean for your savings</em>",
        "plain": "The rand as a weather vane: what currency swings mean for your savings",
        "standfirst": "The rand swings with global sentiment, local politics and commodity prices. You can't control it, but you can make sure your savings aren't at its mercy.",
        "date": "2026-10-30", "minutes": 4, "art": "offshore", "topic": "investments",
        "short": [
            "The rand is one of the more volatile currencies in the world, and much of what we buy is priced in dollars.",
            "Holding some investments offshore spreads your risk across different economies and currencies.",
            "Offshore isn't automatically better. The right amount depends on what you'll spend your money on.",
        ],
        "body": """
<h2>Watching which way the wind blows</h2>
<p>Like a weather vane, the rand turns quickly with every change in the wind: news from Washington, a shift in commodity prices, an election at home. It can move by several percent in a matter of weeks.</p>
<p>This matters more than many people realise. Fuel, medicines, cars, electronics and overseas travel are all priced, directly or indirectly, in foreign currencies. When the rand weakens, your rands simply buy less.</p>

<h2>Why spreading your sails makes sense</h2>
<p>Investing part of your savings offshore means you own a share of companies and economies beyond South Africa. When the rand weakens, those investments are typically worth more in rands, which can soften the blow.</p>
<p>South African retirement funds can invest up to 45% of their assets offshore under Regulation 28. Outside of retirement funds, individuals can invest offshore directly or through local unit trusts that hold global assets, within limits set by the Reserve Bank.</p>
<blockquote class="pull">The aim isn't to bet against the rand. It's to make sure a single currency can't capsize your plans.</blockquote>

<h2>How much is enough?</h2>
<p>There's no single right answer. If you plan to retire in Cape Town and your expenses are mostly local, holding all your money offshore brings its own risk: a stronger rand would shrink it. If your children live overseas or you travel often, you may need more.</p>
<p>Costs and tax matter too. Some offshore structures are more expensive than they first appear, and the tax treatment varies. We'll always show you the full picture, in rands, before you decide.</p>
""",
        "takeaway": "Don't make offshore decisions on the back of a bad week for the rand. A good plan sets the right balance in advance, based on where you'll actually spend your money.",
        "questions": ["How much of my money is invested offshore today?", "Does that match where I'll spend it in retirement?", "What does each option cost, in rands, every year?"],
    },
    {
        "slug": "article-living-annuity-drawdown",
        "cat": "retirement",
        "title": "Living annuities: <em>setting an income that lasts the whole voyage</em>",
        "plain": "Living annuities: setting an income that lasts the whole voyage",
        "standfirst": "A living annuity lets you choose how much income to draw each year. That freedom is valuable, and it's also where many retirement plans quietly run aground.",
        "date": "2026-10-16", "minutes": 5, "art": "horizon", "topic": "retirement",
        "short": [
            "You can draw between 2.5% and 17.5% of a living annuity's value each year.",
            "Drawing too much in the early years is the most common reason savings run out.",
            "Review your drawdown every year on the policy anniversary, not only when markets move.",
        ],
        "body": """
<h2>Freedom with responsibility</h2>
<p>When you retire, a living annuity is one of the most common ways to turn your retirement savings into a monthly income. Your money stays invested, and each year you choose an income of between 2.5% and 17.5% of its value.</p>
<p>That flexibility is a real advantage. But unlike a guaranteed annuity, nobody promises that the money will last. That responsibility rests with you and your adviser.</p>

<h2>The danger of a generous start</h2>
<p>It's tempting to draw a high income in the early years of retirement, when you're active and want to travel. The problem is that drawing more than your investments earn eats into the capital itself. Each year the remaining amount has to work harder, and the decline can speed up.</p>
<p>Retirement can easily last thirty years. Rising costs, especially healthcare, mean you'll usually need <em>more</em> income later, not less.</p>
<blockquote class="pull">Ration the water at the start of the voyage, and you'll still have some when you need it most.</blockquote>

<h2>Signs you may be drawing too much</h2>
<ul>
  <li>The rand value of your annuity is shrinking year after year.</li>
  <li>Your drawdown percentage keeps creeping up just to keep the same income.</li>
  <li>You've drawn from it during a market fall without adjusting.</li>
</ul>

<h2>Keeping your course</h2>
<p>You can change your drawdown rate once a year, on your policy's anniversary. We'd suggest treating that date like a scheduled check of your bearings: look at what you've drawn, how the investments have done, and whether your plan still holds for the years ahead.</p>
<p>For some people, combining a living annuity with a guaranteed annuity gives the best of both: a dependable base income, with flexibility on top.</p>
""",
        "takeaway": "If you're already drawing from a living annuity, bring your latest statement to a review. We'll show you, in plain numbers, how long your income is likely to last at the current rate.",
        "questions": ["What percentage am I drawing today?", "How long is my money likely to last at this rate?", "Would part of my savings be better in a guaranteed annuity?"],
    },
    {
        "slug": "article-will-after-life-changes",
        "cat": "estates",
        "title": "Retirement, remarriage, grandchildren: <em>when your will needs a fresh look</em>",
        "plain": "Retirement, remarriage, grandchildren: when your will needs a fresh look",
        "standfirst": "A will written twenty years ago may no longer say what you want. Life's big changes are the natural moments to check it.",
        "date": "2026-10-02", "minutes": 4, "art": "harbour", "topic": "wills",
        "short": [
            "Marriage, divorce, a new grandchild, retirement or selling a home can all change what your will should say.",
            "An out-of-date will can leave assets to the wrong people, or leave loved ones with unnecessary delays and costs.",
            "Keep the original safe, and make sure someone you trust knows where it is.",
        ],
        "body": """
<h2>A chart that needs updating</h2>
<p>No sailor would navigate today using a chart from twenty years ago. Sandbanks shift, harbours change, new hazards appear. Your will is much the same. It was right for the life you had when you signed it, but life rarely stands still.</p>

<h2>Moments that call for a review</h2>
<ul>
  <li><strong>Marriage or remarriage.</strong> Your marital regime affects how your estate is divided, and a new spouse may need to be provided for.</li>
  <li><strong>Divorce.</strong> The law gives some protection, but only for a limited time. It's far safer to update your will promptly.</li>
  <li><strong>Grandchildren.</strong> You may want to provide for them, possibly through a trust if they're still young.</li>
  <li><strong>Retirement or selling property.</strong> Your assets may look very different from when you wrote your will.</li>
  <li><strong>The death of an heir or executor.</strong> If someone you named has passed away, your wishes may no longer work as intended.</li>
</ul>
<blockquote class="pull">A clear, current will is one of the kindest things you can leave the people you love.</blockquote>

<h2>Getting the formalities right</h2>
<p>In South Africa, a will must be in writing, signed by you on every page and witnessed by two competent witnesses who are not beneficiaries. Small mistakes can make a will invalid, and if that happens, the law of intestate succession decides who inherits instead.</p>

<h2>Don't forget the practical details</h2>
<p>Choose an executor who is able and willing to do the job, and think about how your estate will have the cash to cover debts, taxes and winding-up costs without forcing the sale of a family home. Then keep the original somewhere safe, and tell someone you trust where to find it.</p>
""",
        "takeaway": "If your will is more than five years old, or your life has changed since you signed it, it's worth a review. Print our will checklist to gather your thoughts before we talk.",
        "questions": ["Does my will still reflect my family today?", "Will my estate have enough cash to settle costs and taxes?", "Is my chosen executor still the right person?"],
    },
    {
        "slug": "article-spotting-investment-scams",
        "cat": "safety",
        "title": "Hidden rocks: <em>how to spot an investment scam before it's too late</em>",
        "plain": "Hidden rocks: how to spot an investment scam before it's too late",
        "standfirst": "Scammers are polished, persuasive and increasingly targeting retirees. A few simple checks can keep you well clear of the rocks.",
        "date": "2026-09-18", "minutes": 4, "art": "rocks", "topic": "investments",
        "short": [
            "Promises of high, guaranteed returns with little or no risk are the clearest warning sign.",
            "Always check that the person and business are licensed on the FSCA's public register.",
            "Never feel rushed. A legitimate adviser will always give you time to think and ask questions.",
        ],
        "body": """
<h2>Not every light is a lighthouse</h2>
<p>In the days of sail, wreckers would sometimes light false beacons to lure ships onto the rocks. Today's investment scams work in a similar way: a friendly voice, a professional website, and an offer that seems too good to pass up.</p>
<p>Retirees are often targeted because they have savings to invest, and because a scam can be dressed up as a safe, steady income. Anyone can be caught out, including careful, intelligent people.</p>

<h2>Warning signs to watch for</h2>
<ul>
  <li><strong>Guaranteed high returns.</strong> Real investments that offer higher returns always carry higher risk. Anyone promising otherwise is not being honest.</li>
  <li><strong>Pressure to act quickly.</strong> “This offer closes today” is a sales tactic, not a reason.</li>
  <li><strong>Secrecy or complexity.</strong> If you can't explain the investment to a friend, or you're asked to keep it quiet, walk away.</li>
  <li><strong>Payment to a personal account.</strong> Legitimate investments are paid to the product provider, never to an individual.</li>
  <li><strong>Unsolicited contact.</strong> A cold call, a WhatsApp message or a social media advert about an investment opportunity should put you on guard.</li>
</ul>
<blockquote class="pull">If it sounds too good to be true, it almost always is. That old saying has saved more savings than any regulation.</blockquote>

<h2>Three checks before you invest</h2>
<p><strong>First,</strong> check that the person and the business are authorised financial services providers on the Financial Sector Conduct Authority's public register. <strong>Second,</strong> ask for everything in writing, including all fees. <strong>Third,</strong> talk it over with someone you trust before signing anything.</p>

<h2>If you think you've been targeted</h2>
<p>Stop all payments, contact your bank immediately and report it to the FSCA and the South African Police Service. Don't be embarrassed. Reporting a scam helps protect others.</p>
""",
        "takeaway": "If someone has offered you an investment and something doesn't feel right, call us for a second opinion. There's no charge for asking, and no question is too small.",
        "questions": ["Is this person licensed to give financial advice?", "Who actually holds my money, and how can I check?", "What are all the fees, in writing?"],
    },
]

# ------------------------------------------------------------------ guides (Learn section)
GUIDES = [
    {
        "slug": "investing",
        "cat": "Investing", "kicker": "Set a course for growth",
        "title": "Understanding your investments: <em>four questions to ask</em>",
        "plain": "Understanding your investments: four questions to ask",
        "standfirst": "You don't need to be an expert to invest well. You do need to understand what you own, what it costs and whether it fits your plans.",
        "minutes": 5, "art": "invest", "topic": "investments",
        "short": [
            "Know what you are invested in, and why.",
            "Understand the risk you are taking, and how long your money has to grow.",
            "Ask for the total yearly cost of every investment, in rands.",
        ],
        "body": """
<h2>1. What am I invested in?</h2>
<p>Every investment ultimately holds some combination of four building blocks: <strong>cash</strong>, <strong>bonds</strong> (lending to governments or companies), <strong>property</strong> and <strong>shares</strong> (owning part of a business). Each behaves differently. Cash is steady but grows slowly; shares can grow strongly over time but rise and fall along the way.</p>
<p>Your statement should tell you how your money is split between these. If it doesn't, ask.</p>

<h2>2. How much risk am I taking?</h2>
<p>Risk isn't something to avoid entirely. It's the price of growth. The question is whether the level of risk matches <em>when you'll need the money</em>. Money for next year's expenses belongs in calm water. Money you won't touch for ten years can ride out a few storms.</p>
<blockquote class="pull">The right investment isn't the one with the best recent returns. It's the one you can stick with through rough weather.</blockquote>

<h2>3. What does it cost?</h2>
<p>Costs are taken quietly from your investment every year, whether returns are good or bad. Look for the <strong>total investment charge</strong> (TIC) or the <strong>effective annual cost</strong> (EAC), which brings fund, platform and advice fees together into one percentage. Then ask for it in rands: 1.5% of R1 million is R15,000 a year.</p>

<h2>4. Does it fit my goals?</h2>
<p>Finally, step back. What is this money for: income in retirement, help for your children, a legacy, a rainy-day fund? Each goal may need a different approach. A good plan connects every investment to a purpose.</p>
""",
        "takeaway": "Bring your latest investment statements to a first conversation. We'll go through these four questions with you, in plain language, and show you every cost in rands.",
        "questions": ["What am I invested in today, and why?", "What is my total yearly cost, in rands?", "Is my risk level right for when I need the money?"],
    },
    {
        "slug": "tax",
        "cat": "Tax", "kicker": "More wind in your sails",
        "title": "Tax and your savings: <em>the allowances that matter</em>",
        "plain": "Tax and your savings: the allowances that matter",
        "standfirst": "Tax touches your income, your investments, your retirement savings and, eventually, your estate. Here's a plain-language map of where it applies.",
        "minutes": 5, "art": "tax", "topic": "tax",
        "short": [
            "Interest, dividends and capital gains are each taxed differently.",
            "Tax-free savings and retirement funds are the two biggest tools most people have.",
            "Estate duty and executor's fees are worth planning for in advance.",
        ],
        "body": """
<h2>How your investment returns are taxed</h2>
<ul>
  <li><strong>Interest</strong> is added to your income and taxed at your marginal rate, after an annual exemption that is higher for people over 65.</li>
  <li><strong>Dividends</strong> from South African shares have dividends tax withheld before they reach you.</li>
  <li><strong>Capital gains</strong>, the growth when you sell an investment or property, are partly included in your taxable income, after an annual exclusion.</li>
</ul>

<h2>Tax-free savings accounts</h2>
<p>Inside a tax-free savings account, interest, dividends and growth are completely tax-free. There is an annual contribution limit and a lifetime limit of R500,000. Contributions above the limit are penalised, so keep track if you have more than one account.</p>

<h2>Retirement funds</h2>
<p>Contributions to pension, provident and retirement annuity funds are tax-deductible, within limits. Growth inside the fund is tax-free. Tax is paid later, when you take a lump sum or draw an income, often at a lower rate than while you were working.</p>
<blockquote class="pull">Good tax planning is simply making sure every rand is in the right place, for the right reason.</blockquote>

<h2>Tax and your estate</h2>
<p>When you pass away, your estate may be liable for estate duty, capital gains tax and executor's fees. Assets left to a surviving spouse are generally exempt from estate duty. Planning ahead can make sure your estate has enough cash to settle these costs without forcing the sale of assets your family would rather keep.</p>
""",
        "takeaway": "Tax rules and limits change with every Budget, so we always check advice against the current rules from SARS. Bring your latest tax assessment to our first conversation.",
        "questions": ["Am I using my tax-free and retirement allowances well?", "How are my current investments taxed?", "What taxes and costs will my estate face?"],
    },
    {
        "slug": "wills",
        "cat": "Wills &amp; estates", "kicker": "Safe harbour",
        "title": "Why your will matters: <em>a gesture of care</em>",
        "plain": "Why your will matters: a gesture of care",
        "standfirst": "A valid will records your wishes for your estate. Without one, the law of intestate succession decides who inherits, and your loved ones face a harder passage.",
        "minutes": 4, "art": "harbour", "topic": "wills",
        "short": [
            "Without a valid will, the Intestate Succession Act decides who inherits.",
            "A will must be signed on every page and witnessed by two competent witnesses.",
            "Review your will whenever your family or circumstances change.",
        ],
        "body": """
<h2>What happens without a will</h2>
<p>If you pass away without a valid will, your estate is divided according to the Intestate Succession Act. The law sets out a fixed order: spouses, children, parents, siblings. It may not match what you would have wanted, and it can't take account of stepchildren, partners you aren't married to, or causes you care about.</p>

<h2>Before you speak to a professional</h2>
<p>Think of this as preparing the boat before a voyage. A few simple steps now can save your loved ones confusion later.</p>
<ol class="steps" role="list">
  <li>List your assets, debts and the people you want to provide for.</li>
  <li>Consider whom you would like to nominate as executor.</li>
  <li>Think about guardians and arrangements for any minor children.</li>
  <li>Gather any existing will and note where the original is kept.</li>
  <li>Write down any questions you'd like to ask.</li>
</ol>
<blockquote class="pull">A clear will doesn't just divide an estate. It spares the people you love from guessing.</blockquote>

<h2>Making it valid</h2>
<p>Under the Wills Act, a will must be in writing and signed by you on every page, in the presence of two competent witnesses aged 14 or older, who also sign. Witnesses (and their spouses) should not be beneficiaries. Small mistakes can make a will invalid, so qualified help is worth it.</p>

<h2>Keeping it current and safe</h2>
<p>Review your will after marriage, divorce, the birth of a grandchild or the sale of a property. Keep the original in a safe place, and make sure someone you trust knows where it is. After death, the original must be lodged with the Master of the High Court.</p>
<p><a class="source-link" href="https://www.justice.gov.za/master/wills.html" target="_blank" rel="noopener">Read the Department of Justice guidance on wills (opens in a new tab)</a></p>
""",
        "takeaway": "Signing and witnessing requirements matter. Print our will checklist, gather your thoughts, and we'll help you work out what to discuss when your will is drawn up.",
        "questions": ["Is my current will valid and up to date?", "Who should I nominate as executor?", "What will it cost to wind up my estate?"],
        "extra_buttons": [("Print the will checklist", "will-checklist.html")],
    },
    {
        "slug": "retirement",
        "cat": "Retirement", "kicker": "The next horizon",
        "title": "Thinking about retirement: <em>start with the life you want</em>",
        "plain": "Thinking about retirement: start with the life you want",
        "standfirst": "Retirement planning begins with a few useful questions, not a spreadsheet. Use these as prompts for a conversation with a qualified adviser.",
        "minutes": 4, "art": "horizon", "topic": "retirement",
        "short": [
            "Start with the life you imagine, then work out what it will cost.",
            "Retirement can last 30 years or more, so plan for rising costs, especially healthcare.",
            "Review your plan every year, and whenever life changes.",
        ],
        "body": """
<h2>Questions worth asking</h2>
<p>Before setting a course, a good navigator asks where you're heading, what supplies are on board and what weather might lie ahead.</p>
<ol class="steps" role="list">
  <li>When would you like work to become optional?</li>
  <li>What might your everyday expenses look like?</li>
  <li>Which savings, pensions and other assets do you already have?</li>
  <li>How could inflation, healthcare costs and a longer retirement affect your plan?</li>
  <li>How much flexibility do you need along the way?</li>
</ol>

<h2>Turning savings into income</h2>
<p>At retirement, most retirement fund savings must be used to buy an annuity that pays you an income. A <strong>guaranteed annuity</strong> pays a set income for life, however long you live. A <strong>living annuity</strong> keeps your money invested and lets you choose your income, but the money can run out if you draw too much. Many people use a combination of the two.</p>
<blockquote class="pull">A good retirement plan isn't about the biggest number. It's about an income you can rely on, for as long as you need it.</blockquote>

<h2>Keep checking your bearings</h2>
<p>Review your assumptions every year, and whenever life changes. Markets, tax rules, your health and your family all shift over time, and your plan should shift with them. Our growth calculator illustrates compounding; it doesn't assess whether you're ready to retire.</p>
""",
        "takeaway": "Bring your retirement fund statements and a rough idea of your monthly spending to a first conversation. We'll help you see how far your savings could take you.",
        "questions": ["When could work become optional for me?", "Will my savings last as long as I do?", "Which kind of annuity suits me?"],
        "extra_buttons": [("View preparation checklists", "documents.html")],
    },
]

GLOSSARY = [
    ("Annuity", "A product that turns your retirement savings into a regular income."),
    ("Asset allocation", "How your money is split between cash, bonds, property and shares."),
    ("Beneficiary", "A person or organisation who receives something from your will, policy or fund."),
    ("Capital gains tax", "Tax on part of the growth when you sell an investment or property for more than you paid."),
    ("Compound growth", "Earning returns on your returns, so growth gathers pace over time, like a rising tide."),
    ("Diversification", "Spreading your money across different investments so one bad patch doesn't sink the whole boat."),
    ("Drawdown rate", "The percentage of a living annuity you take as income each year (between 2.5% and 17.5%)."),
    ("Effective annual cost (EAC)", "One percentage that shows the total yearly cost of an investment, including advice and admin fees."),
    ("Executor", "The person or firm responsible for winding up your estate according to your will."),
    ("Inflation", "Prices rising over time, which means each rand buys a little less each year."),
    ("Intestate", "Dying without a valid will. The Intestate Succession Act then decides who inherits."),
    ("Living annuity", "A retirement income product where your money stays invested and you choose how much to draw."),
    ("Regulation 28", "Rules that limit how much retirement fund money can sit in riskier assets, including offshore."),
    ("Tax-free savings account", "An account where interest, dividends and growth are free of tax, within yearly and lifetime limits."),
]
