"""Who is right: THE ARGUMENT MAP of the hawks' strong claim (Nov 29, 2026; asked for by the owner in chat).

One page, made for a desktop and a phone: the chain of four links between a lead of months and a lasting lead, with
Anthropic's own words for each link, how firmly it puts each, today's reading from the verdict's Part 5, and, below the
figure, what supports each link and what cuts against it. Nothing here is typed into the page by hand: the text below
cites checked facts by id ({{id id}}, the verdict's own tokens); the build STOPS when an id names no fact, when a
quotation is not found in the saved page (scripts/cn_srclib.has) or the saved words of a fact its passage cites, or when
the planted false quotation is found. It changes no file of the verdict, the slides or the site.

Run:  python3 -I research/who_is_right_20261126/figures/argument_map/build_argument_map.py [--check]
Writes (not with --check): argument_map.html and argument_map.cited.tsv beside this script."""
import base64, datetime, html, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# Inside the public repository (a public_inputs folder beside this script) the facts and the saved pages' passages come from
# publib, a stand-in over that folder; here, from the project's fact tables and saved pages.
PUBLIC = (Path(__file__).resolve().parent / 'public_inputs').is_dir()
if PUBLIC:
    import publib as L
    W = L
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'scripts'))
    import cn_srclib as L
    import wr_leads_lanes as W
import argmap_parts as A

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'index.html' if PUBLIC else HERE / 'argument_map.html'   # the public repository's page is its index.html
KIT = HERE.parent / 'kit_v2'
TOK = re.compile(r'\{\{([^}]*)\}\}')
QUO = re.compile(r'"([^"]+)"')

KICKER = "The hawks' strong claim, mapped"
TITLE = "The hawks' case for a lasting lead is a chain of four links. Anthropic states each one"
DECK = ("On the route America's chip hawks describe, keeping advanced chips from China's AI companies turns a lead of "
        "months into a lasting one. Anthropic, an American AI lab that argues for the controls, sets that route out in "
        "a paper of May 14, 2026. Its reason for acting now rests on two premises beneath the chain: that China's labs are close behind, and that "
        "transformative AI arrives by about 2028 {{zs401 e03}}. It also judges it highly likely that \"we will look back on 2026 as the breakaway opportunity for American AI\", "
        "with American labs ahead in models, chips and capital {{e03}}. "
        "Today China's best model trails by about seven months on Epoch AI's index of model scores {{c03 s17}}. "
        "None of the first three links is established; the fourth depends on them. On the record to date this project's full "
        "verdict, not yet published, leans neither way on the strong claim: the newest observations, of autumn 2026, each concern one lab, mostly by its own figures.")
GROUPS = ("Three things that must hold together", "And what must follow")

# The structure (Nov 29): China catching up and transformative systems arriving justify the urgency; then the four links of how acting
# would widen the gap. The first premise's reading follows the verdict (the lag); the second's is this page's own, from the facts cited
# (the verdict's Part 6 treats the urgency).
CLOSE = dict(
    pid='pa', claim="China's labs are close behind, and could catch up",
    firm="as fact that they are close; that they catch up, in its scenario where America does not act or loosens its controls",
    # the paper's own sentence for the premise (Nov 30, a reader's finding): the earlier card sentence, "AI labs in China have been
    # able to stay close on intelligence through two workarounds", is its diagnosis of how they stay close (the leak, link 3)
    quote='"on model intelligence, AI labs in the People\'s Republic of China (PRC), under the jurisdiction and control of the Chinese Communist Party (CCP), are not far behind" {{zs401}}',
    by="Anthropic, May 14, 2026",
    # Nov 30: "wider since early 2025" held for the two series the page fitted; a third long series, Artificial Analysis's own
    # leaderboard recounted twice inside the Internet Archive's monthly copies (am22), held level, so the status names the count
    # Dec 1: a fourth long series, Artificial Analysis's Progress Index (am39, counted twice), narrows, and the direction on Epoch
    # AI's index turns on the start, so the status no longer counts records
    status="Close behind, by months; the records disagree on whether the lag is growing",
    note="About seven months on Epoch AI's index today, up from about one, by this page's rule, when DeepSeek's R1 came out in "
         "January 2025 (Epoch AI's own count, to January 2026, never went under four). Four long records, two of them one company's, split on the direction since then. "
         "LMArena's lag has widened. So has Epoch AI's, but its six ways of measuring disagree when the line starts in any month from August 2025 to January 2026, and started in January 2024 it narrows, though two outside straight-line fits widen. "
         "Artificial Analysis's own leaderboard, as the Internet Archive saved it, held level to June 2026, at about 3.7 months, but narrows from most other starting months. "
         "Its Progress Index has narrowed, to 2.8 months, though by this page's rule most of the narrowing rests on one American model, OpenAI's o1-preview. "
         "Leaving out one model at a time changes the size of every trend since R1 but turns none of the three that moved (on Epoch AI's, by the five of its six ways that could be refitted); the level one can go either way. "
         "In score, on scales that cannot be set against each other, two measures put the gap at about 3% (one as of March 2026), Epoch AI's index at 12 of the leader's 173 points "
         "and Artificial Analysis's newest at 18 of 65.",
    own=[
        'The same paper says China\'s labs "have only built models close in intelligence to America\'s because of their talent, their knack for exploiting loopholes around these export controls, and their large-scale distillation attacks" {{zs401}}, and names "two workarounds": chips smuggled or rented abroad, and copying American models and using them "as tools to accelerate their own AI R&D" {{zs401}}. It puts the American lead at "at least several months", estimates that "are necessarily uncertain" {{zs401}}. China\'s commerce ministry, answering an American security advisory of September 2026, called the charge of "industrial-scale" copying "groundless and legally unsound" {{i25}}; link 3 sets out the evidence.',
        'Its second scenario, if America does not act: "AI firms in China have quickly taken advantage—catching up to the frontier and even overtaking America" {{zs401}}; told in full, that scenario has China\'s models "only a few months behind US models" {{e03}}. Its aim is a lead of 12 to 24 months by 2028 {{j75}}; today\'s seven months lies between the two. The window to lock in that lead "will not necessarily remain open for long" {{j75}}. Of computing today, by contrast, it says "the compute gap appears to be widening" {{zs401}}.',
    ],
    pro=[
        'Stanford\'s AI Index 2026: the US-China model gap "has effectively closed"; the two countries\' models "have traded places at the top of performance rankings multiple times since early 2025", in rankings it does not name. The figures it gives for the gap are LMArena\'s human-preference ratings, on which the top US model led by 2.7% in March 2026 {{c17}}. Bloomberg Intelligence, as China Daily, a state paper, relays it in October 2026: Chinese models have narrowed the performance gap to around 3%, the lowest on record {{m24}}.',
        'Britain\'s AI Security Institute: on cyber tasks two open models from Chinese labs, GLM-5.2 and DeepSeek V4-Pro, perform like closed frontier models released 4 to 7 months before them, "a narrower gap than the 6 to 10 months we measured through most of 2025" for leading open models {{c16}}.',
        'Since DeepSeek\'s R1 came out, the lag has narrowed on Artificial Analysis\'s Progress Index. The company recommends that index for comparing models over longer periods {{am37}}; it "scores language models released since 2022 on one scale that stays consistent over time" {{am38}}. '
        'Counted twice for this page, by this page\'s rule, from the scores inside the index\'s own page as saved on Nov 26, 2026, the lag has averaged 4.5 months since R1 and, with Kimi K3.1 Pro, released on Oct 23, is 2.8 today. This page\'s straight-line fits have it narrowing by 1.4 to 2.0 months a year by each of five ways of measuring it, and it narrows by all five whichever month from October 2024 to January 2026 the line starts in {{am39}}. Leaving out any one record model, none of the five turns to widening since R1, and by this page\'s rule it narrows by 0.4 to 2.6 a year. Of the 80 fits from those month starts, four widen without o1-preview (from October to December 2024) and two without Kimi K3.1 Pro (from December 2025 and January 2026), none by more than 0.35 a year {{am41 am39}}. '
        'That result has limits. Without one American model, OpenAI\'s o1-preview, which scored 55 points above the American best before it, the narrowing since R1 by this page\'s rule is 0.4 a year, not 1.8, and the five ways run from level (0.04) to 1.7 a year. In points the gap was about 51 the day before R1 came out, 19 that day and 18 on Nov 26 {{am39}}; on Epoch AI\'s index it was 9.5, 2.5 and 12.2 {{s39}}. '
        'The scores, like Epoch AI\'s, are today\'s estimates of past models, for the models the company tested ("using only evaluations we run ourselves" {{am40}}), and neither the index\'s page nor its method page gives a range of uncertainty. On the same company\'s own leaderboard, as archived, the lag held level from January 2025 to June 2026 {{am22}}; the two records differ, and they are not independent.',
        'Experts surveyed by the Forecasting Research Institute, with the gap on Epoch AI\'s index at 9 points when the survey was published in January 2026, and at 6 when its report was written in February {{am31}}: "The median expert expects this gap to narrow to five points by the end of 2030 and to zero by the end of 2040" {{k46}}.',
        'On the yardsticks this project recounted, none shows a lag of two years. In monthly readings it passed one year from April to June 2024 on Epoch AI\'s index, and on LMArena\'s by one of three ways; by another of those ways it passed a year in July and August 2026, and was 12.2 months on Nov 22 {{s17 s39}}. In a later copy of Artificial Analysis\'s history, with its estimated scores, it was over a year from December 2023 to September 2024, at most 17.6 months {{s17}}. On the Progress Index it was over a year until June 2024 by two of five ways, while one Chinese model, OpenChat 3.5, set China\'s level, and until that September by the other three, while another, Qwen2, did {{am39}}.',
    ],
    con=[
        'By this project\'s two recounts the lag on Epoch AI\'s index has averaged 7.0 months since September 2023, between 1.1 and 14.8, and is 7.1 today {{s39}}, as on the Institute for AI Policy and Strategy\'s tracker {{c03}}; on LMArena\'s leaderboard, ranked by people\'s votes between two models\' answers {{zc03}}, it reached 9.5 months on Nov 22, 2026, its highest with both models rated on the same leaderboard {{s17}}. The lag charts under the map\'s links 2 and 3 show it over time.',
        'No series drawn on this page shows China level for long: on LMArena\'s leaderboard, read monthly since January 2024, only DeepSeek\'s R1 led, for about five weeks in '
        '2025 {{s17}}. Two later copies of Artificial Analysis\'s history, recounted without its estimated scores, put China ahead '
        'for four to five months of 2025; its own pages saved in those months do not {{s17 am22}}, and on its Progress Index China has never drawn level {{am39}}.',
        'These lags compare released models. METR, given four American labs\' internal models, estimated for early 2026, on its own measure of task length, "that the '
        'gap between the internally deployed frontier and the public frontier trend is approximately 66 days", a number it deliberately noised and drew from few models {{i63}}; no like figure was found for '
        'China\'s labs, which the Frontier Clock\'s author thinks "probably don\'t hold models internally for nearly as long" {{c12}}. And in May 2026, on its '
        'own tests, some not public, the American government\'s AI evaluation centre, CAISI, found DeepSeek V4 Pro like an American model '
        'released about 8 months before it, where DeepSeek\'s own figures put it about 2 months behind {{c13}}. Of its own index Epoch AI says there is "some evidence" that open-weight models are tuned to benchmarks more aggressively, "suggesting that the gap between open and proprietary models could be understated" {{am33}}; in January 2026 it noted that "nearly all leading Chinese models are open-weight, while frontier US models remain closed" {{c01}}, though in May 2026 Anthropic\'s paper said that "AI labs in China seem to be moving away from open source" {{e03}}.',
        'The direction of the lag turns on the start, the method and the record. Since DeepSeek\'s R1 came out on Jan 20, 2025, the day of the lowest lag on Epoch AI\'s index by this page\'s rule, two of '
        'four long series have widened, one has held level and one, Artificial Analysis\'s Progress Index, has narrowed (its numbers and limits stand with the evidence that supports the premise). Artificial Analysis makes two of the four. In '
        'this page\'s straight-line fits, the lag on Epoch AI\'s index has grown by 0.4 to 3.1 months a year since '
        'then by each of six ways of measuring it in months. It widens by all six from each month\'s start from December 2024 to May 2025 too, and by five of the six from October and November 2024. By this page\'s own rule a later start shrinks that: the lag grows by 1.9 a year from R1\'s day and by 0.4 from June 2025; from each start from September 2025 to January 2026 it narrows. '
        'From June and July 2025 five of the six have it widening and the sixth level (on this page, within 0.1 months a year of zero), but from each start from August 2025 to January 2026 they disagree: from January 2026 they run from −2.1 to +2.0 a year, and by this page\'s own rule it has narrowed by 1.2 a year {{s39}}. On '
        'LMArena\'s the lag has grown by 4.7 to 7.7 a year since R1 by each of three ways, and by 3.9 to 5.6 in 2026 (4.2 to 5.6 by the second recount); it widens by all three whichever month from October 2024 to January 2026 the line starts in {{s17}}, but without Claude Opus 4.6 it narrows by two of the three from December 2025 and January 2026, and by one from November 2025, by up to 1.2 a year. Leaving out any one model, the lag still widens since R1 on LMArena\'s (by 3.0 to 8.1 a year) and on Epoch AI\'s index, by the five of its six ways that could be refitted (by 0.9 to 3.8; by this page\'s rule by 1.2 to 2.7). On Epoch AI\'s it does so too from February, March and April 2025; from each month\'s start from May 2025 to January 2026, leaving out one model turns at least one of the five {{am41 s17 s39}}.',
        'The series that held level: on Artificial Analysis\'s '
        'own leaderboard, recounted twice for this page inside each usable monthly copy of its page that the Internet Archive saved, '
        'it held level from January 2025 to June 2026: 3.7 months on average, a slope of −0.1 months a year (from −0.4 to '
        '+0.2 leaving out any one copy, and from −1.1 to +0.9 leaving out any one model {{am41}}); fitted from the first copy used, of October 2024, it narrows by 1.0 a year, and it narrows too from November and December 2024 and, on fewer copies, from each month\'s start from March to December 2025 {{am22}}. Three times in this run one model\'s score moved sharply between copies: DeepSeek R1 from 88.8 to 60.2 (February to March 2025), Qwen3 235B 2507 from 63.6 to 57.5 (August to September 2025) and GPT-5 (high) from 68.5 to 44.1 (December 2025 to January 2026) {{am22}}. Each lag is worked out inside one copy\'s own scores, so a change of scale does not enter it, though a change in what is tested can. A new version of that index can move its gaps by itself: in October 2026 the gap to the '
        'best open-weights model went from 3 points to 12 {{c23}}. Nathan Lambert, who writes on open models, wrote that open models\' demise seems greatly '
        'exaggerated, but that the version before flattered them too strongly {{am36}}. For change over longer periods the company itself '
        'recommends another index of its own, the Progress Index, not this one {{am37}}.',
        'Fitted from January 2024, '
        'so taking in the high of June 2024, the lag on Epoch AI\'s index narrows instead, by 0.5 to 2.5 months a year {{s39}}, while the '
        'Institute for AI Policy and Strategy\'s tracker, from straight lines through each country\'s record scores since the same month, '
        'has it widening by 1.2 {{c04}}, and the Institute for Progress, with lines of its own from the same year, finds that "the gap is modestly widening over time" {{c07}}; LMArena\'s lag widens by two of the three ways (by 1.7 and 2.8) and narrows by the third '
        '(by 1.1) {{s17}}. The Progress Index narrows too, by the four ways that reach back that far (by 2.9 to 4.4), and by all five from June 7, 2024 (by 1.1 to 3.4), when OpenChat 3.5 no longer sets China\'s level {{am39}}.',
        'One tracker, the Frontier Clock, finds that, "while noisy, the US-China gap has grown by around 2.4 months per year", with a range from narrowing by 2.0 to widening by 3.3 a year that counts only the uncertainty from the choice of benchmarks, and none that narrows once its most uncertain months are left out; it "looks roughly flat from January 2026 onwards", and it notes that a month behind today is a bigger gap in capability than a month behind a year ago {{c12}}. No Chinese model that Epoch AI\'s index scores has yet matched Anthropic\'s release of June 9, 2026 on the Institute for AI Policy and Strategy\'s statistical test {{i80}} (Alibaba\'s Qwen4-Max, released on Nov 16, had no score there on Nov 26 {{h45}}), though on Epoch AI\'s index the ranges of China\'s best, Moonshot\'s Kimi K3.1 Pro, and of that model overlap {{h44}}, and Kimi K3.1 Pro scores at or above 19 of the 34 American models released after June 9 that the file scores {{am14}}; two outside audits question its scores on single benchmarks {{i49 i50}}.',
    ],
    open=['How many of those months the controls bought is not measured: the models China would have built without them "can\'t be observed directly", writes Erich Grunewald of the Institute for AI Policy and Strategy, who sees "plausible theoretical and empirical reasons to believe" they would be better {{c71}}. Anthropic asserts that without the controls China "would have had all the ingredients to develop AI at par or superior to America\'s" {{zs401}}; no study found ties a past change in the lag to a control, though models project future ones (link 4).'],
)
ARRIVES = dict(
    pid='pb', claim="Transformative AI arrives by about 2028",
    # Nov 30, a reader's finding: the earlier texts give when the systems could first come ("as soon as"), this paper by when they
    # will have come; "dates that have moved" was the page's reading, not the sources'
    firm='as an expectation, of arrival by 2028; in 2025 expected in "the 2026-2027 window" {{e14}}, possibly "as soon as late 2026 or 2027" {{am17}}',
    quote='"In this post, we present two scenarios for what the world might look like in 2028, when we expect transformative AI systems to have arrived." {{e03}}',
    by="Anthropic, May 14, 2026",
    status="A forecast, not yet due",
    note="At Anthropic, by its own model's rating, AI led about a quarter of its AI research work in August 2026, no measured part of it fully autonomously; no disclosed system yet sustains open-ended research over weeks. The earliest dates the company and its chief executive called possible, which fell in 2026, have been reached.",
    own=[
        'The same paper: "we\'re entering a period of great acceleration in AI capabilities"; the "country of geniuses in a data center", "the level of intelligence we associate with transformative AI", "may be close at hand"; "This acceleration makes policy action more urgent" {{e03}}.',
        'Its chief executive defines the system in the essays the paper points to: a model "smarter than a Nobel Prize winner across most relevant fields" that "can be given tasks that take hours, days, or weeks to complete, and then goes off and does those tasks autonomously" {{am15}}. Measured today, part of the second half is here: METR estimates '
        'that the best public models complete, half the time, tasks of "up to 27 hours" of human work on the checkable part of its '
        'newest suite, though on tasks "which require choices in the absence of clear empirical feedback, AI agents appear to have '
        'worse judgment than human experts" {{am20}}. Coding tasks estimated to take people weeks have been done {{am23 am24}}; RAND finds no disclosed system that sustains open-ended research over weeks {{g68}}. The first half, smarter than a '
        'Nobel Prize winner across most fields, has one outside test on this page, in one field, AI: research papers written by two leading models were '
        'graded by the original papers\' authors "as unambiguous rejects" {{g49}}.',
        'What a lead would mean then, in his words of June 2026: a nation with such AI facing one without it, "or even facing one that is behind in AI by 3 years", "could be the equivalent of an army of World War II Marines facing an army of medieval swordsmen" {{am16}}.',
        'Its effect, once it comes, has limits by his account: a country of geniuses would still hit physical and practical limits; "Intelligence may be very powerful, but it isn\'t magic fairy dust". Of the opposite view, that better-than-human intelligence will add very little, he writes: "This seems equally implausible to me" {{am19}}.',
        'The dates given by the company: "as soon as late 2026 or 2027" (to the White House, March 2025) {{am17}}; "the 2026-2027 window" (its head of policy to Congress, September 2025) {{e14}}; arrived by 2028 (this paper, May 2026) {{e03}}. By its chief executive, on his own site: "as early as 2026, though there are also ways it could take much longer" (October 2024) {{am18}}; "most likely to happen in 2026-2027" (January 2025) {{e06}}; in January 2026, citing his essay of 2024, "as little as 1–2 years away, although it could also be considerably further out", and of AI building AI, "may be only 1–2 years away from a point where the current generation of AI autonomously builds the next" {{am15}}; in June 2026, "If these scaling laws continue for only a year or two longer, we are likely to get what I\'ve called Powerful AI", which he also calls "a country of geniuses in a datacenter" {{am21}}; and in September 2026, not a date of arrival but the span over which the measures he urges would widen America\'s lead, "the next 3–5 years — the window when AI becomes geopolitically most important" {{e07}}.',
    ],
    pro=[
        'METR, Nov 20, 2026: on its own task suites, the length of task that AI completes half the time doubles about every 3.6 months; extrapolated naively, it reaches 200 hours, the longest its tasks measure, in July 2027 {{g18}}. "We think that current public evidence is insufficient to rule out drastic AI R&D acceleration in the next couple of years" {{g19}}.',
        'Epoch AI, April 2026: three of four measures of capability show strong evidence that progress has sped up "relative to a global linear trend fit to data from 2023 onward", seemingly with the reasoning models of 2024; "The three metrics where we find acceleration are concentrated in programming and mathematics" {{g64}}.',
        'The Forecasting Research Institute, November 2026: "On a simple extrapolation of current trends, mostly using company-reported metrics, AI could take over most AI R&D tasks by 2027–2028" {{k50}}. Its forecasts of a "fast year" (a rise of 30 points in any twelve months on Epoch AI\'s index; the largest so far is about 23 {{g43 g44}}) by the end of 2027 run from 10% to about 36%, by method and edition, all under even odds; the 36% comes from an ensemble of AI models {{k50}}, and it calls such forecasts "mainly illustrative" {{g77 g46}}.',
        'Daniel Kokotajlo of the AI Futures Project, Nov 10, 2026, moved his median for a superhuman AI researcher from December 2028 to May 2027 {{g67}}.',
    ],
    con=[
        'Anthropic, Nov 9, 2026, of its newest model: "it does not seem close to being able to substitute for our Research Scientists and Research Engineers, especially relatively senior ones" {{g34}}.',
        'METR, in its review of Anthropic of Nov 5, 2026: "we understand that AI is not yet able to make highly significant and fully autonomous contributions to the most important parts of the model training process", though researchers described "signs of life" implying such contributions "could occur soon, although with substantial variation in maturity depending on the area" {{g08}}. Anthropic: "Claude is not operating fully autonomously for any measured subset of AI R&D work", though on the same scale Claude "leads" 26% of that work {{g26}}.',
        'RAND, October 2026: "No single system has closed the loop for an end-to-end automated AI research pipeline, but components of the loop are starting to come into existence"; "no disclosed system sets its own research agenda, sustains open-ended research over weeks, or designs its own successors" {{g68}}. The Forecasting Research Institute, November 2026: progress has not clearly accelerated on public measures, though company evidence indicates it has {{k50}}.',
        'The same METR report of Nov 20 finds on public models "weak to moderate evidence against a general acceleration over all the models we tested" {{g17}}.',
    ],
    open=[
        'Ben Buchanan, who worked on the controls of 2022: with "no possibility of powerful AI systems" he would "still say yes unambiguously" to controlling the chips {{m09}}, though had it been up to him he "would have been more aggressive, faster", because of how much he thought AI would matter {{m10}}.',
        'Saif Khan, who worked on them at the National Security Council and the Commerce Department by the interviewer\'s account: the companies "plausibly could succeed in substantially automating a big portion of their AI research in the next couple of years", but of the argument that "all the key policy decisions have to be made by then" he says "I don\'t know if I fully agree with that": "A lot of the big decisions we\'re going to make will span the next five to ten years" {{vb45}}.',
        'A case for haste that needs neither premise: controls work only while China cannot make or get what is denied, and in 2020, before he entered government, Buchanan wrote that "the window for using such controls against China is likely beginning to close" {{m11}}. It is a case for acting early that also says the controls\' grip is likely to weaken.',
    ],
)
PREMISES = [CLOSE, ARRIVES]

# n, claim, how Anthropic puts it, its words, who and when, today's reading (the verdict's), the reading's second line
LINKS = [
    dict(n=1, claim="AI is speeding up AI research",
         firm='as fact by its chief executive in January and September 2026 and in its filing of November; in this paper as beginning',
         quote='"As frontier models increasingly conduct AI R&D themselves, that loop will tighten further, and frontier models will help build their own successors." {{e01}}',
         by="Anthropic, May 14, 2026",
         status="Likely at one lab; AI's share a guess",
         note="At Anthropic about 1.4 to 1.9 times its earlier rate by METR's fits to Anthropic's own index (one choice of method alone moves the 1.9 between 1.1 and 2.9), and 1.26 to 1.46 on METR's public one, where both ranges include no change. "
              "METR, and Anthropic's newest refits depending on which of its models are counted, favour a lasting change of slope over a one-time jump; "
              "Toby Ord, an Oxford researcher, allowing for a jump, prefers 1.4 times and guesses there is a speed-up, though none also fits the data; one outside study credits faster-growing spending and staff plus a one-time step in how well research works. Across the field the public data do not settle it.",
         own=[
             'Dario Amodei, its chief executive, January 2026: AI "is already substantially accelerating the rate of our progress in building the next generation of AI systems"; "This loop has already started" {{am15}}.',
             'May 14, 2026: "With the supply of compute expanding rapidly, and with AI being used increasingly to augment the training of new AI models, we\'re entering a period of great acceleration in AI capabilities" {{e01}}.',
             'Dario Amodei, September 2026: "since roughly this summer, AI has been advancing drastically faster, driven primarily by AI\'s growing ability to build the next generation of AI" {{e07}}.',
             'Its filing with the securities regulator, Nov 10, 2026: "our use of AI systems has already been accelerating our research and development" {{l32}}. It judged its own threshold met "based on what we expect from future models and our overall rate of progress, rather than on what we have observed from current models" {{l31}}.',
             'Its own fit, Nov 9, 2026: about 1.88 times its earlier rate, with 32 of 100 refits at 2 times or more {{am29}}, "nominally below the 2x threshold set in our RSP" (its Responsible Scaling Policy), an estimate that "varies considerably depending on which benchmarks and model snapshots are included in the fit" {{g33}}. Of 100 refits, a one-time jump fits better than a change of slope in none with all its models, in 16 without an unreleased research model and in 63 without that model and Mythos 5.2 {{g35}}; in its card for an earlier model it fit better in 99 {{l25}}. In the same release it says that "during the model’s training, we took steps to limit advances in the specific research capabilities that could most directly accelerate AI development" {{i71}}.',
         ],
         pro=[
             "METR, an outside evaluator given inside access, judged on Nov 5, 2026 that as of October Anthropic was likely improving its models on well-specified tasks at about twice its rate of March 2024 to October 2025, and would not be surprised by 1.3 or 3 times {{g01}}. It adds: \"New internal models make a permanent slope change look more plausible than a one-time jump at Mythos Preview\" {{am25}}. Its guess, very uncertain by its own account but resting on several lines of evidence: AI caused a majority of the October speed-up, perhaps about 80% {{g05}}.",
             'METR\'s own caveats in the same report: it understands "that AI is not yet able to make highly significant and fully autonomous contributions to the most important parts of the model training process", though researchers described "signs of life" implying such contributions "could occur soon, although with substantial variation in maturity depending on the area" {{g08}}; "Anthropic redacted a majority of the evidence we found most informative for these conclusions" {{g10}}, and dropped a check of its computing midway {{g12}}. One of METR\'s team was in talks with Anthropic about a job when the work began: "They received an offer and declined it" {{g13}}. METR also says that Claude was "deeply involved" in most of the data collection and analysis it received and in most of its own analysis, and that it found no significant sign of systematic bias, even when it checked against interviews {{g13}}.',
             'METR, reviewing Anthropic\'s risk report of August 2026, on Anthropic\'s own threshold of a twofold speed-up: "it is plausible this threshold was crossed by July 15th", though "Most relevant researchers at METR and Anthropic lean toward the threshold not having been crossed on July 15th" {{g63}}.',
             "OpenAI's own measurement: from March to October 2026 its agents' estimated success without human help rose from 23% to 46% on delegated tasks of two to four hours of human work; it cautions that researchers may have changed which tasks they hand over {{g22 g23}}.",
             'At Google, two people describe AI helping to build its models, as trade sites relay them. Sergey Brin, a cofounder, at a roundtable on its newest model in October 2026: "our researchers and the model work hand in hand to make the next version of the model" {{am03}}. Logan Kilpatrick of Google DeepMind, on a podcast in September 2026: "We\'re seeing all these early signs of recursive self-improvement" {{am04}}. The lab\'s own report of October 2026 finds "no significant end-to-end acceleration of AI R&D" {{g30}}, and its three of November carry that forward {{am05 am06 am07}}.',
         ],
         con=[
             'METR\'s own index of public models: "moderate evidence against a general deceleration in model capabilities and weak to moderate evidence against a general acceleration over all the models we tested" {{g17}}.',
             'Google DeepMind\'s own report of October 2026: "no significant end-to-end acceleration of AI R&D" {{g30}}, with "increasing automation across the board, but humans remain substantially involved" {{am02}}. Its three reports of November 2026 carry its determinations on AI research forward from that one, with no new assessment {{am05 am06 am07}}.',
             'Toby Ord, an Oxford researcher, on METR\'s fit: 1.4 times is "a better estimate of the new slope than METR\'s 1.9x estimate", which "assumes zero jump from the new Mythos pre-training run" {{am09}}; no speed-up "still easily fits within the error bars", though "There could be a speedup (I\'d guess there is) but it\'s still hard to tell" {{am08}}.',
             'The economist Alex Imas and co-authors: Anthropic\'s research spending rose sixfold and its technical workforce threefold {{h53}}. Their main fit gets about 1.8 of the 1.9 times METR observed from inputs alone {{am26}}. Fitted only to the six observations before October 2025, "a bit heroic, but still worth considering" by their own account, inputs explain "at best half" {{am27}}. From separate fits of the periods before and after October 2025, they read the change in how well research works as "a one-time step rather than a continuing acceleration" {{tb69}}. They conclude that the speed-up "combines faster input growth with a one-time step in research effectiveness" {{am28}}.',
             'OpenAI\'s post-training and safety researchers said that, to their knowledge, "people came up with all the ideas they named, and models helped implement them" {{g25}}. OpenAI attributes the fast fall in its base model\'s loss "mostly to the outcomes of long term research and compute investments, and only in a smaller part to automation"; METR, which quotes it, reports no consensus on what it means {{g21}}.',
             'Of the outside tests of a self-feeding speed-up, only one has gone off: a tracker\'s alarm on a lab\'s published share of research led by AI, which Anthropic\'s own figures pass, not externally audited {{ta49}}. No "fast year" has come, a rise of 30 points or more on Epoch AI\'s index within twelve months, the Forecasting Research Institute\'s test {{g43}}: the largest so far is about 23 {{g44}}. A study of September 2026 finds that a self-feeding speed-up needs each index point to raise research productivity by at least 15%; its rough estimate is 9%, "suggesting we are not experiencing a self-sustaining acceleration", and the figure has been rising {{g66}}.',
         ],
         open=['METR, Nov 20, 2026: "current public evidence is insufficient to rule out drastic AI R&D acceleration in the next couple of years" {{g19}}.'],
         ),
    dict(n=2, claim="The speed-up needs computing China lacks",
         firm='as fact',
         # Nov 30, a reader's finding: the sentence alone states the dependence on computing, not that China lacks it; the sentence
         # before it in the same passage (l.72) states the lack, so the card quotes both, in the paper's order
         quote='"While PRC labs are innovating, these innovations are so far not sufficient to overcome their compute deficit. Algorithmic improvements are both a function and a multiplier of compute, not a substitute for it" {{h62}}',
         by="Anthropic, May 14, 2026",
         status="Roughly, for the level; not shown for the rate",
         note="Computing goes with the level of the best model. Not shown for the rate of gain.",
         own=[
             'May 14, 2026: "more compute enables labs to run more experiments, which enables labs to discover more algorithmic improvements" {{h62}}; of China\'s labs, "It is compute constraints that limit their ability to keep up" {{e01}}.',
             'Its card for an earlier model, April 2026: "Compute is also a key ingredient, as promising ideas need to be de-risked at scale" {{h25}}.',
         ],
         pro=[
             'A study of 809 models finds that "at the frontier, 80-90% of performance differences are explained by higher training compute"; away from the frontier, "proprietary techniques and shared algorithmic progress substantially reduce the compute required to reach fixed capability thresholds" {{h33}}.',
             'DeepSeek reports that reinforcement learning gave no meaningful gains on its smaller base models and "substantial performance gains" on larger ones {{tb50}}; a set of experiments on pre-training concludes that "an algorithm\'s efficiency gains are tied to compute scale" {{j73}}.',
             "Two leaders of Chinese labs say they lack computing for research: Alibaba's Qwen technical lead, in January 2026, and Z.ai's chief executive, in March 2026 {{b96 ta30}}.",
         ],
         con=[
             'METR, of the speed-up at Anthropic: "We received convincing evidence that the acceleration was not due to an acceleration in the scale of training compute. Further details on this evidence were redacted." {{g06}}',
             "One study, of 36 pre-training innovations used in Llama 3 and DeepSeek-V3, estimates that half could have been developed on as few as eight H100s, and that those using significant resources double their requirements each year {{tb34}}.",
             "Among five American labs, on Epoch AI's estimates, the order of computing roughly matches the order of the best models and does not match who gained fastest over twelve months (this project's arithmetic, recounted twice) {{h01 h02}}.",
             "Moonshot's best model scores level with that of Meta's lab, each inside the other's range {{h44}}; Bloomberg reported, citing people it did not name (as a trade site relays it), that one lease of about 20,000 Nvidia chips is a large part of Moonshot's total computing, which is not known {{h10}}.",
         ],
         open=["Whether research staff, human or AI, can stand in for computing is not known: one estimate from lab data finds staff and computing close substitutes in one form of its model and close complements in the other {{h19}}.",
               'China\'s labs report using AI on their own research too: Zhipu says research agents build its training environments, in a pipeline that "still involves a considerable amount of human intervention" {{g59}}. On an independent test of research tasks the best American agent scores 0.446 and the best Chinese 0.368 {{i41}}: a difference in degree.'],
         ),
    dict(n=3, claim="The gains leak too slowly to close the gap",
         # Nov 30, two readers' finding: the sentence states the link's converse (with access, China closes the gap), so the line
         # says so; the quotation stays the owner's choice
         firm='by its converse, in its scenario where access to American AI continues',
         # the paper's own statement of the link, from its second scenario: continued access lets China's labs close the gap (Nov 29,
         # owner's choice; the earlier card sentences, "To date, by allowing export control evasions ..." and "If policymakers ... act
         # to close these two channels ...", were not the link's own words)
         quote='"Continued access to US frontier AI for AI R&D has also enabled AI labs in China to close the gap and approach parity with their US counterparts." {{j75}}',
         by="Anthropic, May 14, 2026",
         status="Some routes narrowing, by two labs' own figures",
         note="The gains leaked at scale, by the accusers' accounts; ways round the new defences are reported, and how much the leak "
              "gave overall has been estimated, not measured.",
         own=[
             'May 14, 2026: "Labs in China have remained close by exploiting loopholes in US export control policies, and by carrying out large-scale distillation attacks that harvest the innovations of US models in order to mimic their capabilities." {{zs401}}',
             'The same paper: "if the US and its allies act now to address both issues, it may be possible to lock in a 12-24 month lead in frontier capabilities" {{j75}}.',
         ],
         pro=[
             'Anthropic, October 2026: on its own platform the reasoning that copiers extract has been "10 to 100 times lower" since a new filter, though it does not yet know how long the gain will last {{i31}}. In November it reported that real attackers\' success fell on two of its models {{ub40}}.',
             "OpenAI: in its own red-team test, attacks recovering hidden reasoning succeeded 54.0% of the time against GPT-6 Astra with its original safeguards and 0.2% against GPT-6.2 Astra with updated ones {{i34}}.",
             "Reuters, citing one person it did not name: the next model of Z.ai (Zhipu) has been held up partly by safeguards against copying {{a19}}. A Zhipu executive called that day's reports false, a Chinese technology site reported {{pa02}}.",
             "No Chinese model that Epoch AI's index scores has yet matched Anthropic's frontier release of June 9, 2026, Fable 5, on one tracker's test, the Institute for AI Policy and Strategy's {{i80}}; Alibaba's Qwen4-Max, released on Nov 16, had no score there on Nov 26 {{h45}}. On Epoch AI's index itself, in its file, China's best, Moonshot's Kimi K3.1 Pro, scores 161.2 (158.95 to 163.74) and Fable 5 164.2 (161.8 to 166.9): the ranges overlap {{h44}}; Kimi scores at or above 19 of the 34 American models released after June 9 that the file scores {{am14}}. Two outside audits question Kimi\'s scores on single benchmarks: on a coding benchmark, in 23.3% of its attempts, it stated \"instructions\" that \"are not contained in the prompt or tool outputs\" and that the hidden tests check {{i50}}; on another coding benchmark, its \"scores drop sharply\" when the tasks are modified, by 15.8 percentage points {{i49}}.",
         ],
         con=[
             'Anthropic counts over 16 million exchanges through about 24,000 false accounts by three Chinese labs (reported in February 2026), and over 151 million attributed to Alibaba from May to July 2026 {{i16 i17}}. A joint advisory of three American security agencies, Sept 8, 2026, calls such campaigns "the core" of those companies\' development strategy, "not merely a supplement" {{s06}}. China\'s commerce ministry called the American allegation of "industrial-scale" copying by Chinese companies "groundless and legally unsound" {{i25}}, and Moonshot denied that its Kimi K3 was a copy, as Sina reported {{i26}}.',
             'In Anthropic\'s own experiment a model trained on summaries of the reasoning still reached 71.8% on a coding test, against 80.4% on the full reasoning {{i32}}. Its own automated attacker, adapting when blocked, still drew out substantial reasoning in 56 of 79 sessions, against 79 before its upgrades {{zb202}}.',
             "Some such defences can be broken by further training of the copying model, one study finds {{i35}}. Reuters reported, citing one person it did not name, that Moonshot turned to Google's and Meta's models as copying Anthropic's and OpenAI's grew harder {{am10}}, and Zhipu, by Anthropic's account, turned to an older Claude and another lab's model {{i33}}.",
             'On simpler cyber tasks Chinese models matched the level of Anthropic\'s Mythos four months after its release with restricted access, while the harder tasks "remain the domain of frontier models for now", the European Central Bank wrote {{i84}}.',
             "The controls of January 2025 on model weights, unenforced since May 2025, were revoked on Nov 19, 2026, in favour of licence requirements by destination and use {{i95 i96 i97}}.",
         ],
         open=["How much the copying gave China's labs overall has not been measured and, one research centre says, cannot be measured directly with what outsiders hold {{i28}}.",
               'Estimates of what ending the copying would do run from one to two months more lead over China\'s open models, by Nathan Lambert, who writes on open models {{ua03}}, to six and a half: the Institute for Progress\'s estimate that copying takes back half of a 13-month lead, which rests on a senior Anthropic executive\'s estimate and a check the institute says "should not be taken as a robust validation" {{i29 ua16}}.'],
         ),
    dict(n=4, claim="A lead of months then becomes lasting",
         firm='as fact in 2026; its chief executive in 2025 as "at least the possibility" {{e06}}',
         quote='"compute advantage compounds into algorithmic advantage, and from there into a durable lead in AI itself" {{e01}}',
         by="Anthropic, May 14, 2026",
         status="Only if 1 to 3 hold strongly",
         note="The hawks' own model, the Institute for Progress's, gives months, at equal efficiency.",
         own=[
             'Dario Amodei, January 2025: "It\'s unclear whether the unipolar world will last, but there\'s at least the possibility that, because AI systems can eventually help make even smarter AI systems, a temporary lead could be parlayed into a durable advantage" {{e06}}.',
             'Its own good case for 2028 is a lead of 12 to 24 months {{j75}}: the step changes of that year\'s American models would not reach China "until 2029 or 2030" {{e03}}. Its other case, with copying and access abroad going on, has China\'s models "only a few months behind US models" {{e03}}.',
             'Dario Amodei, September 2026, of the measures he urges, among them chip controls, a crackdown on copying and security for model weights: "If we execute these measures well, I believe they would slow China\'s progress enough to widen America\'s lead significantly over the next 3–5 years" {{e07}}.',
         ],
         pro=[
             "RAND's simulations, which model national income: leads either fade or compound {{j22}}. Of the runs that reach a hundredfold gap in income, 96% involve AI improving AI {{j25}}. These are shares of the author's chosen settings, not odds.",
             "RAND adds that acting while the gap is small is worth most to the follower {{j26}}: where AI improving AI is present and the leader's income has passed five times the follower's, even strong denial avoids a hundredfold gap in only 12% of runs; without AI improving AI, denial of medium strength applied at that point avoids one in more than half {{k40}}.",
             'The Institute for Progress, which argues for the controls: "These gains will compound, and even a few months of added lead could be highly meaningful by the end of 2027" {{am11}}.',
         ],
         con=[
             'The hawks\' own model, the Institute for Progress\'s: the policies it proposes "would gain 6.6 months" of extra lead by the end of 2027 {{k17}}. It assumes the same computing buys the same capability in both countries, and calls a lasting efficiency advantage on one side, "which might be likely given US AI companies are increasingly using their compute advantage to automate AI R&D", a key limitation {{e58}}: shown whole, the limitation may run in the hawks\' favour.',
             'A congressional commission, November 2026: the controls\' "value is primarily in buying time rather than permanently preventing Chinese technological progress" {{j29}}. It says they have "kept Chinese AI labs such as DeepSeek behind U.S. frontier labs", while China\'s frontier capabilities have "largely kept pace with advances in the United States" {{c55 ua30}}.',
         ],
         open=[],
         ),
]
EXITS = [
    ("Not the only route argued",
     "RAND's simulations have other routes: 4% of the runs that reach a hundredfold gap in income get there without AI improving AI {{j25}}. Two hawks name others: a need for computing that grows with each generation of models, and first-mover advantages from several feedback loops, AI improving AI among them {{e19 h56}}."),
    ("The weaker claim needs no chain",
     'That months bought are worth having in themselves rests on the uses the controls guard against, military and intelligence {{e11}}, '
     'and on defence: Mozilla fixed 271 flaws in Firefox that an early Anthropic model found {{j79}}, and the Institute for Progress writes that '
     'an extra lead "could create a crucial defensive advantage in capabilities such as cybersecurity" {{am11}}. One author of the controls adds '
     'time to regulate American labs for safety {{zc34}}. A Georgetown analyst expects AI to give "some decisive advantages", their number '
     '"limited by non-AI limitations, bottlenecks, and adversary countermeasures" {{j80}}; a research centre that favours the controls says they '
     '"can slow but not stop China\'s AI progress" {{e59}}. How many months the controls bought is not measured.'),
]
LEAVES_OUT = ("Whether months of lead are worth what they cost both countries is a judgment this map does not make. No source found here dates "
              "either of two clocks: when the lead might begin to compound, and when China's own chips can train the largest models in "
              "the numbers needed, without parts others can cut off {{k65 b35}}. Either could come for reasons unrelated to the controls. Beijing's side of the dispute and the "
              "cost of the controls are in the full verdict, not yet published.")
WHO_WROTE = ("This page, like the full verdict, was written by an Anthropic model. Anthropic argues for the controls and competes "
             "with China's labs, and its own figures carry much of links 1 and 3; Nvidia, whose chips the controls keep from China, "
             "and Microsoft committed in November 2025 to invest up to $10 billion and up to $5 billion in it {{e77}}. Epoch AI, the "
             "Institute for AI Policy and Strategy, the Institute for Progress, the Forecasting Research Institute, RAND and ChinaTalk, whose "
             "figures appear here, and CRUX, whose test of AI-written papers does, have all been awarded money by one foundation, Coefficient Giving, formerly Open Philanthropy "
             "{{s24 s25 s26 s27 s28 s29 am30 am35}}: where they agree, that is weaker support than their number suggests. The funder's index shows awards, not influence; no record was found of it shaping a method or a result. Its own "
             "published aim leans to the hawks': \"very important for democracies to maintain their competitive advantage in AI over "
             "authoritarian countries\" {{s34}}; it has also funded a critic of the earlier controls and the Center for Security and Emerging Technology, where multiple researchers supported them {{s35 s36}}, and its managing director "
             "of public policy sits on the Institute for Progress's board {{s37}}. METR \"has not accepted funding from AI companies, "
             "though we make use of significant free tokens\", it says {{s30}}. "
             "Three of the four yardsticks' publishers have ties to AI companies (SuperCLUE's were not examined): OpenAI commissioned a benchmark from Epoch AI {{s33}}, and Google DeepMind funded the paper "
             "behind Epoch AI's index, which Epoch AI calls its own independent product {{am32}}; LMArena, a company that raised "
             "$200 million from investors in October 2026 {{s31}}, sells evaluations to model labs {{s32}}; and Artificial Analysis sells "
             "private benchmarking to companies that build AI, while it says \"no one pays to be on the website\" {{am34}}.")
WATCH = [
    ('A fast year on Epoch AI\'s index', 'A rise of 30 points or more within twelve months, the Forecasting Research Institute\'s test {{g43}}; '
     'its forecasts of one by the end of 2027 run from 10% to about 36%, by method and edition {{g77 g46}}. Outside measurements of a speed-up '
     'like Anthropic\'s at other labs would bear on link 1 too.'),
    ('Jan 9, 2027', 'Whether any Chinese model has matched Anthropic\'s model of June 9, 2026, on one tracker\'s test {{i80}}: a measure of one '
     'release, not of the lag behind the frontier. The date is this project\'s choice of when to look {{s44}}.'),
    ('Mid 2027', 'The lag read again {{s44}}. By itself it cannot show why it moved.'),
]
# THE FIGURE OF LINK 1: every estimate found of the change in the rate of progress, by lab and by who measured.
# group, row label, value, low, high, the value as printed, fact, words that must stand on the fact's saved page
SPEED_TITLE = "Every central estimate for Anthropic is above 1, though two of their ranges reach below it. For other labs and the field they scatter around 1"
SPEED_SUB = ("The rate of progress after a break date, divided by the rate before it; 1 means no change. "
             "Each row is one estimate, and a line is the range its author gives.")
SPEED = [
    ("Anthropic", "METR's judgment, with inside access", 2.0, 1.3, 3.0, 'about 2', 'g01', ['around twice the rate', '1.3x or 3x']),
    ("Anthropic", "METR's fit to Anthropic's internal scores", 1.9, 1.5, 2.8, '1.9', 'g02', ['estimated 1.9x', '1.5-2.8x']),
    ("Anthropic", "Anthropic's own fit, with its newest model", 1.88, 1.62, 2.28, '1.88', 'g33', ['about 1.88x', '1.62x-2.28x']),
    ("Anthropic", "Outside reanalysis of published scores", 1.45, 1.27, 1.69, '1.45', 'g39', ['about 1.45x faster', '1.27x to 1.69x']),
    ("Anthropic", "METR's fit, counting other labs' models", 1.4, None, None, '1.4', 'g04', ['1.4x is more accurate']),
    ("Anthropic", "METR's index, calibrated to Anthropic's models", 1.46, 0.59, 3.19, '1.46', 'g16', ['slope change of 1.46x (95% CI 0.59 - 3.19)']),
    ("Anthropic", "METR's index of public models", 1.26, 0.66, 2.16, '1.26', 'g15', ['slope change of 1.26x (95% CI 0.66 - 2.16)']),
    ("All developers", "METR's index of public models", 1.10, 0.59, 1.91, '1.10', 'g15', ['slope change of 1.10x (95% CI 0.59 - 1.91)']),
    ("All developers", "Outside reanalysis of published scores", 0.93, None, None, '0.93', 'g40', ['Pooling all developers gives 0.93x']),
    ("OpenAI", "METR's index of public models", 0.94, 0.53, 1.90, '0.94', 'g15', ['slope change of 0.94x (95% CI 0.53 - 1.90)']),
    ("OpenAI", "Outside reanalysis of published scores", 0.89, None, None, '0.89', 'g40', ['0.89x for OpenAI']),
    ("Google DeepMind", "Its own index, released models", 0.118 / 0.091, None, None, '1.30', 'g28',
     ['is 0.091 GCI points per month', 'is 0.118 [0.053, 0.171] GCI points per month']),
    ("Google DeepMind", "Its own index, with internal models", 0.107 / 0.097, None, None, '1.10', 'g28',
     ['0.097 [0.079, 0.116] before', '0.107 [0.037, 0.163] after']),
    ("Google DeepMind", "Outside reanalysis of published scores", 0.57, None, None, '0.57', 'g40', ['0.57x for Google DeepMind']),
    ("China's labs", "DeepSeek, outside reanalysis", 0.84, None, None, '0.84', 'g40', ['0.84x for DeepSeek']),
    ("China's labs", "Alibaba, outside reanalysis", 0.78, None, None, '0.78', 'g40', ['0.78x for Alibaba']),
]
SPEED_NOTE = ('Break dates differ: October 2025 for METR\'s fits and the outside reanalysis {{g02 g15 g39}}, Apr 1, 2026 for Google '
              'DeepMind\'s own index. Its two figures are this page\'s division of the slopes it reports, a rise it calls "not a '
              'substantial or statistically significant increase" {{g28}}. Ranges are 95% intervals, the outside reanalysis\'s 90%; '
              'a row without a line has no range given for that ratio. METR\'s judgment has none: 1.3 and 3 are what would not '
              'surprise it {{g01}}. The range of METR\'s 1.9 "only accounts for uncertainty in the AECI scores for each model, and does not include sampling '
              'uncertainty over which models are included in the fit" {{g02}}; one choice of method alone moves it between 1.1 and 2.9 {{g03}}, and METR calls 1.4 "more accurate" on one of its two readings {{g04}}. Its index of public '
              'models gives 1.26 for Anthropic calibrated to all its models and 1.46 calibrated to Anthropic\'s alone {{g15 g16}}. '
              'Of METR\'s fit, Toby Ord, an Oxford researcher, writes that no speed-up "still easily fits within the error bars" {{am08}}. '
              'Not drawn: OpenAI\'s own index, up 16.4 points a year since August 2025 against a trend of 14 that Epoch observed on a '
              'different mix of tests {{g24}}.')
ONE_SOURCE = {'s05': 's04'}      # two facts from one computation share one line in the sources
NAME_TEXT = {   # a saved page several facts cite, named for the whole of it
    'adj-convert-70': "RAND, 'Decisive Economic Advantage: Modeling the Transition from Temporary First-Mover Leads to Economic "
                      "Dominance in Artificial General Intelligence' (RR-A4444-1, full report)",
    'g3-cg-y2026': "Coefficient Giving's grants index (the funder's own search index of its awards), awards of 2026, saved Nov 25, 2026",
    'g3-cg-y2025': "Coefficient Giving's grants index (the funder's own search index of its awards), awards of 2025, saved Nov 25, 2026",
    'g3-cg-y2023': "Coefficient Giving's grants index (the funder's own search index of its awards), awards of 2023, saved Nov 25, 2026"}
NAME_TEXT['adj-argmap-13'] = "Epoch AI, GPU clusters, the public data file (gpu_clusters.csv), saved Nov 29, 2026; computed on this page"
NAME_TEXT['adj-wb-aa-models-20260614181321'] = ("Artificial Analysis, its models page as the Internet Archive saved it (20 copies, October 2024 to June 2026), "
                                                 "here the last copy used, Jun 14, 2026; the lag recounted twice on this page")
NAME_TEXT['adj-gapdatac-197'] = ("Artificial Analysis, Artificial Analysis Progress Index v1, its page as saved Nov 26, 2026; the lag counted twice "
                                 "on this page from the scores in it")
URL_FOR = {'adj-argmapxo-p01': 'https://x.com/i/status/2118675575133159681'}   # a page saved through X's API links to the post
URL_FOR['adj-wb-aa-models-20260614181321'] = 'https://web.archive.org/web/20260614181321/https://artificialanalysis.ai/models'
# The funder's grants index was saved from the search service behind its grants page; that address carries the site's own search
# key (served to every visitor), and a published page carries no API key, so the page and the pointer table link the grants page.
URL_FOR.update({sid: 'https://coefficientgiving.org/grants/' for sid in ('g3-cg-y2023', 'g3-cg-y2025', 'g3-cg-y2026', 'ea-ag-funders-3')})
OWN = {'s17': "This project's two recounts, by one rule, of four evaluators' published files",
       's04': "This project's tally of Epoch AI's estimates of AI chips by country, recounted twice",
       's05': "This project's tally of Epoch AI's estimates of AI chips by country, recounted twice"}
SHARE_FIG = ("The work AI does inside the labs is growing, by their own measures",
             "Three labs' own measures of different things, each before (open) and after (filled).",
             'Anthropic\'s index is rated by its own model, which may make the same errors as the model it checks {{g27}}, and no measured '
             'part of its research runs fully autonomously {{g26}}. OpenAI cautions that researchers may have changed which tasks they '
             'hand over {{g23}}. In an outside test of October 2026, the papers two leading models wrote on research questions were '
             'graded by the original papers\' authors "as unambiguous rejects" {{g49}}. Google DeepMind reports that most of its '
             'production code is "now >75% AI-written", while "about 88% of pull requests still require iterative multi-turn human '
             'steering or human code authorship" {{am01}}.')
LABS_FIG = ("Among five American labs, computing roughly orders the best models. It does not order who gained fastest",
            "Five American labs ranked three ways: by Epoch AI's median estimate of their computing for all uses, in million "
            "H100-equivalents (the computing of one of Nvidia's H100 chips), by their best model on Epoch AI's index, and by that "
            "score's gain from Nov 26, 2025 to Nov 26, 2026.",
            "Five labs with overlapping ranges can show such an order, not its cause {{h01}}. Anthropic's and OpenAI's best models are "
            "level, each inside the other's interval: a point or two on the index lies within its own ranges {{h43}}. Meta's gain starts "
            "from a model of April 2025. The scores and gains are this page's arithmetic on Epoch AI's file, checked against two earlier "
            "recounts {{h44}}.")
LAG_FIG = ("The chip gap grew from about four to seven times in eighteen months. By this page's rule, the model lag on Epoch AI's index fell from about fifteen months in June 2024 to one in January 2025, and is seven now",
           "Top: the daily lag of China's best model on Epoch AI's index, by one rule: on a day, the months since the earliest American "
           "model that had scored at or above the best Chinese model's score. Bottom: America's AI computing as a multiple of China's, "
           "by this project's tally of Epoch AI's estimates; computing rented abroad is left out.",
           "On Epoch AI's file from Sept 6, 2023, by that rule, the lag averaged 7.0 months, at its lowest 1.1 (Jan 20, 2025) and at its "
           "highest 14.8 (June 6, 2024) {{s39}}. Since Jan 20, 2025, its lowest day, it has grown by 0.4 to 3.1 "
           "months a year by each of six ways of measuring it in months, in this page's straight-line fits, and all six widen too from each month's start from December 2024 to May 2025; from each month's start "
           "from August 2025 to January 2026, the six disagree on the direction; fitted from January 2024, "
           "it narrows by 0.5 to 2.5 a year {{s39}}, though two outside straight-line fits have it widening, one of them by 1.2 {{c04 c07}}. Epoch's own count, by its own rule, had it never under four months and at most 14, to January 2026 "
           "{{c01}}: Epoch counts from the last time the leading American model was the same as or worse than the Chinese best, treating "
           "scores within one point as the same {{c02}}. The chip tally counts arrivals since January 2022, not earlier stock, and "
           "allocates rather than counts {{s04 s05}}; one analyst puts computing rented abroad at a third of what China's companies can "
           "use to train the most advanced models {{a11}}. A lag that has grown since January 2025 on this index by all six ways, beside a widening chip gap, is "
           "consistent with the chain (though from each month's start from August 2025 to January 2026 the six ways disagree, while the chip gap went on widening to June 2026; "
           "and on Artificial Analysis's own leaderboard, as archived, the lag held level from January 2025 to June 2026 {{am22}}, and on its Progress Index it has narrowed since R1 "
           "{{am39}}), but does not show that one drove the other or test whether a later speed-up would compound, and what China's models "
           "would be without the controls \"can't be observed directly\", though the analyst who says so argues they would be better {{c71}}.")
HIST_FIG = ("In known AI clusters America and China ran close from late 2019 to early 2022. By the end of 2024 America had about four to "
            "five times China's computing",
            "America's AI computing as a multiple of China's (1 is even), by two measures. Black: the GPU clusters Epoch AI found in "
            "public reports, by their 16-bit computing, from 2019 to mid 2025. Blue: this project's tally of Epoch AI's estimates of AI "
            "chips by country, from 2022.",
            "Epoch AI says its clusters cover \"an estimated 10–20% of existing global aggregate GPU cluster performance as of March "
            "2025\", that its Chinese entries carry values \"rounded to one significant figure\", and \"This dataset is deprecated\" "
            "{{am12}}. Counting only the clusters it marks as confirmed gives 0.75 to 1.04 at the ends of 2019 to 2021, 4.5 at the end "
            "of 2023 and 2.9 in mid 2025. Epoch found 114 Chinese clusters that came online from 2018 to 2020 and 20 in 2021 and 2022, "
            "against 23 and 31 American ones, so how much of the rise lies in what was reported, not in what was built, is not known "
            "{{am13}}. The tally counts chips arriving from January 2022, not earlier stock, and Epoch's record holds no Chinese-made "
            "chips for China before 2024, so its points before the end of 2024 are not like for like {{s04 s05}}.")
GAP_FIG = ("China's best model has trailed by months on every general yardstick recounted; it led on one of them for five weeks in 2025",
           "The rule of the lag chart above, on four evaluators' own data, over different periods: 6.9 months on average on Epoch AI's "
           "index, monthly since October 2023; 4.4 on LMArena's since January 2024, with both models rated on one leaderboard, and a high by that measure of 9.5 on Nov 22, "
           "2026; 3.0 to 8.6 on SuperCLUE's tables of 2023; on Artificial Analysis's Intelligence Index, 2.1 to 4.5 on six days of 2026 and 2.2 to "
           "7.1 on its own pages as the Internet Archive saved them, in 20 copies from October 2024 to June 2026; and on its Progress "
           "Index, 4.6 on average since July 2024, on the dates of Epoch AI's line (which averages 5.8 on the same dates).",
           "This project's two recounts {{s17}}. The rule compares released models; METR, on its own measure of task length, estimated for early 2026 that the internally "
           "deployed frontier runs about 66 days ahead of the public trend, a number it deliberately noised and drew from few models {{i63}}. In score, on scales that cannot be set against each other, two other measures put the American lead "
           "at about 3%, one as of March 2026 {{c17 m24}}; Epoch AI's index puts it at 12 of 173 points {{c03}} and Artificial Analysis's "
           "newest at 18 of 65, with a lag of 2.8 months, on Nov 26 {{c24 s17}}; a new version of that index in October had taken its gap to the best open-weights model from 3 points to 12 {{c23}}. The Frontier Clock, a tracker, notes that a month behind today is a bigger gap in capability than a month behind a "
           "year ago {{c12}}. The dotted line of small filled squares: Artificial Analysis's own page as the Internet Archive saved it "
           "(20 copies, none used from March 2026), recounted twice "
           "for this page, gives 2.2 to 7.1 months from October 2024 to June 2026, level since January 2025 {{am22}}. Two later copies of its history, recounted without its estimated scores, put China ahead for four to five months of 2025; its own pages saved in those months do not {{s17 am22}}. The wide grey line, "
           "a line and not a range: Artificial Analysis's Progress Index, counted twice for this page from its page as saved on Nov 26, "
           "2026, so its past values, like those of Epoch AI's line, are today's estimates; it is drawn on the dates of Epoch AI's line. It is thin to July 1, 2024, "
           "because until June 7, 2024 one Chinese model, OpenChat 3.5, sets China's level. Since R1 (January 2025) the daily lag has narrowed by 1.4 to 2.0 "
           "months a year by five ways of measuring it, though by this page's rule most of that rests on one American model, "
           "OpenAI's o1-preview {{am39}}.")
MONTHS_FIG = ("The hawks' own model gives the policies it proposes about 6.6 extra months of lead over its own baseline for the end of 2027",
              "Months on one scale: what is measured today (7.1), what the Institute for Progress's policy model projects for the "
              "policies it proposes, together (6.6 more than its baseline of about 7.4 months at the end of 2027), and what "
              "officials and labs have said.",
              "The model assumes equal efficiency on both sides {{k17 e58}}. Its own present lead, 6.5 months, lies close to today's "
              "7.1 on the Institute for AI Policy and Strategy's daily tracker of Epoch AI's index {{c03 zc06}}; that is no proof of the model: it was fitted to the 6.5 {{k16}}. Said: the Treasury Secretary in April 2026, "
              "in Bloomberg's paraphrase, that American AI \"stood just three to six months ahead\" {{va01}}; the President, in an interview "
              "CBS published on Nov 8, 2026, \"China is now one year behind us\" {{e34}}; a senior White House official not named, in "
              "January 2025, estimates of \"six to 18 months ahead\" {{m07}}; Anthropic, in May 2026, a present lead of \"at least several months\" {{zs401}}, and one of 12 to 24 months that \"it may be possible to lock in\" if America and its allies act {{j75}}.")
RAND_FIG = ("In RAND's simulations the head start mainly changes how far a lead grows. About a fifth of runs converge whatever its length",
            "Shares of simulated runs by year 20, by the leader's head start. Open: the two economies converge. Filled: the leader's "
            "income reaches a hundred times the follower's.",
            'RAND sums the head start up as mainly affecting "severity, not regime incidence" {{j24}}: in its model whether a lead '
            'lasts turns more on feedback than on months. These are shares of the author\'s chosen settings, here with fast-adjusting '
            'capital, not odds {{j23}}. Of the runs that reach a hundredfold gap, 96% involve AI improving AI {{j25}}.')
GLOSS = {1: "Mythos: a line of Anthropic's models, from Claude Mythos Preview (its card of April 2026) to Claude Mythos 5.2 "
            "(November 2026) {{h25 g35}}.",
         3: "Distillation, the copying at issue: training one model on another model's answers, which three American security "
            "agencies call \"a legitimate and useful technique in AI research\" in itself {{s06}}. The paper's charge is of "
            "\"distillation attacks\", in which labs \"create thousands of fraudulent accounts to circumvent access controls on US AI "
            "models and systematically harvest their outputs\" {{zs401}}. Labs now hide or summarise their models' step-by-step "
            "reasoning, the part most useful to a copier, and attacks try to draw it out {{i32 i34}}."}
WHO_TITLE = "The chain is not Anthropic's alone"
WHO_LEDE = "Who else states a link, asks whether it holds, or says the opposite. Chosen from the sources behind the full verdict; not a census."
PLANT = ('"compute advantage has no bearing on algorithmic advantage" {{e01}}', False)   # the control: must NOT be found


class Refs:
    def __init__(self, rows): self.rows, self.order, self.cited, self.quotes = rows, [], [], 0
    def number(self, fid):
        assert fid in self.rows, f'no such fact: {fid}'
        sid = self.rows[fid]['sid'] or 'fact:' + ONE_SOURCE.get(fid, fid)   # a fact this project computed has no saved page
        if sid not in self.order: self.order.append(sid)
        n = self.order.index(sid) + 1
        if (n, fid) not in self.cited: self.cited.append((n, fid))
        return n


def sq(s): return L.squash(s).replace('-', '')


WORDS_ONLY = []      # quotations found in a fact's saved words but not on its saved page (printed by the build)


def found(q, ids, rows):
    """A quotation stands when the saved page of a cited fact holds it, or that fact's saved words do (PDF line-end hyphens)."""
    if any(rows[i]['sid'] and L.has(q, rows[i]['sid']) for i in ids): return True
    if any(rows[i]['sid'] and sq(q) in L.page(rows[i]['sid']).replace('-', '') for i in ids): return True   # a word split at a line end
    if any(sq(q) in sq(rows[i]['exact_words']) for i in ids):
        WORDS_ONLY.append((ids, q)); return True
    return False


# A quotation that stops where its saved page goes straight on with "but", "or", "although" ... has dropped the other half of its
# sentence (Nov 29, 2026: RAND's "No single system has closed the loop ..." without ", but components of the loop are starting to
# come into existence"; Sullivan and Feldman's third question without ", or is it putting its resources elsewhere ..."; METR's
# "could occur soon" without ", although with substantial variation in maturity depending on the area"). The quotation check finds
# words, not cuts, so this one stops the build unless the page prints that other half beside the quotation (TURN_OK, each read).
TURN = re.compile(r'^["\'’”)\]]*\s*(?:[,;:\-]\s*)?(but|or|though|although|yet|unless|except|whereas|however|while|albeit)\b')
TURN_OK = {
    'If these scaling laws continue for only a year or two longer':
        'the "or" that follows gives another name for the same thing, "a country of geniuses in a datacenter", which the page prints next (am21)',
    'nominally below the 2x threshold set in our RSP':
        'the page prints beside it that the estimate "varies considerably depending on which benchmarks and model snapshots are included in the fit" (g33)',
    'Most relevant researchers at METR and Anthropic lean toward':
        'the page prints METR\'s "it is plausible this threshold was crossed by July 15th" just before it',
    'some decisive advantages':
        'the page prints the limit beside it: their number "limited by non-AI limitations, bottlenecks, and adversary countermeasures"',
}
CUT = []
TURN_PLANT = ('"No single system has closed the loop for an end-to-end automated AI research pipeline" {{g68}}')   # the control: must be caught
_spaced = {}


def spaced(sid):
    """The saved page as L.page reads it, with its spaces kept (L.page squashes them, so ', or' and ', original' look alike)."""
    if sid in _spaced: return _spaced[sid]
    d = L.P / sid; t = ''
    if d.is_dir():
        for n in ('text.txt', 'text.article.txt', 'transcription.txt'):
            if (d / n).exists(): t += ' ' + (d / n).read_text(encoding='utf-8', errors='replace')
        for b in d.glob('body*'):
            ext = b.suffix.lower(); web = ext in ('.html', '.htm', '.json', '.txt')
            if ext in ('.pdf', '.bin') and b.stat().st_size < 12_000_000:
                with b.open('rb') as f: head = f.read(4096)
                web = not head.startswith(b'%PDF') and bool(re.search(rb'(?i)<(!doctype|html|head|body)\b', head))
            if web and b.stat().st_size < 12_000_000:
                raw = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', L._read(b))
                t += ' ' + html.unescape(re.sub(r'(?s)<[^>]+>', ' ', raw))
    _spaced[sid] = L.norm(t)
    return _spaced[sid]


if PUBLIC: spaced = L.spaced          # the recorded passages of the saved pages, spaces kept


def turn_after(q, ids, rows):
    """What follows the quotation on its cited pages, when EVERY place it stands there goes straight on with a turn; else None."""
    nq = L.norm(q).strip().rstrip('.,;:')
    seen, turns = 0, []
    for i in ids:
        if not rows[i]['sid']: continue
        t = spaced(rows[i]['sid'])
        for m in re.finditer(re.escape(nq), t):
            seen += 1; nxt = t[m.end():m.end() + 80]
            if not TURN.match(nxt): return None
            turns.append(nxt)
    return turns[0] if seen else None


def typo(s):
    out, opening = [], True
    for ch in s:
        if ch == '"': out.append('“' if opening else '”'); opening = not opening
        elif ch == "'": out.append('’')
        else: out.append(ch)
    assert opening, f'an unclosed quotation mark in: {s[:80]}'
    return ''.join(out)


def render(text, refs, problems, sup=True):
    """Text with {{id}} tokens -> HTML; every quotation of 12 characters or more must stand in a fact its token cites."""
    out, pos = [], 0
    for m in TOK.finditer(text):
        seg, ids = text[pos:m.start()], m.group(1).split()
        for q in QUO.findall(seg):
            if len(q) >= 12:
                refs.quotes += 1
                if not found(q, ids, refs.rows): problems.append((ids, q))
                elif not any(q.startswith(k) for k in TURN_OK):
                    nxt = turn_after(q, ids, refs.rows)
                    if nxt: CUT.append((ids, q, nxt))
        nums = []
        for i in ids:
            n = refs.number(i)
            if n not in nums: nums.append(n)
        out.append(typo(html.escape(seg.rstrip(), quote=False)))
        if sup: out.append('<sup>' + ' '.join(f'<a href="#r{n}">{n}</a>' for n in nums) + '</sup>')
        pos = m.end()
    tail = text[pos:]
    assert not [q for q in QUO.findall(tail) if len(q) >= 12], f'a quotation with no reference after it: {tail[:90]}'
    out.append(typo(html.escape(tail, quote=False)))
    return ''.join(out)


def name_typo(s):
    """Quotation marks in a source's name: pairs of double and of single marks; an apostrophe inside a word stays one."""
    s = re.sub(r'"([^"]*)"', r'“\1”', s)
    s = re.sub(r"(?<![A-Za-z0-9])'([^']*)'(?![A-Za-z0-9])", r'‘\1’', s)
    return s.replace("'", '’')


def forest(refs, problems):
    """The dot-and-range chart of SPEED as HTML rows (it reflows for a phone); every printed number is tested on its page."""
    import math
    lo_x, hi_x = math.log(0.4), math.log(3.4)
    pos = lambda v: (math.log(v) - lo_x) / (hi_x - lo_x) * 100
    assert round(0.118 / 0.091, 2) == 1.30 and round(0.107 / 0.097, 2) == 1.10
    guides = ''.join(f'<i{" class=\"one\"" if g == 1 else ""} style="left:{pos(g):.2f}%"></i>' for g in (0.5, 1, 2, 3))
    out = ['<div class="frow axis"><div class="flab"></div><div class="ftrack">'
           + ''.join(f'<span style="left:{pos(g):.2f}%">{t}</span>' for g, t in ((0.5, '0.5×'), (1, '1× (no change)'), (2, '2×'), (3, '3×')))
           + '</div></div>']
    group = None
    for grp, label, v, lo, hi, shown, fid, needles in SPEED:
        sid = refs.rows[fid]['sid']
        for nd in needles:
            if L.squash(nd) not in L.page(sid): problems.append(([fid], 'chart number: ' + nd))
        if grp != group:
            group = grp
            out.append(f'<div class="frow grp"><div class="flab">{typo(html.escape(grp, quote=False))}</div><div class="ftrack">{guides}</div></div>')
        n = refs.number(fid)
        marks = guides
        if lo is not None: marks += f'<span class="rng" style="left:{pos(lo):.2f}%;width:{pos(hi) - pos(lo):.2f}%"></span>'
        marks += f'<span class="dot" style="left:{pos(v):.2f}%"></span>'
        if hi is not None and pos(hi) > 86 and pos(lo) > 25: marks += f'<span class="val" style="right:calc({100 - pos(lo):.2f}% + 9px)">{shown}</span>'
        elif hi is not None and pos(hi) > 86: marks += f'<span class="val" style="left:calc({pos(v):.2f}% + 10px)">{shown}</span>'   # a wide range: beside its dot
        else: marks += f'<span class="val" style="left:calc({pos(hi if hi is not None else v):.2f}% + 10px)">{shown}</span>'
        out.append(f'<div class="frow"><div class="flab">{typo(html.escape(label, quote=False))}<sup><a href="#r{n}">{n}</a></sup></div>'
                   f'<div class="ftrack">{marks}</div></div>')
    return (f'<figure class="fig"><figcaption><h4>{typo(html.escape(SPEED_TITLE, quote=False))}</h4>'
            f'<p class="sub">{typo(html.escape(SPEED_SUB, quote=False))}</p></figcaption>'
            f'<div class="forest">{"".join(out)}</div><p class="fnote">{render(SPEED_NOTE, refs, problems)}</p></figure>')


def nice_date(d):
    d = re.split(r'[\[(]', d or '', maxsplit=1)[0].strip()
    mon = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})$', d)
    if m: return f'{mon[int(m.group(2)) - 1]} {int(m.group(3))}, {m.group(1)}'
    m = re.match(r'^(\d{4})-(\d{2})$', d)
    if m: return f'{mon[int(m.group(2)) - 1]} {m.group(1)}'
    return 'undated' if d.lower() in ('not shown', 'undated', '') and (d or '').strip() else d


CSS = """
:root{--ink:#191919;--grey:#666666;--axis:#c2c2c2;--grid:#e7e7e7;--hawk:#257de0}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:#ffffff;color:var(--ink);font-family:WRInter,serif;font-size:16px;line-height:1.45}
a{color:inherit}
.page{max-width:1296px;margin:0 auto;padding:0 48px 64px}
.rule{height:2px;background:var(--ink);margin:30px -48px 26px;position:relative}
.rule::after{content:"";position:absolute;left:0;top:-4px;width:60px;height:10px;background:var(--ink)}
.kicker{margin:0 0 10px;color:var(--grey);font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.09em}
h1{margin:0;font-size:42px;line-height:1.07;font-weight:700;text-wrap:balance;max-width:24em}
.deck{margin:16px 0 0;color:var(--grey);font-size:19px;line-height:1.4;max-width:47em;text-wrap:pretty}
.cap{margin:0;color:var(--grey);font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;line-height:1.35}
.cap b{color:var(--ink)}
sup{font-size:.68em;line-height:0;margin-left:1px;color:var(--grey);font-weight:400;white-space:nowrap}
sup a{text-decoration:none}
sup a:hover{text-decoration:underline}

/* the chain */
.map{margin-top:44px}
.premise{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin:0 0 30px;padding:16px 0 24px;border-top:2px solid var(--hawk);
  border-bottom:1px solid var(--axis)}
.premise .phead{grid-column:1 / -1;margin:0 0 14px;color:var(--ink)}
.pcard{margin-right:40px}
.premise h2{margin:5px 0 14px;font-size:22px;line-height:1.18;font-weight:700;text-wrap:balance}
.premise .firm{margin:5px 0 14px;font-size:15.5px;line-height:1.3;font-weight:700}
.premise .quote{padding-bottom:18px}
.premise .jump{margin-top:12px}
.chainhead{margin:0 0 14px !important;color:var(--ink) !important}
.ev .head.prem{display:block}
.ev .head.prem h3{margin-top:6px}
.groups{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:0 0 20px}
.groups .cap{padding-bottom:8px;border-bottom:1px solid var(--axis);margin-right:32px}
.groups .g123{grid-column:1 / span 3}
.chain{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));
  grid-template-rows:repeat(6,auto)}
.link{display:grid;grid-template-rows:subgrid;grid-row:span 6}
.link > *{margin-right:32px}
.rail{position:relative;height:48px;margin:0 0 16px !important}
.rail::before{content:"";position:absolute;left:0;right:0;top:23px;height:2px;background:var(--axis)}
.link:last-child .rail::before{display:none}
.link:nth-last-child(2) .rail::after{content:"";position:absolute;right:3px;top:17px;border-left:11px solid var(--axis);
  border-top:7px solid transparent;border-bottom:7px solid transparent}
.ring{position:absolute;left:0;top:1px;width:46px;height:46px;border-radius:50%;border:2.5px solid var(--hawk);
  background:#ffffff;display:grid;place-items:center;font-size:18px;font-weight:700;font-variant-numeric:tabular-nums;
  text-decoration:none}
.link h2{margin:0 32px 18px 0;font-size:21px;line-height:1.2;font-weight:700;text-wrap:balance}
.grp{display:none}
.says{padding-bottom:12px}
.says .firm{margin:5px 0 0;font-size:15.5px;line-height:1.3;font-weight:700;text-wrap:balance}
.quote{padding-bottom:26px}
.quote blockquote{margin:0;padding:1px 0 1px 13px;border-left:2px solid var(--hawk)}
.quote blockquote p{margin:0;font-size:15.5px;line-height:1.42}
.quote blockquote footer{margin-top:7px;color:var(--grey);font-size:12.5px}
.today .status{margin:7px 0 0;color:var(--grey);font-size:24px;line-height:1.14;font-weight:700;text-wrap:balance}
.today .note{margin:9px 0 0;color:var(--grey);font-size:14.5px;line-height:1.4;text-wrap:pretty}
.jump{margin-top:16px;font-size:13.5px}
.jump a{color:var(--ink);text-decoration:underline;text-decoration-color:var(--axis);text-underline-offset:3px}

/* the two exits and the foot of the figure */
.exits{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));margin-top:40px;border-top:1px solid var(--axis);padding-top:20px}
.exits div{margin-right:32px}
.exits h3{margin:0 0 6px;font-size:16px;font-weight:700}
.exits p{margin:0;color:var(--grey);font-size:15px;line-height:1.45;max-width:36em;text-wrap:pretty}
.leaves{margin-top:26px;border-top:1px solid var(--axis);padding-top:14px;color:var(--grey);font-size:14.5px;line-height:1.45}
.leaves strong{color:var(--ink)}
.exits.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.watch .exits{margin-top:14px}
.ev .head .gloss{font-size:13px;line-height:1.4}

/* for and against */
.evidence{margin-top:64px}
.evidence > h2,.sources > h2{margin:0 0 6px;font-size:26px;line-height:1.15;font-weight:700}
.evidence > .lede{margin:0 0 8px;color:var(--grey);font-size:16px;max-width:48em}
.ev{display:grid;grid-template-columns:232px repeat(3,minmax(0,1fr));column-gap:32px;border-top:1px solid var(--axis);
  padding:22px 0 14px;margin-top:18px;scroll-margin-top:12px}
.ev .head{display:grid;grid-template-columns:38px minmax(0,1fr);column-gap:12px;align-content:start}
.ev .head .ring{position:static;width:38px;height:38px;font-size:16px;border-width:2px}
.ev .head h3{margin:7px 0 0;font-size:17px;line-height:1.22;font-weight:700}
.ev .head .st{grid-column:2;margin:8px 0 0;color:var(--grey);font-size:13.5px;line-height:1.35}
.ev .col p{margin:8px 0 0;font-size:14.5px;line-height:1.48;text-wrap:pretty}
.ev .col .cap + p{margin-top:9px}
.ev .col .cap.second{margin-top:20px}

.ev.has-fig .head{grid-row:1 / span 3}
.ev .lq{grid-column:2 / -1;margin:0 0 34px;padding:1px 0 1px 14px;border-left:2px solid var(--hawk);max-width:44em}
.ev .lq p{margin:0;font-size:17px;line-height:1.42;text-wrap:pretty}
.ev .lq footer{margin-top:7px;color:var(--grey);font-size:12.5px}
.ev .figs{grid-column:2 / -1}
.ev .fig{margin:0 0 40px}
.svgw svg{display:block;width:100%;height:auto;font-kerning:normal}
.svgw.wide{max-width:880px}
.svgw.wide.slope{max-width:880px}
.svgw.narrow{display:none;max-width:358px}
.dot.open{background:#ffffff;box-shadow:none;border:2px solid var(--ink);width:10px;height:10px}
.who{margin-top:18px;border-top:1px solid var(--axis)}
.wrow{display:grid;grid-template-columns:232px 118px minmax(0,1fr) 190px;column-gap:32px;padding:14px 0;border-bottom:1px solid var(--grid);
  font-size:14.5px;line-height:1.48}
.wrow.whead{padding:10px 0;border-bottom:1px solid var(--axis)}
.wwho b{display:block;font-weight:700;line-height:1.3}
.wwho span{display:block;margin-top:3px;color:var(--grey);font-size:13.5px}
.wlink .cap{display:none}
.whow{color:var(--grey)}
.fig h4{margin:0;font-size:20px;line-height:1.2;font-weight:700;text-wrap:balance;max-width:32em}
.fig .sub{margin:7px 0 16px;color:var(--grey);font-size:14.5px;line-height:1.4;max-width:46em;text-wrap:pretty}
.frow{display:grid;grid-template-columns:minmax(0,42%) minmax(0,1fr)}
.flab{padding:5px 18px 5px 0;font-size:14px;line-height:1.3}
.frow.grp .flab{padding-top:13px;font-size:14.5px;font-weight:700}
.ftrack{position:relative;min-height:28px}
.ftrack i{position:absolute;top:0;bottom:0;width:1px;background:var(--grid)}
.ftrack i.one{background:#999999}
.frow.axis .ftrack{min-height:22px}
.frow.axis span{position:absolute;top:0;transform:translateX(-50%);color:var(--grey);font-size:12.5px;white-space:nowrap;
  font-variant-numeric:tabular-nums}
.rng{position:absolute;top:50%;height:2px;margin-top:-1px;background:var(--ink)}
.dot{position:absolute;top:50%;width:10px;height:10px;margin:-5px 0 0 -5px;border-radius:50%;background:var(--ink);
  box-shadow:0 0 0 2px #ffffff}
.val{position:absolute;top:50%;transform:translateY(-50%);font-size:13px;font-weight:700;white-space:nowrap;
  font-variant-numeric:tabular-nums;background:#ffffff;padding:0 2px}
.fnote{margin:14px 0 0;color:var(--grey);font-size:13px;line-height:1.45;max-width:64em;text-wrap:pretty}
.part{cursor:pointer}
.docs{margin:14px 0 0;padding:10px 14px 12px;border-left:3px solid var(--hawk);background:#f6f8fb;font-size:13.5px;line-height:1.45;max-width:64em}
.docs-h{margin:0 0 6px}
.docs ol{margin:0;padding-left:26px;color:var(--grey)}
.docs li{margin:0 0 4px}
.docs li a{color:var(--ink);text-decoration:underline;text-decoration-color:var(--axis);text-underline-offset:2px}
.docs-x{margin-top:6px;font:inherit;font-size:13px;color:var(--ink);background:#ffffff;border:1px solid var(--axis);border-radius:4px;padding:3px 10px;cursor:pointer}

.sources{margin-top:56px;border-top:1px solid var(--axis);padding-top:22px}
.sources ol{margin:12px 0 0;padding-left:26px;columns:2;column-gap:48px;color:var(--grey);font-size:13px;line-height:1.45}
.sources li{margin:0 0 6px;break-inside:avoid;padding-left:2px}
.sources li a{color:var(--ink);text-decoration:underline;text-decoration-color:var(--axis);text-underline-offset:2px}
.made{margin-top:22px;color:var(--grey);font-size:13px;line-height:1.45;max-width:60em}

@media (max-width:900px){
  .page{padding:0 16px 44px}
  .rule{margin:18px -16px 20px}
  h1{font-size:28px;line-height:1.1}
  .deck{font-size:16.5px}
  .map{margin-top:30px}
  .groups{display:none}
  .premise{display:block;padding:14px 0 6px}
  .pcard{margin:0 0 26px}
  .premise h2{font-size:20px}
  .premise .jump{margin:12px 0 0}
  .chain{display:block}
  .link{display:grid;grid-template-columns:44px minmax(0,1fr);grid-template-rows:none;column-gap:14px;padding-bottom:0}
  .link > *{grid-column:2;margin-right:0}
  .link > .rail{grid-column:1;grid-row:1 / span 7;height:auto;margin:0 !important}
  .rail::before{left:21px;right:auto;top:0;bottom:0;width:2px;height:auto}
  .link:nth-last-child(2) .rail::after{right:auto;left:15px;top:auto;bottom:1px;border-left:7px solid transparent;
    border-right:7px solid transparent;border-top:11px solid var(--axis);border-bottom:0}
  .ring{width:44px;height:44px;top:0}
  .grp{display:block;margin:0 0 8px !important;padding-top:2px}
  .link h2{margin:9px 0 14px;font-size:19px}
  .link:first-child h2,.link:last-child h2{margin-top:0}
  .says{padding-bottom:10px}
  .quote{padding-bottom:20px}
  .today .status{font-size:21px}
  .jump{margin:14px 0 34px}
  .link:last-child .jump{margin-bottom:0}
  .exits{display:block;margin-top:30px}
  .exits div{margin:0 0 18px}
  .evidence{margin-top:46px}
  .evidence > h2,.sources > h2{font-size:22px}
  .ev{display:block;padding-bottom:8px}
  .ev .fig{margin:22px 0 30px}
  .ev .lq{margin:16px 0 0}
  .ev .lq p{font-size:16px}
  .svgw.wide{display:none}
  .svgw.narrow{display:block}
  .wrow{display:block;padding:14px 0}
  .wrow.whead{display:none}
  .wlink{margin:4px 0 6px;color:var(--grey);font-size:13.5px}
  .wlink .cap{display:inline;font-size:11.5px}
  .whow{margin-top:6px;font-size:13.5px}
  .fig h4{font-size:18px}
  .frow{display:block}
  .flab{padding:9px 0 1px}
  .frow.axis .flab,.frow.grp .ftrack{display:none}
  .frow.grp .flab{padding-top:16px}
  .ftrack{min-height:24px}
  .ev .col .cap{margin-top:20px}
  .sources ol{columns:1}
}
"""


def font_css():
    out = []
    for weight, name in ((400, 'WRInter-Regular.woff2'), (700, 'WRInter-Bold.woff2')):
        b = base64.b64encode((KIT / name).read_bytes()).decode()
        out.append(f"@font-face{{font-family:WRInter;font-weight:{weight};font-style:normal;"
                   f"src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return '\n'.join(out)


def in_data_file(words, sid):
    """A saved data file (a CSV the page saver stored as body.bin, its text.txt only a header): the words must stand in it."""
    import json
    d = L.P / sid
    try: meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
    except (OSError, ValueError): return False
    if not meta.get('content_type', '').startswith('text/csv') or not (d / 'body.bin').exists(): return False
    q = L.squash(words)
    return len(q) >= 6 and q in L.squash((d / 'body.bin').read_text(encoding='utf-8', errors='replace'))


if PUBLIC: in_data_file = L.in_data_file


def page_facts(rows):
    """Facts read for this page and not yet in the verdict's tables (page_facts.tsv beside this script): each must have its saved
    words on its saved page, and an id the verdict's facts do not use."""
    import csv
    side = []
    with open(HERE / 'page_facts.tsv', encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            assert r['id'] not in rows, f"page fact id already in the verdict's facts: {r['id']}"
            assert L.has(r['exact_words'], r['sid']) or in_data_file(r['exact_words'], r['sid']), \
                f"page fact {r['id']}: its saved words are not on its saved page {r['sid']}"
            rows[r['id']] = dict({k: '' for k in next(iter(rows.values()))}, **r); side.append(r['id'])
    assert not L.has('Most production code at GDM is now entirely AI-written', rows[side[0]]['sid']), 'the control failed: planted words were found on a saved page'
    assert in_data_file('Anonymized Chinese System', 'adj-argmap-13') and not in_data_file('Anonymized Chinese Systems of 2031', 'adj-argmap-13') \
        and not in_data_file('Anonymized Chinese System', 'adj-smugglec-141'), 'the control of the data-file check failed'
    return side


def build():
    rows = W.B.load(); side = page_facts(rows); refs = Refs(rows); problems = []
    ctl = 'planted words that only a fact\'s saved words hold'          # the control of the saved-words-only check
    assert found(ctl, ['c'], {'c': dict(rows['g02'], exact_words=rows['g02']['exact_words'] + ' ' + ctl)}) and WORDS_ONLY.pop()[1] == ctl, \
        'the control failed: a quotation held only in saved words was not listed'
    assert not WORDS_ONLY
    R = lambda t, **k: render(t, refs, problems, **k)
    deck = R(DECK)            # rendered in page order, so the reference numbers run down the page
    cards = []
    for i, P in enumerate(PREMISES, 1):
        cards.append(f"""<div class="pcard" id="l{P['pid']}">
      <p class="cap">Premise {i}</p>
      <h2>{typo(html.escape(P['claim'], quote=False))}</h2>
      <p class="cap">Anthropic states it</p>
      <p class="firm">{R(P['firm'][0].upper() + P['firm'][1:])}</p>
      <div class="quote">
        <blockquote><p>{R(P['quote'], sup=False)}</p><footer>{html.escape(P['by'])}{R(' ' + TOK.search(P['quote']).group(0))}</footer></blockquote>
      </div>
      <div class="today">
        <p class="cap">Today’s reading</p>
        <p class="status">{typo(html.escape(P['status'], quote=False))}</p>
        <p class="note">{typo(html.escape(P['note'], quote=False))}</p>
      </div>
      <p class="jump"><a href="#{P['pid']}">For and against →</a></p>
    </div>""")
    premise = f"""<div class="premise">
    <p class="cap phead">Why act now: two premises beneath the reason given for urgency</p>
    {''.join(cards)}
  </div>
  <p class="cap chainhead">How acting would widen the gap: four links</p>"""
    links = []
    for k in LINKS:
        n = k['n']
        grp = GROUPS[0] if n == 1 else (GROUPS[1] if n == 4 else '')
        links.append(f"""  <li class="link" id="l{n}">
    <div class="rail"><a class="ring" href="#e{n}" aria-label="Link {n}: for and against">{n}</a></div>
    <h2>{'<span class="cap grp">' + html.escape(grp) + '</span>' if grp else ''}{typo(html.escape(k['claim'], quote=False))}</h2>
    <div class="says">
      <p class="cap">Anthropic states it</p>
      <p class="firm">{R(k['firm'][0].upper() + k['firm'][1:])}</p>
    </div>
    <div class="quote">
      <blockquote><p>{R(k['quote'], sup=False)}</p><footer>{html.escape(k['by'])}{R(' ' + TOK.search(k['quote']).group(0))}</footer></blockquote>
    </div>
    <div class="today">
      <p class="cap">Today's reading</p>
      <p class="status">{typo(html.escape(k['status'], quote=False))}</p>
      <p class="note">{typo(html.escape(k['note'], quote=False))}</p>
    </div>
    <p class="jump"><a href="#e{n}">For and against →</a></p>
  </li>""".replace("Today's", 'Today’s'))
    exits = ''.join(f'<div><h3>{typo(html.escape(h))}</h3><p>{R(t)}</p></div>' for h, t in EXITS)
    leaves, wrote = R(LEAVES_OUT), R(WHO_WROTE)
    assert A.epoch_row('Anthropic', 'Claude Fable 5 (xhigh)') == (164.18, 161.82, 166.91)      # the numbers link 3 prints
    assert A.epoch_row('Moonshot', 'Kimi K3.1 Pro (xhigh)') == (161.2, 158.95, 163.74)
    at, of = A.kimi_count()                                                                     # the count link 3 prints
    # find each item by its words, not its place in the list (an item added above it moved the count off on Nov 30)
    the = lambda items, words: [t for t in items if words in t]
    assert len(the(LINKS[2]['pro'], f'at or above {at} of the {of} American models')) == 1, (at, of)
    assert len(the(CLOSE['con'], f'at or above {at} of the {of} American models')) == 1, (at, of)   # premise 1 prints it too
    fit = {k: f'{lo:.1f} to {hi:.1f}' for k, (lo, hi) in A.lag_fits().items()}                   # the lag's direction by start date
    f2 = lambda lo_hi: f'from {lo_hi[0]:+.1f} to {lo_hi[1]:+.1f}'.replace('-', '−')
    assert A.lag_fits()[('epoch', '2024-01-01')] == (-2.5, -0.5), 'the six ways no longer give the verdict\'s narrowing from 2024'
    want = [f"grown by {fit[('epoch', '2025-01-20')]} months a year", f"run from −2.1 to +2.0 a year",
            f"grown by {fit[('lmarena', '2025-01-20')]} a year", f"by {fit[('lmarena', '2026-01-01')]} in 2026"]
    assert f2(A.lag_fits()[('epoch', '2026-01-01')]) == 'from −2.1 to +2.0', A.lag_fits()[('epoch', '2026-01-01')]
    fits_item = the(CLOSE['con'], "this page's straight-line fits")
    assert len(fits_item) == 1 and all(w in fits_item[0] for w in want), [w for w in want if not fits_item or w not in fits_item[0]]
    early = the(CLOSE['con'], 'Fitted from January 2024')                                       # version 13: its own paragraph
    assert len(early) == 1 and 'narrows instead, by 0.5 to 2.5' in early[0], early
    assert f"grown by {fit[('epoch', '2025-01-20')]} " in LAG_FIG[2] and 'narrows by 0.5 to 2.5' in LAG_FIG[2]
    assert all(lo > 0 for (s, d), (lo, hi) in A.lag_fits().items() if d == '2025-01-20'), 'not every fit since R1 widens: reword "two of four long series have widened"'
    # Artificial Analysis's archived leaderboard (Nov 30): the numbers the page prints are this build's fit to the agreed recounts
    aa = A.aa_fit(); sg = lambda v: f'{v:+.1f}'.replace('-', '−')
    assert aa['n'] == 17 and abs(aa['slope']) < 0.25 and aa['loo'][0] < 0 < aa['loo'][1], ('the archived series no longer holds level since R1: reword', aa)
    aa_words = [f"{aa['mean']} months on average", f"a slope of {sg(aa['slope'])} months a year",
                f"from {sg(aa['loo'][0])} to {sg(aa['loo'][1])} leaving out any one copy"]
    assert len(the(CLOSE['con'], "four long series have widened, one has held level and one, Artificial Analysis's Progress Index, has narrowed")) == 1
    assert all(w in the(CLOSE['con'], "Artificial Analysis's own leaderboard, recounted twice")[0] for w in aa_words), aa_words
    assert f"about {aa['mean']} months" in CLOSE['note'] and 'the records disagree' in CLOSE['status']
    assert (f"gives {aa['low'][1]:.1f} to {aa['high'][1]:.1f} months from {aa['first'].strftime('%B %Y')} to "
            f"{aa['last'].strftime('%B %Y')}, level since January 2025") in GAP_FIG[2], (aa['low'], aa['high'])
    assert f"{aa['low'][1]:.1f} to {aa['high'][1]:.1f} on its own pages as the Internet Archive saved them" in GAP_FIG[1]
    # Dec 1, 2026 (version 12): the numbers added by the checked reader findings
    assert f"it narrows by {abs(aa['slope_first']):.1f} a year" in the(CLOSE['con'], "Artificial Analysis's own leaderboard, recounted twice")[0], aa['slope_first']
    assert aa['slope_first'] < 0 and aa['first'].strftime('%B %Y') == 'October 2024', aa['first']
    assert sorted(A.arena_2024().values()) == [-1.1, 1.7, 2.8] and '(by 1.7 and 2.8)' in early[0] and '(by 1.1)' in early[0], A.arena_2024()
    us, cn = A.score_gap()
    assert f"{us - cn:.0f} of the leader's {us:.0f} points" in CLOSE['note'] and f'{us - cn:.0f} of {us:.0f} points' in GAP_FIG[2], (us, cn)
    assert "newest at 18 of 65" in CLOSE['note'] and 'newest at 18 of 65' in GAP_FIG[2]      # 65 and 47 on its page (c24)
    assert A.china_ahead() == {'2026-06-30': 4, '2026-07-10': 5}, A.china_ahead()               # "four to five months of 2025"
    # version 13: the numbers added by the second pair of readers' checked findings
    assert A.own_rule_2026() == -1.2 and 'narrowed by 1.2 a year' in fits_item[0], A.own_rule_2026()
    assert A.over_a_year() == ['epoch', 'lmarena_as_published', 'lmarena_release_dates'], A.over_a_year()   # "two of three ways", "none two years"
    assert A.arena_leaders() == {'deepseek-r1'}, A.arena_leaders()                               # "only DeepSeek's R1 led"
    assert A.aa_months() == (20, ['2026-03']) and 'in 20 copies' in GAP_FIG[1] and '(20 copies, none used from March 2026)' in GAP_FIG[2], A.aa_months()
    # the Progress Index (two counts) and the start-date test on every long series
    pg = A.progress_fit(); p_item = the(CLOSE['pro'], "has narrowed on Artificial Analysis's Progress Index")
    assert len(p_item) == 1 and pg['r1'][1] < 0 and pg['starts_max'] < 0, ('reword the Progress Index item', pg)
    p_words = [f"averaged {pg['mean']:.1f} months since R1 and, with {pg['today_model']}, released on {pg['today_released']}, is {pg['last']:.1f} today", f"narrowing by {-pg['r1'][1]:.1f} to {-pg['r1'][0]:.1f} months a year",
               f"is {-pg['own_without']:.1f} a year, not {-pg['own']:.1f}", f"level ({-pg['without'][1]:.2f}) to {-pg['without'][0]:.1f}",
               f"scored {pg['jump']:.0f} points above", f"about {A.points_gaps()[0]:.0f} the day before R1 came out, {pg['gap_r1']:.0f} that day and {pg['gap_now']:.0f} on Nov 26",
               'it was {:.1f}, {:.1f} and {:.1f} {{{{s39}}}}'.format(*A.epoch_points())]
    assert all(w in p_item[0] for w in p_words) and -0.05 < pg['without'][1] <= 0, ([w for w in p_words if w not in p_item[0]], pg)
    assert pg['lone'] == ('OpenChat 3.5 (1210)', '2024-06-06') and pg['over_year_to'] == '2024-06-06' and pg['high'] < 24 and pg['low'] > 0, pg
    assert pg['from_2024'][1] < 0 and pg['n_2024'] == 4, pg
    assert f"has narrowed, to {pg['last']:.1f} months" in CLOSE['note'] and pg['own_without'] / pg['own'] < 0.5, pg
    es = A.epoch_starts(); grows = [s for s in es if s <= '2025-07-01']; split = [s for s in es if s >= '2025-08-01']
    assert all(es[s][1] > 0 for s in grows) and all(es[s][1] < 0 < es[s][2] for s in split) and len(split) == 6, es
    assert all(es[s][0] < 0 for s in split if s >= '2025-09-01') and es['2025-08-01'][0] > 0, es
    assert f"grows by {es['2025-01-20'][0]:.1f} a year from R1's day and by {es['2025-06-01'][0]:.1f} from June 2025" in fits_item[0], es
    assert 'fell from about fifteen months in June 2024 to one in January 2025, and is seven now' in LAG_FIG[0] and [round(x) for x in A.epoch_swing()] == [15, 1, 7], A.epoch_swing()
    assert A.arena_starts() > 0, A.arena_starts()
    # version 14: one standard for level (A.LEVEL), and the numbers added by version 13's checked reader findings
    sg14 = A.epoch_signs(); allsix = [s for s in sg14 if '2024-12-01' <= s <= '2025-05-01']
    assert len(allsix) == 7 and all(sg14[s] == (6, 0, 0) for s in allsix), sg14                # R1's day and six month starts
    assert sg14['2024-10-01'] == sg14['2024-11-01'] == (5, 0, 1) and sg14['2025-06-01'] == sg14['2025-07-01'] == (5, 1, 0), sg14
    assert abs(aa['slope']) <= A.LEVEL and abs(pg['without'][1]) <= A.LEVEL, (aa['slope'], pg['without'])
    sa = A.aa_start_slopes(); assert all(sa[s] < -A.LEVEL for s in sa if s not in ('2025-01-01', '2025-02-01')) and len(sa) == 15, sa
    assert all(abs(sa[s]) <= A.LEVEL for s in ('2025-01-01', '2025-02-01')), sa                 # "narrows from most other starting months"
    assert A.archive_shifts() == ((88.8, 60.2), (63.6, 57.5), (68.5, 44.1)), A.archive_shifts()
    assert A.over_year_months() == (['2024-04', '2024-05', '2024-06'], ['2024-04', '2024-05', '2024-06'],
                                    ['2026-07', '2026-08', '2026-11'], [], ('2023-12', '2024-09', 10, 17.6)), A.over_year_months()
    assert A.progress_over_year() == ({'china_release_clock': ('2024-06-06', 'OpenChat 3.5 (1210)'), 'first_threshold': ('2024-06-06', 'OpenChat 3.5 (1210)'),
                                       'floor': ('2024-09-18', 'Qwen2 Instruct 72B'), 'linear_crossing': ('2024-09-18', 'Qwen2 Instruct 72B'),
                                       'nearest_score': ('2024-09-18', 'Qwen2 Instruct 72B')}), A.progress_over_year()
    assert tuple(round(x, 1) for x in pg['from_2024']) == (-4.4, -2.9) and tuple(round(x, 1) for x in pg['from_june']) == (-3.4, -1.1), pg
    assert tuple(round(x, 1) for x in A.arena_2026_second()) == (4.2, 5.6), A.arena_2026_second()
    assert A.epoch_same_dates() == (30, 5.8), A.epoch_same_dates()
    # one model left out at a time (two counts agree on every fit): the words that print it
    om = A.one_model(); f1 = lambda lo_hi: f'by {abs(lo_hi[0]):.1f} to {abs(lo_hi[1]):.1f}'
    assert om['epoch'][0] > 0 and om['arena'][0] > 0 and om['progress'][1] < 0, ('a left-out model turns a record that moved: reword', om)
    assert om['archive'][0] < -A.LEVEL and om['archive'][1] > A.LEVEL, ('the level record no longer goes either way: reword', om)
    d_item = fits_item[0]; a_item = the(CLOSE['con'], "Artificial Analysis's own leaderboard, recounted twice")[0]
    assert f"on LMArena's ({f1(om['arena'])} a year)" in d_item and f"({f1(om['epoch'])}; by this page's rule {f1(om['epoch_own'])})" in d_item, om
    assert f"it narrows by {-om['progress_own'][1]:.1f} to {-om['progress_own'][0]:.1f} a year" in p_item[0], om
    assert f"from {sg(om['archive'][0])} to {sg(om['archive'][1])} leaving out any one model" in a_item, om
    assert om['arena_turns'] == {'claudeopus46': {'lmarena_same_board': ['2025-12-01', '2026-01-01'],
                                 'lmarena_release_dates': ['2025-11-01', '2025-12-01', '2026-01-01']}}, om['arena_turns']
    assert round(om['arena_low'], 1) == -1.2 and om['n_progress'] == 80, om
    assert {m: (sum(len(v) for v in w.values()), sorted({s for v in w.values() for s in v})) for m, w in om['progress_turns'].items()} == {
        'o1-preview': (4, ['2024-10-01', '2024-11-01', '2024-12-01']), 'Kimi K3.1 Pro': (2, ['2025-12-01', '2026-01-01'])}, om['progress_turns']
    assert 0.3 < om['progress_high'] <= 0.35, om
    held = ['2025-02-01', '2025-03-01', '2025-04-01']; later = [d.isoformat() for d in A._months((2025, 5), (2026, 1))]
    assert not set(om['epoch_turned_starts']) & set(held) and set(om['epoch_turned_starts']) == set(later), om['epoch_turned_starts']
    assert min(om['epoch_low_by_start'][s] for s in held) > A.LEVEL, om['epoch_low_by_start']
    assert A.aa_starts() < 0, A.aa_starts()
    tally = A.tally_gap()
    assert tally['2025-12-31'] < tally['2026-03-31'] < tally['2026-06-30'], 'the chip gap no longer widens to June 2026: reword the lag chart note'
    assert A.series_svg('07_yardsticks_map').count('data-facts="am39"') == 2, 'the yardsticks chart no longer draws the Progress Index'
    assert A.progress_drawn() == (30, 4.6) and 'Index, 4.6 on average since July 2024' in GAP_FIG[1], A.progress_drawn()
    assert f"narrowed by {-pg['r1'][1]:.1f} to {-pg['r1'][0]:.1f} " in GAP_FIG[2] and 'until June 7, 2024 one Chinese model' in GAP_FIG[2], pg['r1']
    assert A.series_svg('07_yardsticks_map').count('data-facts="am22"') == 2, 'the yardsticks chart no longer draws the archived series'
    col = lambda cap, items, second=None: (
        f'<div class="col"><p class="cap">{cap}</p>' + ''.join(f'<p>{R(t)}</p>' for t in items)
        + (f'<p class="cap second">{second[0]}</p>' + ''.join(f'<p>{R(t)}</p>' for t in second[1]) if second and second[1] else '')
        + '</div>')
    ev = []
    for i, P in enumerate(PREMISES, 1):
        ev.append(f"""  <section class="ev has-fig" id="{P['pid']}">
    <div class="head prem"><p class="cap">Premise {i}: why act now</p><h3>{typo(html.escape(P['claim'], quote=False))}</h3>
      <p class="st">Today’s reading: {typo(html.escape(P['status'][0].lower() + P['status'][1:], quote=False))}</p></div>
    <blockquote class="lq"><p>{R(P['quote'], sup=False)}</p><footer>{html.escape(P['by'])}{R(' ' + TOK.search(P['quote']).group(0))}</footer></blockquote>
    {col('Anthropic’s own words', P['own'])}
    {col('Supports it', P['pro'])}
    {col('Cuts against it', P['con'], ('Not every supporter of the controls needs it' if P['pid'] == 'pb' else 'Still open', P['open']))}
  </section>""")
    for k in LINKS:
        n = k['n']
        N = lambda t: render(t, refs, problems)
        if n == 1:
            fig = forest(refs, problems) + A.figure(SHARE_FIG[0], SHARE_FIG[1], A.share_chart(refs, problems, sq, typo), N(SHARE_FIG[2]), typo)
        elif n == 2:
            fig = (A.figure(LABS_FIG[0], LABS_FIG[1], A.labs_slope(refs, problems, sq), N(LABS_FIG[2]), typo)
                   + A.figure(LAG_FIG[0], LAG_FIG[1], A.series_svg('06_lag'), N(LAG_FIG[2]), typo)
                   + A.figure(HIST_FIG[0], HIST_FIG[1], A.gap_chart(*A.gap_history(HIST_FIG[2], HIST_FIG[0], problems)), N(HIST_FIG[2]), typo))
        elif n == 3:
            fig = A.figure(GAP_FIG[0], GAP_FIG[1], A.series_svg('07_yardsticks_map'), N(GAP_FIG[2]), typo)
        else:
            fig = (A.figure(MONTHS_FIG[0], MONTHS_FIG[1], A.series_svg('09_months'), N(MONTHS_FIG[2]), typo)
                   + A.figure(RAND_FIG[0], RAND_FIG[1], A.rand_chart(refs, problems, sq), N(RAND_FIG[2]), typo))
        fig = f'<div class="figs">{fig}</div>'
        ev.append(f"""  <section class="ev{' has-fig' if fig else ''}" id="e{n}">
    <div class="head"><span class="ring">{n}</span><h3>{typo(html.escape(k['claim'], quote=False))}</h3>
      <p class="st">Today’s reading: {typo(html.escape(k['status'][0].lower() + k['status'][1:], quote=False))}</p>{('<p class="st gloss">' + R(GLOSS[n]) + '</p>') if n in GLOSS else ''}</div>
    <blockquote class="lq"><p>{R(k['quote'], sup=False)}</p><footer>{html.escape(k['by'])}{R(' ' + TOK.search(k['quote']).group(0))}</footer></blockquote>
    {fig}
    {col('Anthropic’s own words', k['own'])}
    {col('Supports it', k['pro'])}
    {col('Cuts against it', k['con'], ('Still open', k['open']))}
  </section>""")
    who = A.who_table(R, typo)
    watch = ''.join(f'<div><h3>{typo(html.escape(h))}</h3><p>{R(t)}</p></div>' for h, t in WATCH)
    # the control: a planted false quotation must be reported
    planted = []; render(PLANT[0], Refs(rows), planted)
    assert planted, 'the control failed: a planted false quotation was found on a saved page'
    n_cut = len(CUT); render(TURN_PLANT, Refs(rows), [])
    assert len(CUT) == n_cut + 1, 'the control failed: a quotation cut before ", but" on its saved page was not caught'
    CUT.pop()
    if CUT:
        for ids, q, nxt in CUT: print('CUT BEFORE A TURN', ids, '|', q[-90:], '|| the page goes on:', nxt[:70])
        raise SystemExit(f'stopped: {len(CUT)} quotation(s) stop where the saved page goes on with but/or/although...: print the rest or add a read TURN_OK line')
    if problems:
        for ids, q in problems: print('NOT FOUND', ids, '|', q[:140])
        raise SystemExit(f'stopped: {len(problems)} quotation(s) not found in the saved pages')
    src = []
    for n, sid in enumerate(refs.order, 1):
        first = next(f for m, f in refs.cited if m == n); r = rows[first]
        raw = NAME_TEXT.get(sid) or re.sub(r'\s+', ' ', r['source']).strip().rstrip('.')
        if sid.startswith('fact:'): raw = OWN.get(first, raw or "This project's computation")
        iso = re.split(r'[\[(]', r['page_date'] or '', maxsplit=1)[0].strip()
        if re.match(r'^\d{4}-\d{2}(-\d{2})?$', iso) and raw.endswith(iso): raw = raw[:-len(iso)].rstrip(' ,')   # the date is printed once, after the name
        name = name_typo(html.escape(raw, quote=False))
        url = None if sid.startswith('fact:') else URL_FOR.get(sid) or L.url_of(sid); date = nice_date(r['page_date'])
        if date and (date in raw or (iso and iso in raw)): date = ''
        m = re.match(r'^(\d{4})-(\d{2})-(\d{2})$', iso)
        if date and m and datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))).strftime('%B ') + f'{int(m.group(3))}, {m.group(1)}' in raw: date = ''   # written out in the name
        link = f'<a href="{html.escape(url)}">{name}</a>' if url else name
        src.append(f'<li id="r{n}">{link}{", " + html.escape(date) if date else ""}.</li>')
    today = L.build_date() if PUBLIC else datetime.date.today()      # the public build prints the date of the page it reproduces
    n_side = len({f for _, f in refs.cited if f in side})
    WORDS = ('no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen '
             'nineteen twenty twenty-one twenty-two twenty-three twenty-four twenty-five twenty-six twenty-seven twenty-eight '
             'twenty-nine thirty thirty-one thirty-two thirty-three thirty-four thirty-five thirty-six thirty-seven thirty-eight thirty-nine forty forty-one').split()
    made = (f"Built {today.strftime('%b')} {today.day}, {today.year} from the checked facts behind the full verdict, and from {WORDS[n_side]} facts "
            "read for this page (Google DeepMind's own use of AI, Toby Ord's posts, a Reuters report as Mint carries it, a passage of the "
            "Institute for Progress, Epoch AI's page on its GPU-clusters data, this page's computations on two of Epoch AI's files, its "
            "two recounts of Artificial Analysis's archived pages and two counts from its Progress Index, its two counts with one model left out, METR's present task lengths, and passages of METR's, RAND's, Alex Imas and "
            "co-authors', CRUX's and the Forecasting Research Institute's reports and Anthropic's card of November 9, Epoch AI's notes on its own index, an interview with Artificial Analysis's founders, Artificial Analysis's pages on its Progress Index and its method, a post by Nathan Lambert, an award to ChinaTalk, and passages "
            "of Anthropic's and its chief executive's other writing on when transformative AI arrives and what it would mean), which are "
            "not yet rows of the verdict's tables (the verdict reports Toby Ord's and the Reuters report's points from other copies) and "
            "have had at least one reading. Every quotation on this page was found word "
            "for word in the saved copy of its source by the script that builds it. The four links are this project's arrangement of the "
            "hawks' case; their readings follow Part 5 of the verdict (link 1's card adds facts read for this page), as does the first premise's level; its direction since January 2025 "
            "is this page's own straight-line fit to the verdict's recounts and to its own two of Artificial Analysis's archived "
            "pages and two from its Progress Index, computed by its build script; the fits with one model left out, on all four long records, are made by each of two counts (Part 5, fitting from January 2024, finds the direction not established, and does "
            "not yet hold the archived pages or the Progress Index). The second premise's reading is this page's "
            "own, from the facts it cites, most of them those of the verdict's Part 5 on link 1 and of its Part 6; Part 6 asks whether "
            "Washington acted on such urgency, and tests neither premise.")
    assert not WORDS_ONLY, f'quotations found only in a fact\'s saved words, not on its saved page: {WORDS_ONLY[:3]}'
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(KICKER)}: {html.escape(TITLE)}</title>
<style>
{font_css()}
{CSS}</style></head>
<body><main class="page">
<div class="rule"></div>
<header>
  <p class="kicker">{typo(html.escape(KICKER, quote=False))}</p>
  <h1>{typo(html.escape(TITLE, quote=False))}</h1>
  <p class="deck">{deck}</p>
</header>
<section class="map" aria-label="The premise and the chain of four links">
  {premise}
  <div class="groups"><p class="cap g123">{html.escape(GROUPS[0])}</p><p class="cap g4">{html.escape(GROUPS[1])}</p></div>
  <ol class="chain">
{chr(10).join(links)}
  </ol>
  <div class="exits">{exits}</div>
  <p class="leaves"><strong>What this leaves out</strong><br>{leaves}</p>
  <p class="leaves"><strong>Who wrote this, and who pays for the measurements</strong><br>{wrote}</p>
</section>
<section class="evidence" aria-label="For and against, link by link">
  <h2>For and against, link by link</h2>
  <p class="lede">For each premise and each link: the figures that bear on it, then what Anthropic itself says, what supports it, and what cuts against it. Numbers lead to the sources.</p>
{chr(10).join(ev)}
</section>
<section class="evidence whoelse" aria-label="Who else states a link">
  <h2>{typo(html.escape(WHO_TITLE, quote=False))}</h2>
  <p class="lede">{typo(html.escape(WHO_LEDE, quote=False))}</p>
  {who}
</section>
<section class="evidence watch" aria-label="What would show it">
  <h2>What would show it</h2>
  <p class="lede">What to look at next, and what each can show.</p>
  <div class="exits three">{watch}</div>
</section>
<section class="sources"><h2>Sources</h2>
  <ol>
  {chr(10).join(src)}
  </ol>
  <p class="made">{typo(html.escape(made, quote=False))}</p>
</section>
</main>
<script>
{PARTS_JS}
</script>
</body></html>
"""
    page = link_parts(page, refs)
    cited = ['ref\tfact\tpage\taddress\tsaved_words'] + [
        '\t'.join((str(n), f, rows[f]['sid'], (URL_FOR.get(rows[f]['sid']) or L.url_of(rows[f]['sid']) if rows[f]['sid'] else '') or '', re.sub(r'\s+', ' ', rows[f]['exact_words'])))
        for n, f in sorted(refs.cited)]
    nq = refs.quotes
    print(f'facts cited {len({f for _, f in refs.cited})}; sources {len(refs.order)}; quotations checked {nq}, NOT FOUND 0; '
          f'the planted false quotation was refused (control behaves); none cut before a but/or on its page '
          f'({len(TURN_OK)} read exceptions; the planted cut was caught)')
    return page, '\n'.join(cited) + '\n'


# The embedded series charts mark each part as a button "show the documents" (data-facts: the facts it draws). link_parts gives
# each part the page's reference numbers for those facts (data-refs); PARTS_JS shows those sources, copied from the page's own
# list, under the chart on a click or Enter, with a Close button.
PARTS_JS = """(function(){
function open(g){
var fig=g.closest('figure');if(!fig)return;
var box=fig.querySelector('.docs');
if(!box){box=document.createElement('div');box.className='docs';box.setAttribute('aria-live','polite');fig.insertBefore(box,fig.querySelector('.fnote'));}
box.textContent='';
var h=document.createElement('p');h.className='docs-h';var b=document.createElement('strong');b.textContent=g.getAttribute('data-label');
h.appendChild(b);h.appendChild(document.createTextNode(': the documents behind it'));box.appendChild(h);
var ol=document.createElement('ol');
g.getAttribute('data-refs').split(' ').forEach(function(n){var s=document.getElementById('r'+n);if(!s)return;var li=s.cloneNode(true);li.removeAttribute('id');li.value=Number(n);ol.appendChild(li);});
box.appendChild(ol);
var x=document.createElement('button');x.type='button';x.className='docs-x';x.textContent='Close';
x.addEventListener('click',function(){box.remove();g.focus();});box.appendChild(x);}
document.addEventListener('click',function(e){var g=e.target.closest&&e.target.closest('g.part');if(g)open(g);});
document.addEventListener('keydown',function(e){var g=e.target;if((e.key==='Enter'||e.key===' ')&&g.matches&&g.matches('g.part')){e.preventDefault();open(g);}});
})();"""


def link_parts(page, refs):
    """Give every chart part (data-facts) the page's reference numbers for its facts as data-refs; each part must get one."""
    by_fact = {}
    for n, f in refs.cited: by_fact.setdefault(f, set()).add(n)

    def one(m):
        ns = sorted({n for f in m.group(1).split() for n in by_fact.get(f, ())})
        assert ns, ('a chart part has no fact cited on the page', m.group(1))
        return f'{m.group(0)} data-refs="{" ".join(map(str, ns))}"'
    return re.sub(r'<g class="part" data-facts="([^"]+)"', one, page)


def audit(page):
    """Checks of the built page itself; returns a list of faults (empty when it passes)."""
    faults = []
    ids = set(re.findall(r'\bid="([^"]+)"', page))
    hrefs = re.findall(r'href="([^"]+)"', page)
    faults += [f'link to a missing anchor: {h}' for h in sorted({h for h in hrefs if h.startswith('#') and h[1:] not in ids})]
    faults += [f'external link not http(s): {h}' for h in hrefs if not h.startswith(('#', 'http://', 'https://'))]
    faults += [f'link carries a key: {h[:80]}' for h in hrefs if re.search(r'api[-_]?key|apikey|access[-_]?token|[?&](key|token)=', h, re.I)]
    used = {int(n) for n in re.findall(r'href="#r(\d+)"', page)}
    listed = {int(n) for n in re.findall(r'<li id="r(\d+)"', page)}
    parts = re.findall(r'<g class="part"[^>]*>', page)
    faults += [f'chart part without its references: {p[:90]}' for p in parts if not re.search(r'data-refs="\d+( \d+)*"', p)]
    faults += [f'chart part names an unlisted reference: {p[:90]}' for p in parts
               for n in re.findall(r'data-refs="([\d ]+)"', p)[:1] for k in n.split() if int(k) not in listed]
    if parts and 'g.part' not in page: faults.append('chart parts are marked as buttons but the page has no handler for them')
    faults += [f'reference {n} cited but not listed' for n in sorted(used - listed)]
    faults += [f'source {n} listed but never cited' for n in sorted(listed - used)]
    if listed != set(range(1, len(listed) + 1)): faults.append('sources are not numbered 1..n without gaps')
    body = re.sub(r'<svg.*?</svg>', '', page[page.find('<body'):], flags=re.S)
    secs = re.findall(r'<section class="ev[^"]*" id="(?:e\d|p[ab])".*?</section>', body, flags=re.S)
    cards = re.findall(r'<div class="quote">\s*<blockquote><p>(.*?)</p>', body, flags=re.S)
    if len(secs) != 6 or len(cards) != 6: faults.append(f'expected two premises and four links, and six sections: {len(cards)}, {len(secs)}')
    for card, sec in zip(cards, secs):
        if f'<blockquote class="lq"><p>{card}</p>' not in sec: faults.append('a section does not repeat its card\'s quotation: ' + card[:60])
    for sec in re.findall(r'<section class="ev[^"]*".*?</section>', body, flags=re.S):
        for para in re.findall(r'<div class="col">.*?</div>', sec, flags=re.S):
            for item in re.findall(r'<p>(.*?)</p>', para, flags=re.S):
                if '<sup>' not in item: faults.append('evidence item without a reference: ' + re.sub(r'<[^>]+>', '', item)[:80])
    for note in re.findall(r'<p class="fnote">(.*?)</p>', body, flags=re.S):
        if '<sup>' not in note: faults.append('figure note without a reference: ' + re.sub(r'<[^>]+>', '', note)[:80])
    visible = re.sub(r'<[^>]+>', ' ', re.sub(r'<(style|script)\b.*?</\1>', '', body, flags=re.S))
    if '"' in visible: faults.append('straight double quote in the text')
    if re.search(r"\w'\w", visible): faults.append('straight apostrophe in the text')
    if re.search(r'>[^<\n]*\S  \S', body): faults.append('double space in a text node')
    return faults


def audit_controls(page):
    """Each check must catch a planted fault."""
    plants = [page.replace('id="e2"', 'id="x2"', 1), page.replace('<li id="r3"', '<li id="r99"', 1),
              page.replace('href="https://', 'href="ftp://', 1), page.replace('</h1>', '  x</h1>', 1)]
    m = re.search(r'(<div class="col">.*?<p>)(.*?)(</p>)', page, flags=re.S)
    plants.append(page[:m.start(2)] + re.sub(r'<sup>.*?</sup>', '', m.group(2)) + page[m.end(2):])
    plants.append(page.replace('</h1>', ' "x"</h1>', 1))
    plants.append(re.sub(r'<blockquote class="lq"><p>.*?</p>', '<blockquote class="lq"><p>words of another link</p>', page, count=1, flags=re.S))
    plants.append(page.replace('href="https://', 'href="https://example.org/x?x-algolia-api-key=0&amp;u=https://', 1))
    plants.append(re.sub(r' data-refs="[\d ]+"', '', page, count=1))
    return [bool(audit(p)) for p in plants]


if __name__ == '__main__':
    page, cited = build()
    faults = audit(page); controls = audit_controls(page)
    if faults: raise SystemExit('stopped: page checks failed: ' + '; '.join(faults[:8]))
    if not all(controls): raise SystemExit(f'stopped: a page check missed its planted fault {controls}')
    print(f'page checks: anchors, links, reference numbers, a reference in every evidence item and figure note, typography: pass; '
          f'{len(controls)} planted faults caught')
    if '--check' in sys.argv:
        on_disk = OUT.read_text(encoding='utf-8')
        if on_disk != page: raise SystemExit('--check: the page on disk differs from a fresh build (stale): build it, then look again')
        print('--check: nothing written; the page on disk is the same as a fresh build')
    else:
        OUT.write_text(page, encoding='utf-8')
        (HERE / 'argument_map.cited.tsv').write_text(cited, encoding='utf-8')
        print('wrote', OUT, len(page.encode()), 'bytes;', HERE / 'argument_map.cited.tsv')
