"""
Post Database for @mensrise.in Instagram Channel
130 posts across 13 series (L through U), 10 posts each, 5 slides per post.
Target: Indian men 18-35, India + diaspora.
Visual: Dark cinematic backgrounds, white/gold text, Playfair Display + Inter fonts.
Gold accent: #d4af37
"""

POSTS = [
    # =========================================================================
    # SERIES L: "Men Everywhere" — Global comparison of men's suffering
    # =========================================================================
    {
        "id": "L-01",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "Same Sky, Different Chains",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "city skyline night dark clouds",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "REAL DATA — MEN WORLDWIDE",
                "content": [
                    {"type": "headline", "text": "Men die by suicide\n3.5x\nmore than women.\nGlobally."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody calls it a crisis.\nThey call it a statistic."}
                ],
                "source": "Source: World Health Organization, 2023"
            },
            {
                "type": "stat",
                "bg_keyword": "world map dark moody",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE GLOBAL NUMBERS",
                "content": [
                    {"type": "stat_block", "text": "Russia — 80% of suicides are men"},
                    {"type": "stat_block", "text": "India — 1 man dies by suicide every 4 minutes"},
                    {"type": "stat_block", "text": "USA — Men are 3.6x more likely to die by suicide"},
                    {"type": "stat_block", "text": "Japan — 70% of suicides are men"},
                    {"type": "stat_block", "text": "UK — Suicide is #1 killer of men under 45"}
                ],
                "source": "Sources: WHO, NCRB India 2022, CDC, ONS UK"
            },
            {
                "type": "body",
                "bg_keyword": "man standing alone rooftop night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "SAME SKY, DIFFERENT CHAINS",
                "content": [
                    {"type": "body", "text": "Different languages.\nDifferent currencies.\nDifferent gods."},
                    {"type": "divider"},
                    {"type": "body", "text": "But the same silence.\nThe same expectation to endure.\nThe same refusal to ask for help."},
                    {"type": "body", "text": "The chains look different.\nThe weight feels the same."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "cracked earth drought dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THE WORLD FUNDS",
                "content": [
                    {"type": "comparison_left", "text": "Global spending on\nmen's mental health programs:\n$0.03 per capita"},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "Men account for\n77% of all suicides worldwide.\nBut less than 25% of mental health funding\nis directed at men."},
                    {"type": "body", "text": "The math doesn't add up.\nBecause nobody is counting."}
                ],
                "source": "Source: Lancet Psychiatry, 2022"
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise over city dark gold",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Same sky.\nDifferent chains.\nOne truth:"},
                    {"type": "body", "text": "The world isn't broken for women only.\nIt's broken for men too.\nWe just stopped talking about it."},
                    {"type": "cta_text", "text": "Follow @mensrise.in\nShare this with a man who needs to know he's not alone."}
                ],
                "source": ""
            }
        ],
        "caption": "Men die by suicide 3.5x more than women. Globally.\n\nIn Russia. In Japan. In India. In the UK. In the US.\n\nDifferent countries. Different cultures. Same silence.\n\nWe don't talk about this enough. Not because it isn't real — but because we've been taught that men are supposed to handle it.\n\nHandle what? The pressure. The expectation. The loneliness. The fear of being seen as weak.\n\nThis is not a competition between genders. This is a crisis that is killing our brothers, fathers, sons, and friends.\n\nSame sky. Different chains.\n\nSave this. Send this to someone.\n\n#mensrise",
        "hashtags": "#meneverywhere #mensmentalhealth #malesuicideawareness #mentalhealthmatters #mensrise #toxicmasculinity #mentalhealth #suicide #breakthesilence #india #globalcrisis"
    },
    {
        "id": "L-02",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Man Who Left Home",
        "music": "A.R. Rahman — Maa Tujhe Salaam (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "airplane window night clouds dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "MEN EVERYWHERE — NRI EDITION",
                "content": [
                    {"type": "headline", "text": "He left India\nfor a better life."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody told him\nthe price of that ticket\nwas everything he loved."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty apartment night city lights window",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MAN WHO LEFT",
                "content": [
                    {"type": "body", "text": "He sends money home every month.\nHis parents show off his visa status.\nRelatives call him 'settled.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "But he eats dinner alone.\nMisses every festival.\nHears his mother's voice crack on the phone\nand pretends he didn't notice."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "split screen village and city dark",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "NRI vs STAYED BACK",
                "content": [
                    {"type": "comparison_left", "text": "THE MAN WHO LEFT:\n— Higher salary\n— Better infrastructure\n— Loneliness at 3 AM\n— Missed his father's last years\n— Identity crisis between two cultures"},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "THE MAN WHO STAYED:\n— Lower salary\n— Daily chaos\n— Family around the dinner table\n— Watched his parents age\n— Carries the weight of 'not enough'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man looking at phone dark room",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE TRUTH NOBODY SAYS",
                "content": [
                    {"type": "body", "text": "18 million Indians live abroad.\nMost of them are men."},
                    {"type": "divider"},
                    {"type": "body", "text": "Depression rates among Indian immigrants\nare 2x higher than the general population\nin host countries."},
                    {"type": "body", "text": "Because success without belonging\nis just survival with better furniture."}
                ],
                "source": "Source: Indian Journal of Psychiatry, 2021; Lancet Global Health"
            },
            {
                "type": "cta",
                "bg_keyword": "airport terminal empty night dark",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Whether you left\nor whether you stayed —"},
                    {"type": "body", "text": "You made a sacrifice.\nNobody gave you a medal for it.\nBut we see you."},
                    {"type": "cta_text", "text": "Tag a brother abroad.\nRemind him he's not forgotten.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He left India for a better life.\n\nBetter salary. Better roads. Better future.\n\nBut nobody told him about the cost:\n— Eating alone on Diwali\n— Missing his mother's birthday\n— Becoming a stranger in his own home\n— Building a life where nobody knows his real name\n\nAnd the man who stayed? He carries a different weight. The weight of 'not enough.' The comparison. The quiet sacrifice of choosing family over ambition.\n\nBoth paid a price. Neither gets acknowledged.\n\nWhether you left or stayed — you made a sacrifice no one talks about.\n\nTag a brother abroad. Remind him he matters.\n\n#mensrise",
        "hashtags": "#nrilife #meneverywhere #indianmen #mensrise #abroad #immigration #loneliness #sacrifice #indiandiaspora #homesick #mensmentalhealth"
    },
    {
        "id": "L-03",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Gulf Worker",
        "music": "Interstellar Theme — Hans Zimmer (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "construction site desert night dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "MEN EVERYWHERE — THE GULF",
                "content": [
                    {"type": "headline", "text": "He builds skyscrapers\nhe'll never live in."},
                    {"type": "divider"},
                    {"type": "body", "text": "50°C heat. 14-hour shifts.\nPassport locked in a drawer\nthat isn't his."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "desert construction dark dust",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS THEY HIDE",
                "content": [
                    {"type": "stat_block", "text": "30+ million South Asian men\nwork in Gulf countries"},
                    {"type": "stat_block", "text": "10,000+ Indian workers died\nin the Gulf between 2012-2022"},
                    {"type": "stat_block", "text": "Average salary: $200-400/month\nSent home: 70% of it"},
                    {"type": "stat_block", "text": "6,500+ migrant workers died\nbuilding Qatar's World Cup stadiums"}
                ],
                "source": "Sources: The Guardian, Indian Embassy reports, Human Rights Watch"
            },
            {
                "type": "body",
                "bg_keyword": "cramped worker dormitory dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "A DAY IN HIS LIFE",
                "content": [
                    {"type": "body", "text": "Wake up: 4:30 AM.\n12 men. One room. One bathroom.\nBreakfast: bread and tea."},
                    {"type": "divider"},
                    {"type": "body", "text": "Work in heat that melts roads.\nNo breaks longer than 10 minutes.\nCome back. Call home.\nLie that everything is fine."},
                    {"type": "body", "text": "He's building Dubai's future\nwhile his own children grow up\nwithout recognizing his face."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone screen glow dark room",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE KAFALA SYSTEM",
                "content": [
                    {"type": "body", "text": "Under the Kafala system,\nworkers cannot leave or switch jobs\nwithout their employer's permission."},
                    {"type": "divider"},
                    {"type": "body", "text": "Modern slavery with a corporate logo.\nAnd the world watches the World Cup\nbuilt on their bones."},
                    {"type": "body", "text": "These men are not statistics.\nThey are fathers from Kerala.\nSons from Bihar.\nBrothers from Nepal and Bangladesh."}
                ],
                "source": "Source: Amnesty International, 2023"
            },
            {
                "type": "cta",
                "bg_keyword": "sunset desert silhouette worker dark gold",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "He didn't leave home\nbecause he wanted to."},
                    {"type": "body", "text": "He left because his family needed him to.\nThe least we can do is remember his name."},
                    {"type": "cta_text", "text": "Share this for every man\nbuilding someone else's dream.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "30 million South Asian men work in Gulf countries.\n\nThey build the skyscrapers, the malls, the stadiums. They work 14-hour shifts in 50-degree heat. They share rooms with 12 strangers. They send 70% of their salary home.\n\nAnd when they die — from heat, exhaustion, or a fall — their families get a phone call and a body.\n\n10,000+ Indian workers died in the Gulf in the last decade. 6,500+ died building Qatar's World Cup infrastructure.\n\nThese are not numbers. These are fathers from Kerala. Sons from Bihar. Brothers who left everything so their families could eat.\n\nThe world celebrated the World Cup. Nobody mourned the men who built it.\n\nShare this. Their story deserves to be told.\n\n#mensrise",
        "hashtags": "#gulfworkers #meneverywhere #mensrise #migrantworkers #india #kerala #bihar #humanrights #kafala #modernday #worldcup #sacrifice #workersrights"
    },
    {
        "id": "L-04",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The American Paradox",
        "music": "Ludovico Einaudi — Experience",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "american city skyline night dark moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "MEN EVERYWHERE — USA",
                "content": [
                    {"type": "headline", "text": "The richest country\nin the world\nhas the loneliest men."},
                    {"type": "divider"},
                    {"type": "body", "text": "America sold men a dream.\nThen charged them their souls for it."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "empty american suburb night dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE AMERICAN MAN — BY THE NUMBERS",
                "content": [
                    {"type": "stat_block", "text": "Men are 3.6x more likely to die by suicide"},
                    {"type": "stat_block", "text": "1 in 3 fathers live apart from their children"},
                    {"type": "stat_block", "text": "Men make up 93% of workplace deaths"},
                    {"type": "stat_block", "text": "15% of American men have zero close friends\n(up from 3% in 1990)"},
                    {"type": "stat_block", "text": "Life expectancy gap: women outlive men by 5.8 years"}
                ],
                "source": "Sources: CDC, Census Bureau, BLS, Pew Research 2023"
            },
            {
                "type": "body",
                "bg_keyword": "man sitting alone bar dark moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PARADOX",
                "content": [
                    {"type": "body", "text": "They call it male privilege."},
                    {"type": "divider"},
                    {"type": "body", "text": "The privilege of dying first.\nThe privilege of being 93% of workplace deaths.\nThe privilege of being 70% of the homeless.\nThe privilege of losing your kids in court.\nThe privilege of being told your pain is power."},
                    {"type": "body", "text": "Some privilege."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "abandoned factory american rust belt dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE FORGOTTEN AMERICAN MAN",
                "content": [
                    {"type": "body", "text": "In the Rust Belt,\nfactories closed and took men's purpose with them."},
                    {"type": "body", "text": "In the suburbs,\nmen commute 2 hours to jobs they hate\nto buy things they don't need\nto impress people who don't care."},
                    {"type": "divider"},
                    {"type": "body", "text": "The American Dream\ndidn't include a chapter on meaning."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "american highway night dark tailights",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Wealth is not wellness.\nFreedom is not fulfillment."},
                    {"type": "body", "text": "If the richest nation can't solve male loneliness,\nmaybe the answer isn't money.\nMaybe it's connection."},
                    {"type": "cta_text", "text": "Follow @mensrise.in\nBecause this crisis has no borders."}
                ],
                "source": ""
            }
        ],
        "caption": "America: the richest country in the world.\n\nAlso:\n— Men are 3.6x more likely to die by suicide\n— 1 in 3 fathers don't live with their kids\n— 93% of workplace deaths are men\n— 15% of men have ZERO close friends\n— Men die nearly 6 years earlier than women\n\nWealth didn't save them. Freedom didn't free them.\n\nBecause the crisis facing men isn't about money or opportunity. It's about meaning. Connection. Being seen.\n\nIf the richest country on earth can't solve this, maybe the answer was never economic.\n\nMaybe it's human.\n\n#mensrise",
        "hashtags": "#meneverywhere #americanmen #mensrise #loneliness #malesuicide #mensmentalhealth #toxicmasculinity #usa #maleprivilege #mentalhealth"
    },
    {
        "id": "L-05",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Father's Equation",
        "music": "Max Richter — On The Nature Of Daylight",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "father holding child hand dark silhouette",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "MEN EVERYWHERE — FATHERHOOD",
                "content": [
                    {"type": "headline", "text": "What does it cost\nto be a father?"},
                    {"type": "divider"},
                    {"type": "body", "text": "Everything.\nAnd society still asks:\n'But what do fathers even do?'"}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "empty playground night dark moody",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE FATHER'S EQUATION",
                "content": [
                    {"type": "stat_block", "text": "India: Fathers get 0 days paternity leave by law\n(most countries: 0-5 days)"},
                    {"type": "stat_block", "text": "Only 4% of custody cases in India\nare decided in favor of fathers"},
                    {"type": "stat_block", "text": "Fathers who lose custody see their children\nan average of 4 days per month"},
                    {"type": "stat_block", "text": "Men who become fathers\nwork an average of 7 more hours/week\nthan before"}
                ],
                "source": "Sources: India Labour Law, Family Court data, ILO"
            },
            {
                "type": "body",
                "bg_keyword": "man working late night office dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE INVISIBLE SACRIFICE",
                "content": [
                    {"type": "body", "text": "He works overtime so his kids have a school.\nMisses the annual day.\nComes home to 'Papa, you're never here.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "He provides. He protects. He pays.\nBut if the marriage fails,\nhe becomes a visitor in his own child's life."},
                    {"type": "body", "text": "The equation:\nGive everything. Get weekends."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "family court building dark moody",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "FATHERHOOD AROUND THE WORLD",
                "content": [
                    {"type": "stat_block", "text": "Sweden: 90 days paid paternity leave"},
                    {"type": "stat_block", "text": "Japan: 12 months (but only 14% take it — stigma)"},
                    {"type": "stat_block", "text": "India: 15 days for govt employees. 0 by law."},
                    {"type": "stat_block", "text": "USA: 0 days federally mandated."},
                    {"type": "divider"},
                    {"type": "body", "text": "The message is clear:\nFathers are optional.\nAt least, that's what policy says."}
                ],
                "source": "Source: ILO, OECD Family Database 2023"
            },
            {
                "type": "cta",
                "bg_keyword": "father and child walking sunset dark gold",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "A father's love\nis not measured in hours.\nBut the world measures it that way anyway."},
                    {"type": "body", "text": "To every father fighting to stay present:\nWe see your sacrifice."},
                    {"type": "cta_text", "text": "Tag a father who deserves to hear this.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What does it cost to be a father?\n\nHis sleep. His health. His weekends. His hobbies. His friendships.\n\nAnd if the marriage doesn't work out? His children.\n\nIn India, only 4% of custody cases go to fathers. He becomes a visitor. A monthly bank transfer. A name the kids slowly stop mentioning.\n\nNo country in the world treats fatherhood as seriously as motherhood — not in policy, not in law, not in culture.\n\nFathers are not babysitters. They are not optional. They are not wallets.\n\nThey are half of every child's universe.\n\nTag a father who needs to hear this.\n\n#mensrise",
        "hashtags": "#fatherhood #meneverywhere #mensrise #dadsoftinstagram #custody #paternityLeave #indianfathers #fathersrights #mensmentalhealth #parenting"
    },
    {
        "id": "L-06",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Loneliness Epidemic",
        "music": "Ólafur Arnalds — Near Light",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty bench park night dark fog",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "MEN EVERYWHERE — LONELINESS",
                "content": [
                    {"type": "headline", "text": "He has 500 followers.\n0 people to call at 2 AM."},
                    {"type": "divider"},
                    {"type": "body", "text": "Male loneliness isn't trending.\nBecause lonely men don't make content.\nThey just disappear."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "crowded city street man alone dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE LONELINESS MAP",
                "content": [
                    {"type": "stat_block", "text": "Japan: 1.5 million 'hikikomori' men\nwithdrawn from society entirely"},
                    {"type": "stat_block", "text": "India: 43% of young men report\nhaving no one to confide in"},
                    {"type": "stat_block", "text": "USA: 15% of men have zero close friends\n(5x increase since 1990)"},
                    {"type": "stat_block", "text": "UK: Men are 2x less likely than women\nto have a close social network"}
                ],
                "source": "Sources: Japan Cabinet Office, India Today Youth Survey, Pew Research, Samaritans UK"
            },
            {
                "type": "body",
                "bg_keyword": "empty apartment night single light dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW IT HAPPENS",
                "content": [
                    {"type": "body", "text": "At 18, you have a gang.\nAt 22, everyone is busy.\nAt 25, you realize plans stopped happening.\nAt 28, you haven't had a real conversation in weeks."},
                    {"type": "divider"},
                    {"type": "body", "text": "It doesn't happen overnight.\nFriendships don't end.\nThey just stop being maintained.\nAnd men were never taught maintenance."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "japanese city neon rain night dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "KODOKUSHI — LONELY DEATH",
                "content": [
                    {"type": "body", "text": "In Japan, there's a word: Kodokushi.\nIt means 'lonely death.'"},
                    {"type": "body", "text": "30,000 people die alone each year in Japan.\nMost are men.\nSome aren't found for weeks. Months."},
                    {"type": "divider"},
                    {"type": "body", "text": "This isn't a Japanese problem.\nThis is what happens when an entire gender\nis taught that needing people is weakness."}
                ],
                "source": "Source: NHK, Japan Ministry of Health"
            },
            {
                "type": "cta",
                "bg_keyword": "two silhouettes bridge night dark gold light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Loneliness kills.\nNot metaphorically.\nLiterally."},
                    {"type": "body", "text": "Chronic loneliness is as deadly as smoking 15 cigarettes a day.\nCall someone today. Not tomorrow."},
                    {"type": "cta_text", "text": "Send this to a friend you haven't checked on.\n\nFollow @mensrise.in"}
                ],
                "source": "Source: Holt-Lunstad et al., Perspectives on Psychological Science"
            }
        ],
        "caption": "He has 500 followers and no one to call at 2 AM.\n\nIn Japan, 1.5 million men have withdrawn from society completely. In India, 43% of young men say they have no one to confide in. In America, the number of men with zero close friends has increased 5x since 1990.\n\nThis is not a personal failure. This is an epidemic.\n\nMen are never taught how to maintain friendships. We're taught to compete, provide, perform. Not connect.\n\nAnd when the loneliness hits — in your late 20s, after the wedding invites slow down, after the group chat goes quiet — there's no helpline for that.\n\nChronic loneliness is as deadly as smoking 15 cigarettes a day.\n\nCall someone today. Not tomorrow. Today.\n\n#mensrise",
        "hashtags": "#loneliness #meneverywhere #mensrise #maleloneliness #mensmentalhealth #hikikomori #connection #brotherhood #mentalhealth #india #japan"
    },
    {
        "id": "L-07",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Disposable Man",
        "music": "Hans Zimmer — Why Do We Fall",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "soldiers silhouette dark battlefield smoky",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "MEN EVERYWHERE — EXPENDABILITY",
                "content": [
                    {"type": "headline", "text": "Women and children first."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody ever asks:\nWhat about the men?"}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "war memorial dark night rain",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "DISPOSABLE BY DEFAULT",
                "content": [
                    {"type": "stat_block", "text": "97% of combat deaths in history are men"},
                    {"type": "stat_block", "text": "93% of workplace fatalities are men"},
                    {"type": "stat_block", "text": "Men are 80% of murder victims in India"},
                    {"type": "stat_block", "text": "90% of the most dangerous jobs\nare held by men"},
                    {"type": "stat_block", "text": "Only men are conscripted for war\nin most countries with mandatory service"}
                ],
                "source": "Sources: WHO, NCRB India, BLS, Selective Service"
            },
            {
                "type": "body",
                "bg_keyword": "coal mine dark underground worker",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE UNSPOKEN AGREEMENT",
                "content": [
                    {"type": "body", "text": "Society has an unspoken agreement:\nMen are expendable."},
                    {"type": "body", "text": "Who goes to war? Men.\nWho works the mines? Men.\nWho does the night shift? Men.\nWho climbs the tower in a storm? Men.\nWho is last off the sinking ship? Men."},
                    {"type": "divider"},
                    {"type": "body", "text": "And if he dies?\nHe gets a headline for a day\nand a replacement by Monday."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "construction worker high building dark wind",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PRICE OF 'REAL MAN'",
                "content": [
                    {"type": "body", "text": "Be a real man = be disposable.\nProtect everyone. Sacrifice yourself.\nDon't complain. Don't ask for safety.\nDon't expect anyone to mourn you long."},
                    {"type": "divider"},
                    {"type": "body", "text": "Masculinity isn't just an identity.\nIt's a contract.\nAnd the fine print says:\nYour life is worth less."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "candle flame dark memorial",
                "bg_style": "brightness(0.2) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "A man's life is not\na resource to be spent."},
                    {"type": "body", "text": "He is someone's son. Someone's father.\nSomeone's reason to come home.\nHis life has value beyond his utility."},
                    {"type": "cta_text", "text": "Share this if you believe men are more than their sacrifice.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Women and children first.\n\nNobody ever finishes the sentence: 'And men last. Or never.'\n\n97% of combat deaths in history. 93% of workplace fatalities. 80% of murder victims in India. 90% of the most dangerous jobs.\n\nMen don't do these things because they're brave. They do them because they were told they have to. Because their value is measured in what they sacrifice, not in who they are.\n\nA man's life is not a resource to be spent. He is not expendable. He is not replaceable.\n\nHe is someone's son. Someone's brother. Someone's reason to stay alive.\n\nShare this if you believe men are more than their sacrifice.\n\n#mensrise",
        "hashtags": "#disposableman #meneverywhere #mensrise #mensmentalhealth #malelives #expendable #workplacesafety #wardeaths #toxicmasculinity #mentalhealth"
    },
    {
        "id": "L-08",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "Nobody Believes Him",
        "music": "Thomas Newman — Any Other Name",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "broken mirror dark shattered glass",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "MEN EVERYWHERE — MALE DV VICTIMS",
                "content": [
                    {"type": "headline", "text": "He told someone.\nThey laughed."},
                    {"type": "divider"},
                    {"type": "body", "text": "When a man says 'she hits me,'\nthe world says:\n'What did you do to deserve it?'"}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "empty hospital corridor dark night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS NOBODY TALKS ABOUT",
                "content": [
                    {"type": "stat_block", "text": "1 in 3 domestic violence victims\nin India are men — NFHS-5"},
                    {"type": "stat_block", "text": "Men are half of DV victims in\nUSA, UK, Australia, and Canada"},
                    {"type": "stat_block", "text": "Less than 1% of DV shelters\nworldwide accept men"},
                    {"type": "stat_block", "text": "Men are 2x more likely to be arrested\nwhen they call police as the victim"},
                    {"type": "stat_block", "text": "India has zero domestic violence\nlaws protecting men"}
                ],
                "source": "Sources: NFHS-5, CDC NISVS, ManKind Initiative UK"
            },
            {
                "type": "body",
                "bg_keyword": "man sitting floor dark corner alone",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHAT HE FACES",
                "content": [
                    {"type": "body", "text": "She throws things. He cleans up.\nShe slaps him. He takes it.\nShe threatens to file a false case.\nHe stays silent."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because if he speaks up:\n— Police laugh at him\n— Family blames him\n— Society questions his manhood\n— The law sides with her by default"},
                    {"type": "body", "text": "His silence isn't strength.\nIt's survival."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "closed door dark hallway shadows",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE 498A REALITY",
                "content": [
                    {"type": "body", "text": "In India, Section 498A was created to protect women.\nBut the Supreme Court itself called its misuse\n'legal terrorism.'"},
                    {"type": "body", "text": "Thousands of men are arrested without investigation.\nFamilies destroyed. Careers ended. Lives lost to suicide."},
                    {"type": "divider"},
                    {"type": "body", "text": "Protecting women is essential.\nBut justice cannot be one-sided\nand still call itself justice."}
                ],
                "source": "Source: Supreme Court of India, Sushil Kumar Sharma v. Union of India"
            },
            {
                "type": "cta",
                "bg_keyword": "hand reaching out dark light crack",
                "bg_style": "brightness(0.2) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Abuse has no gender.\nVictims deserve support.\nAll victims."},
                    {"type": "body", "text": "If you know a man suffering in silence,\nbelieve him. That might be the first time anyone has."},
                    {"type": "cta_text", "text": "Share this. Break the silence.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He told someone. They laughed.\n\n1 in 3 DV victims in India are men. But India has zero laws protecting male DV victims. Zero shelters. Zero helplines.\n\nWhen a woman is abused, we rally. When a man is abused, we question his manhood.\n\nThe Supreme Court of India itself called the misuse of Section 498A 'legal terrorism.' Thousands of men have been falsely accused, arrested without investigation, driven to suicide.\n\nThis is not anti-woman. This is pro-justice.\n\nAbuse has no gender. Pain has no gender. If you know a man suffering in silence — believe him. That might be the first time anyone ever has.\n\n#mensrise",
        "hashtags": "#malevictims #domesticviolence #meneverywhere #mensrise #498a #justice #mensmentalhealth #breakthesilence #abuse #genderbias #india"
    },
    {
        "id": "L-09",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Provider Trap",
        "music": "Nils Frahm — Says",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man in suit walking alone dark city rain",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "MEN EVERYWHERE — IDENTITY",
                "content": [
                    {"type": "headline", "text": "His salary is his identity.\nHis job title is his worth.\nHis bank balance is his masculinity."},
                    {"type": "divider"},
                    {"type": "body", "text": "Take those away.\nWatch how fast the world erases him."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "wallet empty dark table",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "DEFINED BY EARNINGS",
                "content": [
                    {"type": "stat_block", "text": "70% of Indian women list 'earning capacity'\nas the #1 factor in choosing a partner"},
                    {"type": "stat_block", "text": "Unemployed men are 2-3x more likely\nto experience depression"},
                    {"type": "stat_block", "text": "Male suicide rates spike 78%\nduring recessions"},
                    {"type": "stat_block", "text": "90% of alimony in India\nis paid by men to women"}
                ],
                "source": "Sources: Pew Research India, WHO, NCRB, Family Court data"
            },
            {
                "type": "body",
                "bg_keyword": "clock ticking dark office empty",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE TRAP",
                "content": [
                    {"type": "body", "text": "Age 10: 'Study hard.'\nAge 20: 'Get a good job.'\nAge 25: 'How much do you earn?'\nAge 30: 'Can you afford a house?'\nAge 35: 'Can you provide for a family?'"},
                    {"type": "divider"},
                    {"type": "body", "text": "At no point does anyone ask:\n'Are you happy?'\n\nBecause a man's happiness\nwas never part of the equation."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man staring at laptop dark night exhausted",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHEN THE PROVIDER FAILS",
                "content": [
                    {"type": "body", "text": "When he loses his job:\n— His wife's family questions the marriage\n— His parents feel ashamed\n— His friends distance themselves\n— His children sense the tension\n— He blames himself for existing"},
                    {"type": "divider"},
                    {"type": "body", "text": "A man who cannot provide\nis treated like a man who has failed at life.\nNot at a job. At life."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise over mountains dark gold horizon",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "You are not your paycheck.\nYou are not your job title.\nYou are not your utility."},
                    {"type": "body", "text": "You are a human being.\nYour worth was decided the day you were born.\nNothing can reduce it."},
                    {"type": "cta_text", "text": "Save this for the day you need to hear it again.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "His salary is his identity.\nHis job title is his worth.\nHis bank balance is his masculinity.\n\nFrom the day he's born, a man is trained to provide. Study hard. Get a job. Earn more. Buy a house. Support the family.\n\nAt no point does anyone ask: 'But are you happy?'\n\nBecause a man's happiness was never part of the equation. He exists to earn. When he can't, he disappears — from respect, from relationships, from himself.\n\nMale suicide spikes 78% during economic recessions. Because for many men, losing a job doesn't mean losing income. It means losing identity.\n\nYou are not your paycheck. You never were.\n\n#mensrise",
        "hashtags": "#providertrap #meneverywhere #mensrise #mensmentalhealth #maledepression #identity #selfworth #burnout #earnings #indianmen"
    },
    {
        "id": "L-10",
        "series": "Men Everywhere",
        "series_code": "L",
        "title": "The Reckoning",
        "music": "Hans Zimmer — S.T.A.Y.",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "crowd of men silhouette dark powerful",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "MEN EVERYWHERE — THE RECKONING",
                "content": [
                    {"type": "headline", "text": "This is not a war\nagainst women."},
                    {"type": "divider"},
                    {"type": "body", "text": "This is a reckoning\nwith a world that forgot\nhalf its population is suffering."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "scales of justice dark moody",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHAT WE'RE NOT SAYING",
                "content": [
                    {"type": "body", "text": "We are NOT saying:\n— Women don't suffer\n— Men have it worse\n— Feminism is the enemy\n— Women should be blamed"},
                    {"type": "divider"},
                    {"type": "body", "text": "We ARE saying:\n— Men are also hurting\n— Pain is not a competition\n— Silence is killing us\n— We deserve to be heard too"}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "globe earth dark space view night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE FULL PICTURE",
                "content": [
                    {"type": "stat_block", "text": "Global male suicide: 3.5x rate"},
                    {"type": "stat_block", "text": "Workplace deaths: 93% men"},
                    {"type": "stat_block", "text": "Homeless: 70% men"},
                    {"type": "stat_block", "text": "Combat deaths: 97% men"},
                    {"type": "stat_block", "text": "Life expectancy gap: 5-7 years shorter"},
                    {"type": "stat_block", "text": "Men's mental health funding: < 25% of total"},
                    {"type": "divider"},
                    {"type": "body", "text": "If these numbers were reversed,\nit would be called an emergency."}
                ],
                "source": "Sources: WHO, ILO, CDC, UN"
            },
            {
                "type": "body",
                "bg_keyword": "campfire night dark warm glow men sitting",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE MANIFESTO",
                "content": [
                    {"type": "body", "text": "We believe:\n\n1. A man's pain is valid.\n2. Asking for help is strength.\n3. Fathers are essential, not optional.\n4. Mental health has no gender.\n5. Every man deserves to be heard.\n6. Silence should never be the only option.\n7. Brotherhood can save lives.\n8. Vulnerability is not weakness.\n9. Men and women rise together.\n10. It starts with one conversation."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise golden horizon dark silhouette man standing",
                "bg_style": "brightness(0.3) saturate(0.6)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "The reckoning isn't anger.\nIt's awareness."},
                    {"type": "body", "text": "We're not here to fight.\nWe're here to heal.\nAnd healing starts with being seen."},
                    {"type": "cta_text", "text": "This is @mensrise.in.\nWelcome to the brotherhood.\n\nFollow. Share. Speak up."}
                ],
                "source": ""
            }
        ],
        "caption": "This is not a war against women. This is not a competition of pain.\n\nThis is a reckoning.\n\nA reckoning with a world that told men to be strong, silent, and disposable. A world that measures a man by what he earns, not who he is. A world where men die younger, die alone, and die in silence.\n\nWe believe:\n— A man's pain is valid\n— Asking for help is strength\n— Fathers are essential\n— Mental health has no gender\n— Brotherhood can save lives\n\nThis isn't about blame. It's about balance. Men and women don't rise at each other's expense. They rise together.\n\nBut first, men have to be allowed to speak.\n\nWelcome to @mensrise.in. Welcome to the brotherhood.\n\n#mensrise",
        "hashtags": "#thereckoning #meneverywhere #mensrise #manifesto #mensmentalhealth #brotherhood #equality #mentalhealth #genderequality #speakup"
    },
    # =========================================================================
    # SERIES M: "The Numbers Don't Lie" — Pure data/statistics posts
    # =========================================================================
    {
        "id": "M-01",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Suicide Map",
        "music": "Max Richter — Sleep",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "world map dark red markers",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "Every 40 seconds,\na man takes his own life."},
                    {"type": "divider"},
                    {"type": "body", "text": "This is the map\nthey don't show on the news."}
                ],
                "source": "Source: World Health Organization"
            },
            {
                "type": "stat",
                "bg_keyword": "dark infographic background texture",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "MALE SUICIDE RATE — BY COUNTRY",
                "content": [
                    {"type": "stat_block", "text": "Russia: 48.3 per 100k men (5x women's rate)"},
                    {"type": "stat_block", "text": "India: 15.2 per 100k (1 man every 4 minutes)"},
                    {"type": "stat_block", "text": "USA: 22.8 per 100k (3.6x women's rate)"},
                    {"type": "stat_block", "text": "South Korea: 35.5 per 100k (2.6x women's rate)"},
                    {"type": "stat_block", "text": "Japan: 22.1 per 100k (2.3x women's rate)"},
                    {"type": "stat_block", "text": "UK: 16.9 per 100k (3x women's rate)"}
                ],
                "source": "Source: WHO Global Health Observatory, 2023"
            },
            {
                "type": "stat",
                "bg_keyword": "india map dark data points",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "INDIA — THE DETAILED PICTURE",
                "content": [
                    {"type": "stat_block", "text": "Total suicides in India (2022): 1,70,924"},
                    {"type": "stat_block", "text": "Male suicides: 1,18,979 (69.6%)"},
                    {"type": "stat_block", "text": "Daily wage earners: highest risk group"},
                    {"type": "stat_block", "text": "Top cause: Family problems (31.7%)"},
                    {"type": "stat_block", "text": "Second: Illness (18%)"},
                    {"type": "stat_block", "text": "Third: Marriage-related issues (5.5%)"}
                ],
                "source": "Source: NCRB 'Accidental Deaths & Suicides in India' Report, 2022"
            },
            {
                "type": "body",
                "bg_keyword": "clock ticking dark minimal",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHILE YOU READ THIS POST",
                "content": [
                    {"type": "body", "text": "It takes about 2 minutes\nto swipe through these 5 slides."},
                    {"type": "divider"},
                    {"type": "body", "text": "In those 2 minutes:\n— 3 men died by suicide globally\n— 1 of them was likely from India\n— None of them made the news\n— Most of them told nobody"},
                    {"type": "body", "text": "The numbers don't lie.\nBut we keep looking the other way."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "single candle dark room",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "If you or someone you know\nis struggling:"},
                    {"type": "body", "text": "Vandrevala Foundation: 1860-2662-345 (India)\nSuicide Prevention Helpline: 9152987821\niCall: 9152987821\n\nYou are not a statistic. You are not alone."},
                    {"type": "cta_text", "text": "Save this. Share this. It might save a life.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Every 40 seconds, a man dies by suicide.\n\nCountry by country:\n- Russia: 5x women's rate\n- USA: 3.6x\n- UK: 3x\n- India: A man every 4 minutes\n\nIn India alone, 1,18,979 men died by suicide in 2022. That's 326 men every single day.\n\nThe numbers don't lie. But we keep looking the other way.\n\nIf you or someone you know is struggling:\nVandrevala Foundation: 1860-2662-345\niCall: 9152987821\n\nSave this post. Share it. It might save a life.\n\n#mensrise",
        "hashtags": "#suicideprevention #thenumbersdontlie #mensrise #mensmentalhealth #malesuicide #india #mentalhealth #awareness #savelife #data"
    },
    {
        "id": "M-02",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Work Kills",
        "music": "Clint Mansell — Requiem For A Dream (piano)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "industrial factory dark smoke silhouette",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "93% of people who die\nat work are men."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody calls it a gender issue.\nBecause the dead gender is male."}
                ],
                "source": "Source: International Labour Organization"
            },
            {
                "type": "stat",
                "bg_keyword": "dark data background steel texture",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "GLOBAL WORKPLACE DEATH — MEN",
                "content": [
                    {"type": "stat_block", "text": "2.78 million workers die annually\nfrom work-related causes"},
                    {"type": "stat_block", "text": "2.58 million of those are men (93%)"},
                    {"type": "stat_block", "text": "India: 48,000+ workplace deaths/year\n(massive underreporting suspected)"},
                    {"type": "stat_block", "text": "Construction, mining, fishing, agriculture:\nThe deadliest jobs — all male-dominated"}
                ],
                "source": "Sources: ILO, National Safety Council, DGMS India"
            },
            {
                "type": "stat",
                "bg_keyword": "construction scaffolding dark dangerous height",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE DEADLIEST JOBS — ALL MEN",
                "content": [
                    {"type": "stat_block", "text": "Logging workers: 82.2 deaths per 100k (97% men)"},
                    {"type": "stat_block", "text": "Fishermen: 75.2 deaths per 100k (96% men)"},
                    {"type": "stat_block", "text": "Roofers: 47.4 deaths per 100k (98% men)"},
                    {"type": "stat_block", "text": "Truck drivers: 28.8 deaths per 100k (94% men)"},
                    {"type": "stat_block", "text": "Farmers: 24.7 deaths per 100k (95% men)"}
                ],
                "source": "Source: Bureau of Labor Statistics, 2022"
            },
            {
                "type": "body",
                "bg_keyword": "man welding sparks dark factory",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE CONVERSATION WE DON'T HAVE",
                "content": [
                    {"type": "body", "text": "When women are underrepresented in boardrooms,\nwe call it inequality."},
                    {"type": "body", "text": "When men are overrepresented in morgues,\nwe call it... nothing."},
                    {"type": "divider"},
                    {"type": "body", "text": "The gender pay gap is a headline.\nThe gender death gap is a footnote.\n\nBoth deserve attention.\nOnly one gets it."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "hard hat construction site dark dawn",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Every worker deserves\nto come home alive."},
                    {"type": "body", "text": "Behind every workplace death statistic\nis a family that waited for someone\nwho never came home."},
                    {"type": "cta_text", "text": "Share this for the men who build the world.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "93% of workplace deaths are men.\n\n2.58 million men die every year from work-related causes. In India, 48,000+ men die at work annually — and that's with massive underreporting.\n\nConstruction. Mining. Fishing. Farming. Trucking. The jobs that keep the world running are the jobs that kill men.\n\nThe gender pay gap makes headlines. The gender death gap doesn't even get a footnote.\n\nThis is not anti-women. This is pro-worker. Every person — man or woman — deserves to come home alive.\n\nBut when 93% of the dead are men, we need to at least have the conversation.\n\n#mensrise",
        "hashtags": "#workplacedeaths #thenumbersdontlie #mensrise #workersafety #genderdeathgap #occupationalhazard #mensmentalhealth #data #india #construction"
    },
    {
        "id": "M-03",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Education Gap",
        "music": "Yann Tiersen — Comptine d'un autre été",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty classroom dark moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "For the first time in history,\nboys are falling behind\nin education. Globally."},
                    {"type": "divider"},
                    {"type": "body", "text": "And nobody is asking why."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark chalkboard empty school",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "BOYS IN CRISIS — GLOBAL DATA",
                "content": [
                    {"type": "stat_block", "text": "Women now outnumber men in universities\nin 2 out of 3 countries worldwide"},
                    {"type": "stat_block", "text": "Boys are 50% more likely to fail\nall three core subjects (reading, math, science)"},
                    {"type": "stat_block", "text": "In the US, women earn 60% of bachelor's degrees"},
                    {"type": "stat_block", "text": "Boys are 2x more likely to be\ndiagnosed with learning disabilities"},
                    {"type": "stat_block", "text": "Male dropout rates are higher\nin every Indian state"}
                ],
                "source": "Sources: UNESCO, OECD PISA, Richard Reeves 'Of Boys and Men'"
            },
            {
                "type": "body",
                "bg_keyword": "boy studying alone dark lamp light",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHY BOYS ARE FALLING BEHIND",
                "content": [
                    {"type": "body", "text": "The education system was redesigned\naround skills where girls excel:\nsitting still, reading early, verbal tasks."},
                    {"type": "body", "text": "Boys develop these skills 1-2 years later.\nBut school starts at the same age."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's not that boys are dumber.\nIt's that the system wasn't built for how they learn.\nAnd instead of fixing the system,\nwe label boys as the problem."}
                ],
                "source": "Source: Neuroscience research on developmental differences"
            },
            {
                "type": "stat",
                "bg_keyword": "report card dark table lamp",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "INDIA — THE DROPOUT CRISIS",
                "content": [
                    {"type": "stat_block", "text": "Secondary school dropout rate (boys): 17.2%\nGirls: 12.3%"},
                    {"type": "stat_block", "text": "57% of college graduates in India\nare now women (up from 39% in 2000)"},
                    {"type": "stat_block", "text": "Government scholarships for girls: 42+ schemes\nFor boys specifically: 0"},
                    {"type": "divider"},
                    {"type": "body", "text": "Empowering girls was essential.\nBut abandoning boys wasn't the price\nwe agreed to pay."}
                ],
                "source": "Sources: UDISE+, AISHE Report 2022, Ministry of Education"
            },
            {
                "type": "cta",
                "bg_keyword": "library books dark warm light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Lifting girls up\nshould never mean\nleaving boys behind."},
                    {"type": "body", "text": "Education is not a zero-sum game.\nEvery child deserves support.\nRegardless of gender."},
                    {"type": "cta_text", "text": "Save this. The data matters.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "For the first time in history, boys are falling behind in education. Globally.\n\nWomen outnumber men in universities in 2 out of 3 countries. Boys are 50% more likely to fail core subjects. In India, boys drop out at higher rates in every state.\n\nIndia has 42+ government scholarship schemes specifically for girls. For boys? Zero.\n\nThis is not against girls' education. Girls' empowerment was essential and must continue. But education is not a zero-sum game.\n\nWhen boys fail, they become the unemployed men, the angry men, the lost men that society then blames for being failures.\n\nEvery child deserves investment. The data is clear.\n\n#mensrise",
        "hashtags": "#educationgap #thenumbersdontlie #mensrise #boyseducation #genderequality #dropout #india #education #data #boysincrisis"
    },
    {
        "id": "M-04",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Sentencing Gap",
        "music": "Hans Zimmer — A Dark Knight",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "courtroom dark empty gavel",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "Same crime.\nDifferent sentence.\n63% longer."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because of race.\nNot because of class.\nBecause of gender."}
                ],
                "source": "Source: University of Michigan Law School, Starr (2015)"
            },
            {
                "type": "stat",
                "bg_keyword": "prison bars dark shadows",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "THE SENTENCING GAP — DATA",
                "content": [
                    {"type": "stat_block", "text": "Men receive 63% longer sentences\nthan women for the same crime"},
                    {"type": "stat_block", "text": "Women are 2x more likely\nto avoid prison entirely"},
                    {"type": "stat_block", "text": "Men are 95% of the prison\npopulation in India (4.8 lakh)"},
                    {"type": "stat_block", "text": "Death penalty: 99% of executed\nprisoners worldwide are men"}
                ],
                "source": "Sources: Starr 2015, NCRB Prison Statistics India, Cornell Law"
            },
            {
                "type": "comparison",
                "bg_keyword": "split screen courtroom dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "SAME CRIME, DIFFERENT JUSTICE",
                "content": [
                    {"type": "body", "text": "Teacher sexually abuses student:"},
                    {"type": "comparison_left", "text": "MALE TEACHER:\nAvg sentence: 6-15 years\nMedia headline: 'Predator'\nPublic reaction: Destroy him"},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "FEMALE TEACHER:\nAvg sentence: 1-3 years (or probation)\nMedia headline: 'Had affair with'\nPublic reaction: 'Lucky kid'"},
                    {"type": "body", "text": "The crime is the same.\nThe punishment never is."}
                ],
                "source": "Source: Sentencing research data, media analysis"
            },
            {
                "type": "body",
                "bg_keyword": "scales of justice tilted dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE INDIAN LEGAL REALITY",
                "content": [
                    {"type": "body", "text": "In India, several laws only apply to men:\n— Rape laws (Section 375): only men can be rapists\n— Adultery law (before 2018): only men were punished\n— DV Act: only women can file complaints\n— 498A: only men can be arrested"},
                    {"type": "divider"},
                    {"type": "body", "text": "Equal before the law.\nExcept when the law itself is unequal."}
                ],
                "source": "Source: Indian Penal Code, Protection of Women from DV Act"
            },
            {
                "type": "cta",
                "bg_keyword": "blindfolded justice statue dark",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Justice should be blind.\nNot blind to one gender's suffering."},
                    {"type": "body", "text": "We don't want less justice for women.\nWe want equal justice for all.\nThat's not radical. That's the definition."},
                    {"type": "cta_text", "text": "Share this. The data speaks for itself.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Same crime. Different sentence. 63% longer — if you're a man.\n\nThis isn't opinion. It's data from the University of Michigan. Men receive 63% longer sentences than women for the same crime. Women are twice as likely to avoid prison entirely.\n\nIn India, the law itself is gendered:\n- Only men can be rapists (Section 375)\n- Only men can be arrested under 498A\n- Only women can file DV complaints\n\nWe don't want less justice for women. We want equal justice for everyone.\n\nThat's not radical. That's the literal definition of justice.\n\n#mensrise",
        "hashtags": "#sentencinggap #thenumbersdontlie #mensrise #justice #genderbias #law #indianlaw #equality #data #legalreform"
    },
    {
        "id": "M-05",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Custody Divide",
        "music": "Explosions In The Sky — Your Hand In Mine",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty childs room dark toys scattered",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "He raised them.\nHe loved them.\nHe lost them.\nIn court."},
                    {"type": "divider"},
                    {"type": "body", "text": "Fathers don't lose custody battles.\nThey never had a fair chance to begin with."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "family court dark corridor empty",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "THE CUSTODY DATA",
                "content": [
                    {"type": "stat_block", "text": "India: Mothers get custody in 96% of cases"},
                    {"type": "stat_block", "text": "USA: Fathers get primary custody in only 17.5% of cases"},
                    {"type": "stat_block", "text": "UK: Only 10% of children live with\ntheir father after separation"},
                    {"type": "stat_block", "text": "India's Guardians & Wards Act\nhas a 'tender years doctrine' —\nmothers get automatic preference for children under 5"}
                ],
                "source": "Sources: Indian Family Court data, US Census Bureau, ONS UK"
            },
            {
                "type": "body",
                "bg_keyword": "man sitting outside courtroom dark waiting",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "A FATHER'S COURT EXPERIENCE",
                "content": [
                    {"type": "body", "text": "He hires a lawyer he can barely afford.\nShe gets legal aid for free.\nHe proves he's a good father.\nThe court says 'mothers are natural caregivers.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "He gets visitation rights:\n2 weekends a month.\n4 hours per visit.\nSupervised.\n\nFor his own children."},
                    {"type": "body", "text": "He pays 30-50% of his salary as maintenance.\nAnd still has to beg to see his kids on Diwali."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "broken family photo dark cracked",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE COST OF LOSING YOUR CHILDREN",
                "content": [
                    {"type": "stat_block", "text": "Fathers who lose custody:\n3x higher depression rates"},
                    {"type": "stat_block", "text": "9x higher suicide risk\nin the year following custody loss"},
                    {"type": "stat_block", "text": "Children without fathers:\n— 5x more likely to live in poverty\n— 2x more likely to drop out of school\n— 4x more likely to face behavioral issues"},
                    {"type": "divider"},
                    {"type": "body", "text": "Taking a father from a child\nhurts the father.\nBut it devastates the child."}
                ],
                "source": "Sources: American Journal of Psychiatry, CDC Fatherhood Initiative"
            },
            {
                "type": "cta",
                "bg_keyword": "father and child silhouette dark golden hour",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Children don't need\na 'primary' parent.\nThey need both."},
                    {"type": "body", "text": "Shared parenting isn't a father's demand.\nIt's a child's right."},
                    {"type": "cta_text", "text": "Tag a father who is fighting for his kids.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "96% of custody cases in India go to mothers.\n\nNot because fathers are bad parents. But because the law assumes mothers are better by default.\n\nA father who loses custody faces:\n- 3x higher depression\n- 9x higher suicide risk in the first year\n- Seeing his children 4 hours, twice a month. Supervised.\n\nAnd the children? Kids without fathers are 5x more likely to live in poverty, 2x more likely to drop out of school.\n\nTaking a father from a child hurts the father. But it devastates the child.\n\nShared parenting isn't a demand. It's a child's right.\n\n#mensrise",
        "hashtags": "#custodydivide #thenumbersdontlie #mensrise #fathersrights #sharedparenting #custody #indianlaw #divorce #children #data"
    },
    {
        "id": "M-06",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Homelessness Crisis",
        "music": "Sigur Rós — Valtari",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "homeless man sleeping street dark night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "70% of homeless people\nare men."},
                    {"type": "divider"},
                    {"type": "body", "text": "When a woman is homeless,\nit's a tragedy.\nWhen a man is homeless,\nit's 'his fault.'"}
                ],
                "source": "Source: UN-Habitat, Census data"
            },
            {
                "type": "stat",
                "bg_keyword": "dark city underpass night abandoned",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "HOMELESSNESS — THE GENDERED DATA",
                "content": [
                    {"type": "stat_block", "text": "India: 1.77 million homeless (Census 2011)\nActual estimate: 3+ million (78% men)"},
                    {"type": "stat_block", "text": "USA: 580,000+ homeless\n70% are men"},
                    {"type": "stat_block", "text": "UK: 87% of rough sleepers are men"},
                    {"type": "stat_block", "text": "Homeless shelters for women: thousands\nFor men: a fraction of that\nFor men with children: almost zero"}
                ],
                "source": "Sources: Census of India, HUD USA, CHAIN UK"
            },
            {
                "type": "body",
                "bg_keyword": "man sitting on curb night dark city",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW MEN BECOME HOMELESS",
                "content": [
                    {"type": "body", "text": "Lost his job. Then his home.\nDivorce. Lost everything.\nMental health crisis. No one noticed.\nAddiction. No rehab he could afford.\nAged out of foster care. No safety net."},
                    {"type": "divider"},
                    {"type": "body", "text": "Women have shelters, programs, priority housing.\nMen have benches."},
                    {"type": "body", "text": "Not because women don't deserve help.\nBut because men are expected to help themselves."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "urban poverty dark alley night india",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE INDIAN REALITY",
                "content": [
                    {"type": "stat_block", "text": "Mumbai: estimated 57,000 homeless — 80% men"},
                    {"type": "stat_block", "text": "Delhi: 46,000+ homeless in winter\nGovernment shelters: capacity for 17,000"},
                    {"type": "stat_block", "text": "Homeless men die 30 years earlier\nthan the average population"},
                    {"type": "stat_block", "text": "Average lifespan of a homeless man\nin India: 47 years"}
                ],
                "source": "Sources: IGSSS, Delhi Urban Shelter Improvement Board, Census"
            },
            {
                "type": "cta",
                "bg_keyword": "hand offering help dark warm light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "A man without a home\nis not a man without worth."},
                    {"type": "body", "text": "He is someone's son. Someone's classmate.\nSomeone who once had a life like yours.\nOne bad year is all it takes."},
                    {"type": "cta_text", "text": "Share this. Change the conversation.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "70% of homeless people worldwide are men.\n\nIn India, 78% of the homeless are men. In the UK, 87%. Average lifespan of a homeless man in India: 47 years.\n\nWhen a woman is homeless, we ask 'What happened to her?' When a man is homeless, we ask 'What did he do wrong?'\n\nHomelessness isn't a choice. It's one bad year. One lost job. One divorce. One mental health crisis without support.\n\nAnd while women have shelters, priority housing, and dedicated programs, men have the pavement.\n\nNot because women don't deserve help. Because society decided men don't.\n\n#mensrise",
        "hashtags": "#homelessness #thenumbersdontlie #mensrise #homeless #mensissues #india #data #poverty #mensmentalhealth #awareness"
    },
    {
        "id": "M-07",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Health Gap",
        "music": "Jóhann Jóhannsson — The Theory of Everything",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "hospital corridor dark empty night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "Men die\n5-7 years earlier\nthan women.\nEverywhere."},
                    {"type": "divider"},
                    {"type": "body", "text": "And the world treats it\nlike a biological inevitability.\nNot a crisis."}
                ],
                "source": "Source: WHO Global Health Observatory"
            },
            {
                "type": "stat",
                "bg_keyword": "heartbeat monitor dark flatline",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "THE HEALTH GAP — HARD DATA",
                "content": [
                    {"type": "stat_block", "text": "Global life expectancy:\nWomen: 75.6 years | Men: 70.8 years"},
                    {"type": "stat_block", "text": "India:\nWomen: 72.2 years | Men: 69.4 years"},
                    {"type": "stat_block", "text": "Men are 2x more likely to die\nfrom heart disease"},
                    {"type": "stat_block", "text": "Men are diagnosed with cancer\nat 20% higher rates"},
                    {"type": "stat_block", "text": "Men are 50% less likely to visit\na doctor for a routine checkup"}
                ],
                "source": "Sources: WHO, Lancet, ICMR India"
            },
            {
                "type": "body",
                "bg_keyword": "doctor office empty dark chair",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHY MEN DIE EARLIER",
                "content": [
                    {"type": "body", "text": "It's not just biology. It's behavior shaped by culture:"},
                    {"type": "body", "text": "— Men are taught to ignore pain\n— 'It's nothing, I'll be fine'\n— By the time he sees a doctor,\n   the cancer is Stage 3\n— He works through chest pain\n— He drinks instead of talking\n— He smokes because 'it helps with stress'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Toxic masculinity isn't just an attitude.\nIt's a death sentence."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "medical chart dark x-ray scan",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "HEALTHCARE SPENDING — THE BIAS",
                "content": [
                    {"type": "stat_block", "text": "Government spending on men's health programs:\n1/4 of what's spent on women's health"},
                    {"type": "stat_block", "text": "National Commission for Women: exists\nNational Commission for Men: does not exist"},
                    {"type": "stat_block", "text": "Men's health awareness months: nearly invisible\nWomen's health awareness: global campaigns, ribbons, marathons"},
                    {"type": "divider"},
                    {"type": "body", "text": "Men die earlier.\nAnd get less funding to prevent it."}
                ],
                "source": "Source: WHO, National Health Mission India"
            },
            {
                "type": "cta",
                "bg_keyword": "stethoscope dark table warm light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Taking care of yourself\nis not weakness.\nIt's the most masculine thing\nyou can do."},
                    {"type": "body", "text": "Get that checkup. Talk about that pain.\nYour family needs you alive, not tough."},
                    {"type": "cta_text", "text": "Save this. Send it to a man who avoids doctors.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Men die 5-7 years earlier than women. Everywhere on earth.\n\nThis isn't just biology. It's culture.\n\nMen are taught to ignore pain. 'It's nothing, I'll be fine.' By the time he sees a doctor, the diagnosis is terminal. He works through chest pain. He drinks instead of talking.\n\nGovernment spending on men's health: a fraction of women's health funding. India has a National Commission for Women. There is no National Commission for Men.\n\nTaking care of yourself isn't weakness. Your family doesn't need you tough. They need you alive.\n\nGet that checkup. Today.\n\n#mensrise",
        "hashtags": "#healthgap #thenumbersdontlie #mensrise #menshealth #lifeexpectancy #mentalhealth #data #healthcare #india #checkup"
    },
    {
        "id": "M-08",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Addiction Epidemic",
        "music": "Radiohead — Exit Music (For A Film) (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "whiskey glass dark bar empty",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "Men are 2-3x more likely\nto become addicted.\nTo anything."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because they're weaker.\nBecause addiction is the only therapy\nsociety allows them."}
                ],
                "source": "Source: WHO, NIDA"
            },
            {
                "type": "stat",
                "bg_keyword": "dark data background smoke texture",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "ADDICTION — THE GENDER DATA",
                "content": [
                    {"type": "stat_block", "text": "Alcohol dependence: Men 3x more likely than women"},
                    {"type": "stat_block", "text": "Drug abuse: Men 2.5x more likely"},
                    {"type": "stat_block", "text": "India: 14.6% of men use alcohol\nvs 1.6% of women (NFHS-5)"},
                    {"type": "stat_block", "text": "75% of all drug-related deaths\nworldwide are men"},
                    {"type": "stat_block", "text": "India: 3.1 crore people affected\nby alcohol use disorders — 90%+ men"}
                ],
                "source": "Sources: WHO, NFHS-5, AIIMS Magnitude of Substance Abuse study"
            },
            {
                "type": "body",
                "bg_keyword": "man drinking alone dark room night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PATTERN",
                "content": [
                    {"type": "body", "text": "He's stressed? Drink.\nHe's lonely? Drink.\nHe's heartbroken? Drink.\nHe can't sleep? Drink.\nHe lost his job? Drink."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody taught him to say 'I'm hurting.'\nSo he found something\nthat numbs the hurting instead."},
                    {"type": "body", "text": "Addiction isn't a character flaw.\nIt's untreated pain\nwith a price tag."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "rehab center dark hallway",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE TREATMENT GAP",
                "content": [
                    {"type": "body", "text": "Only 1 in 5 men with substance use disorders\nwill ever seek treatment."},
                    {"type": "body", "text": "Because:\n— 'It's not that bad'\n— 'I can stop anytime'\n— 'Real men handle it'\n— 'My family will be ashamed'\n— 'I can't afford rehab'"},
                    {"type": "divider"},
                    {"type": "body", "text": "The stigma around male addiction\nis literally killing men.\nShame is not a treatment plan."}
                ],
                "source": "Source: UNODC World Drug Report"
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise through window recovery hope",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Asking for help\nwith addiction\nis not giving up.\nIt's fighting back."},
                    {"type": "body", "text": "NIMHANS Helpline: 080-46110007\nDrug De-addiction: 1800-11-0031 (toll-free)\n\nRecovery is possible. You're not too far gone."},
                    {"type": "cta_text", "text": "Share this. Someone in your circle needs it.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Men are 2-3x more likely to become addicted. To alcohol. To drugs. To anything that numbs the pain.\n\n90%+ of people with alcohol use disorders in India are men. 75% of all drug-related deaths worldwide are men.\n\nBut only 1 in 5 will ever seek treatment. Because the shame of admitting you need help is worse than the addiction itself.\n\nAddiction is not a character flaw. It's untreated pain. And men were never given another way to deal with pain.\n\nNIMHANS Helpline: 080-46110007\nDrug De-addiction: 1800-11-0031 (toll-free)\n\nRecovery is possible. Share this with someone who needs to hear it.\n\n#mensrise",
        "hashtags": "#addiction #thenumbersdontlie #mensrise #recovery #alcohol #mentalhealth #mensmentalhealth #india #data #sobriety"
    },
    {
        "id": "M-09",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Draft",
        "music": "Hans Zimmer — Dunkirk (Supermarine)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "military boots dark ground war",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "In 2024,\nonly men are forced\nto fight wars."},
                    {"type": "divider"},
                    {"type": "body", "text": "Equality stops\nat the trenches."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "military conscription lineup dark",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "CONSCRIPTION — THE DATA",
                "content": [
                    {"type": "stat_block", "text": "Countries with male-only conscription: 60+\nIncluding: South Korea, Israel, Russia, Turkey, Egypt, Ukraine"},
                    {"type": "stat_block", "text": "Countries with gender-neutral conscription: 9\n(Norway, Sweden, Netherlands, etc.)"},
                    {"type": "stat_block", "text": "In the Ukraine conflict:\nMen aged 18-60 were banned from leaving the country.\nWomen and children could leave."},
                    {"type": "stat_block", "text": "97% of all combat deaths\nin recorded history: men"}
                ],
                "source": "Sources: CIA World Factbook, UN, historical military records"
            },
            {
                "type": "body",
                "bg_keyword": "soldier looking at horizon dark battlefield",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE UKRAINE EXAMPLE",
                "content": [
                    {"type": "body", "text": "February 2022. Russia invades Ukraine.\nThe government orders:\n\nAll men aged 18-60\nmust stay and fight.\nWomen and children may evacuate."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody debated whether this was sexist.\nNobody asked if men consented.\nNobody questioned whether a 20-year-old boy\nshould be forced to die for a decision\nhe didn't make."},
                    {"type": "body", "text": "Because male lives are the currency of war."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "war memorial names dark stone rain",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE QUESTION NOBODY ASKS",
                "content": [
                    {"type": "body", "text": "If we believe in gender equality:"},
                    {"type": "body", "text": "Why is it only men who are forced to fight?\nWhy is it only men who must register for the draft?\nWhy is it only men whose bodies are\nconsidered state property in wartime?"},
                    {"type": "divider"},
                    {"type": "body", "text": "Either conscription is wrong for everyone.\nOr it applies to everyone.\nThere is no third option\nthat qualifies as equality."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "peace dove dark sky military cemetery",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Peace is the only draft\nthat treats all genders equally."},
                    {"type": "body", "text": "Until then, we owe it to every man\nwho was forced to fight\nto at least acknowledge the unfairness."},
                    {"type": "cta_text", "text": "Share this. The conversation matters.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "60+ countries have male-only conscription. 97% of all combat deaths in history are men.\n\nWhen Ukraine was invaded, all men aged 18-60 were banned from leaving. Women and children could evacuate.\n\nNobody called it sexist. Nobody asked if the men consented.\n\nIf we believe in equality, we need to ask: Why are men's bodies still considered state property in wartime?\n\nEither conscription is wrong for everyone, or it applies to everyone. There is no third option that qualifies as equality.\n\nPeace is the only draft that treats all genders the same.\n\n#mensrise",
        "hashtags": "#thedraft #thenumbersdontlie #mensrise #conscription #war #equality #ukraine #genderequality #military #data"
    },
    {
        "id": "M-10",
        "series": "The Numbers Don't Lie",
        "series_code": "M",
        "title": "The Invisible Majority",
        "music": "Ludovico Einaudi — Nuvole Bianche",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "crime scene tape dark night city",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS DON'T LIE",
                "content": [
                    {"type": "headline", "text": "Men are the majority\nof violent crime victims."},
                    {"type": "divider"},
                    {"type": "body", "text": "But when we talk about violence,\nwe only talk about one gender."}
                ],
                "source": "Source: UNODC Global Study on Homicide"
            },
            {
                "type": "stat",
                "bg_keyword": "dark urban street night alley",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "VICTIMS OF VIOLENCE — THE DATA",
                "content": [
                    {"type": "stat_block", "text": "78.7% of murder victims globally are male\n(UNODC)"},
                    {"type": "stat_block", "text": "India: 67% of murder victims are men (NCRB)"},
                    {"type": "stat_block", "text": "Men are 2x more likely to be victims\nof aggravated assault"},
                    {"type": "stat_block", "text": "Men are 3x more likely to be\nvictims of robbery with violence"},
                    {"type": "stat_block", "text": "Male victims of violence receive\nfar less media coverage than female victims"}
                ],
                "source": "Sources: UNODC 2023, NCRB India 2022, FBI UCR"
            },
            {
                "type": "body",
                "bg_keyword": "newspaper headlines dark desk",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE NARRATIVE GAP",
                "content": [
                    {"type": "body", "text": "When a woman is attacked:\nHeadlines. Outrage. Marches. Hashtags.\nNew laws. Prime time debates."},
                    {"type": "divider"},
                    {"type": "body", "text": "When a man is attacked:\nPage 7. Two paragraphs.\n'A man was found dead...'\nNo name. No outrage. No marches."},
                    {"type": "body", "text": "Both victims deserved justice.\nOnly one got attention."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "vigil candles dark night memorial",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHY IT MATTERS",
                "content": [
                    {"type": "body", "text": "When we ignore male victims:\n— We don't fund their protection\n— We don't build shelters for them\n— We don't create helplines for them\n— We teach boys that their pain doesn't matter\n— We create men who don't report crimes"},
                    {"type": "divider"},
                    {"type": "body", "text": "A society that ignores half its victims\nis a society that has chosen\nwho deserves to be safe."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "light breaking through dark clouds",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Every victim matters.\nEvery life matters.\nRegardless of gender."},
                    {"type": "body", "text": "Caring about male victims\ndoesn't mean caring less about female victims.\nIt means caring about all victims."},
                    {"type": "cta_text", "text": "Share this. The invisible deserve to be seen.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "78.7% of murder victims globally are men. In India, 67%.\n\nMen are 2x more likely to be victims of assault. 3x more likely to be robbed with violence.\n\nBut when we talk about violence, we only talk about women as victims. When a woman is attacked, it's headlines. When a man is attacked, it's page 7.\n\nThis isn't about competing for sympathy. It's about the fact that when we ignore male victims, we stop funding their protection, we stop building resources, and we teach boys that their pain doesn't count.\n\nEvery victim matters. Regardless of gender.\n\n#mensrise",
        "hashtags": "#invisiblemajority #thenumbersdontlie #mensrise #violencevictims #mensmentalhealth #data #crime #awareness #genderequality #india"
    },
    # =========================================================================
    # SERIES N: "Letters Never Sent" — Emotional first-person letters
    # =========================================================================
    {
        "id": "N-01",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Dad",
        "music": "Ludovico Einaudi — Una Mattina",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "old photograph faded dark table",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Dad,"},
                    {"type": "divider"},
                    {"type": "body", "text": "You never said 'I love you.'\nBut I watched you wake up at 5 AM\nfor 30 years.\nI think that was your way of saying it."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father silhouette doorway dark morning",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "DEAR DAD",
                "content": [
                    {"type": "body", "text": "I remember the things you didn't say.\n\nYou didn't say you were tired.\nYou didn't say work was hard.\nYou didn't say the loan kept you awake.\nYou didn't say you were scared."},
                    {"type": "divider"},
                    {"type": "body", "text": "You just came home.\nWashed your face.\nAsked about my homework.\nAnd went to bed early\nso you could do it all again."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "two chairs empty dark room evening",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT I WISH I'D SAID",
                "content": [
                    {"type": "body", "text": "I wish I'd told you\nthat I noticed.\n\nThe extra shift before Diwali.\nThe shirt you wore for 10 years\nso I could have new shoes.\nThe way you stood outside the principal's office\nlike the building itself owed me respect."},
                    {"type": "divider"},
                    {"type": "body", "text": "I thought you were cold.\nNow I know you were carrying\nthe weight of a world\nyou never wanted me to see."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old man hands working dark close up",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE TRUTH",
                "content": [
                    {"type": "body", "text": "You taught me everything\nexcept how to tell you\nI loved you back."},
                    {"type": "body", "text": "Because you never taught yourself.\nYour father never taught you.\nAnd his father never taught him."},
                    {"type": "divider"},
                    {"type": "body", "text": "Generations of men\nloving their families in silence.\nDying with full hearts\nand empty words."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise window curtain warm golden light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Dad,\nI love you.\nI should have said it sooner."},
                    {"type": "body", "text": "And to every man reading this:\nCall your father.\nSay what he never could.\nBreak the cycle with three words."},
                    {"type": "cta_text", "text": "Tag your dad. Or save this for him.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Dad,\n\nYou never said 'I love you.' But you woke up at 5 AM for 30 years. You wore the same shirt so I could have new shoes. You stood outside the principal's office like the building owed me respect.\n\nI thought you were cold. Now I know you were carrying a world you never wanted me to see.\n\nYou taught me everything except how to say 'I love you.' Because your father never taught you. And his father never taught him.\n\nGenerations of men loving their families in silence.\n\nIf your father is still here — call him. Say what he never could. Break the cycle with three words.\n\nDear Dad, I love you.\n\n#mensrise",
        "hashtags": "#deardad #lettersneversent #mensrise #father #fatherson #indiandad #emotions #love #mensmentalhealth #family"
    },
    {
        "id": "N-02",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Younger Me",
        "music": "Ólafur Arnalds — Saman",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "school playground empty dark evening",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Younger Me,"},
                    {"type": "divider"},
                    {"type": "body", "text": "I'm sorry I made you believe\nthat crying was the worst thing\na boy could do."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "boy sitting alone dark staircase",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY TOLD YOU",
                "content": [
                    {"type": "body", "text": "They told you:\n\n'Boys don't cry.'\n'Be a man.'\n'Toughen up.'\n'Don't be a girl.'\n'Your father never cried.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "And you listened.\nYou buried every tear so deep\nthat by 25, you couldn't find them\neven when you wanted to."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "mirror reflection dark moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT I WISH I'D KNOWN",
                "content": [
                    {"type": "body", "text": "I wish someone had told you:\n\nThe strongest men are the ones who feel.\nLoneliness is not a personal failure.\nYou don't have to earn love.\nYour grades are not your identity.\nThe boys who bullied you were hurting too."},
                    {"type": "divider"},
                    {"type": "body", "text": "And that girl who rejected you?\nShe didn't reject you.\nShe rejected the version of you\nthat you were performing for the world."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old diary journal dark pen",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE APOLOGY",
                "content": [
                    {"type": "body", "text": "I'm sorry I let them harden you\nbefore you were ready.\n\nI'm sorry I chose anger\nwhen sadness was the honest answer.\n\nI'm sorry I made you think\nvulnerability was a door\nthat only opened to pain."},
                    {"type": "divider"},
                    {"type": "body", "text": "It also opens to love.\nI just didn't know that yet."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise over school field golden light dark",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Younger Me,\nYou survived.\nAnd that's enough."},
                    {"type": "body", "text": "To every man still carrying\nthe weight of the boy he used to be:\nYou can put it down now."},
                    {"type": "cta_text", "text": "Save this for the days it gets heavy.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Younger Me,\n\nI'm sorry I made you believe crying was the worst thing a boy could do.\n\nThey told you to toughen up. Be a man. Don't be a girl. And you listened. You buried every tear so deep that by 25, you couldn't find them even when you wanted to.\n\nI wish someone had told you: The strongest men are the ones who feel. Your grades are not your identity. You don't have to earn love.\n\nI'm sorry I chose anger when sadness was the honest answer. I'm sorry I made you think vulnerability only opens to pain.\n\nIt also opens to love. I just didn't know that yet.\n\nDear Younger Me — you survived. And that's enough.\n\n#mensrise",
        "hashtags": "#dearyoungerme #lettersneversent #mensrise #innerchild #healing #mensmentalhealth #vulnerability #growth #emotions #boys"
    },
    {
        "id": "N-03",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Best Friend",
        "music": "Explosions In The Sky — Your Hand In Mine",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "two empty chairs dark night rooftop",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Best Friend,"},
                    {"type": "divider"},
                    {"type": "body", "text": "We didn't have a fight.\nWe didn't have a falling out.\nWe just... stopped."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old group photo friends faded dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "REMEMBER WHEN",
                "content": [
                    {"type": "body", "text": "Remember when we could talk for hours\nabout nothing?\n\nBunking class. Late night chai.\nSharing earphones on the bus.\nPlanning futures we thought were guaranteed."},
                    {"type": "divider"},
                    {"type": "body", "text": "Now I see your stories on Instagram\nand you see mine.\nThat's the depth of it.\nDouble-tap friendships."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone screen contacts dark night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHAT HAPPENED",
                "content": [
                    {"type": "body", "text": "You got a job in Bangalore.\nI moved to Pune.\nYou got married.\nI got busy.\nWe said 'let's catch up soon'\n47 times.\nAnd meant it every single time."},
                    {"type": "divider"},
                    {"type": "body", "text": "But 'soon' is where\nmale friendships go to die.\nQuietly. Without a funeral."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty bar two seats dark night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT I NEVER SAID",
                "content": [
                    {"type": "body", "text": "I never told you\nthat your friendship was the only thing\nthat got me through college.\n\nThat when my parents fought,\nyour house was my safe place.\n\nThat when I was at my lowest,\nyour stupid jokes\nwere the only medicine that worked."},
                    {"type": "divider"},
                    {"type": "body", "text": "Men don't say these things.\nSo we lose the people\nwho mattered most."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise road two paths dark golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Best Friend,\nI miss you.\nThat's all.\nI just miss you."},
                    {"type": "body", "text": "If someone's face came to mind\nwhile reading this — text them right now.\nNot tomorrow. Now."},
                    {"type": "cta_text", "text": "Tag your best friend.\nOr send this instead of the words you can't find.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Best Friend,\n\nWe didn't have a fight. We didn't have a falling out. We just... stopped.\n\nYou moved. I moved. You got married. I got busy. We said 'let's catch up soon' 47 times. And meant it every time.\n\nBut I never told you: Your friendship got me through college. Your house was my safe place when my parents fought. Your stupid jokes were the only medicine that worked.\n\nMen don't say these things. So we lose the people who mattered most.\n\nIf someone's face came to mind — text them. Right now. Not tomorrow.\n\nDear Best Friend, I miss you.\n\n#mensrise",
        "hashtags": "#dearbestfriend #lettersneversent #mensrise #malefriendship #brotherhood #missyou #connection #mensmentalhealth #friends #nostalgia"
    },
    {
        "id": "N-04",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear India",
        "music": "A.R. Rahman — Jai Ho (slowed instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "india flag dark wind night",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear India,"},
                    {"type": "divider"},
                    {"type": "body", "text": "You gave me everything.\nMy language. My food. My roots.\nBut you also gave me\nthe pressure to be someone\nI never wanted to be."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "indian city street dark night lights",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT YOU TAUGHT ME",
                "content": [
                    {"type": "body", "text": "You taught me that respect comes from:\n— An IIT/IIM degree\n— A 6-figure salary (in dollars, not rupees)\n— A fair-skinned bride\n— A house before 30\n— A son to carry the name"},
                    {"type": "divider"},
                    {"type": "body", "text": "You never taught me that respect\ncould come from simply being a good human.\nBecause in your eyes,\ngood was never enough.\nOnly 'best' counted."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "crowded indian train dark evening rush",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE CONTRADICTION",
                "content": [
                    {"type": "body", "text": "You worship gods who cry.\nBut shame boys who do the same.\n\nYou celebrate 'family values.'\nBut break families over dowry and caste.\n\nYou call yourself 'Mother India.'\nBut your sons are dying by suicide\nat the rate of 1 every 4 minutes."},
                    {"type": "divider"},
                    {"type": "body", "text": "I love you, India.\nBut loving you hurts."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old indian house dark lamp night",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT I NEED FROM YOU",
                "content": [
                    {"type": "body", "text": "I need you to let me fail\nwithout calling me a failure.\n\nLet me cry without calling me weak.\nLet me choose my own path\nwithout calling me selfish.\nLet me love who I love\nwithout calling it dishonor."},
                    {"type": "divider"},
                    {"type": "body", "text": "I don't want to leave you.\nI just want you to make room\nfor the man I actually am."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "indian sunrise golden light dark silhouette",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear India,\nI'm not leaving you.\nI'm asking you to grow with me."},
                    {"type": "body", "text": "Because the country I love\nshould love me back.\nNot for what I achieve.\nBut for who I am."},
                    {"type": "cta_text", "text": "Share this if India shaped you\nand pressured you in equal measure.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear India,\n\nYou gave me my language, my food, my roots. But you also gave me the pressure to be someone I never wanted to be.\n\nYou taught me respect comes from degrees, salaries, and surnames. You never taught me it could come from just being good.\n\nYou worship gods who cry but shame boys who do the same. You celebrate family values but break families over dowry. You call yourself Mother India — but your sons die by suicide every 4 minutes.\n\nI love you. But loving you hurts.\n\nI don't want to leave. I want you to make room for the man I actually am.\n\nDear India — grow with me.\n\n#mensrise",
        "hashtags": "#dearindia #lettersneversent #mensrise #india #indianmen #culture #pressure #identity #mensmentalhealth #motherindia"
    },
    {
        "id": "N-05",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Future Son",
        "music": "Nils Frahm — Says",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "baby crib dark warm light room",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Future Son,"},
                    {"type": "divider"},
                    {"type": "body", "text": "I don't know your name yet.\nBut I already know\nthe kind of father\nI refuse to be."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty room dark window moonlight",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "MY PROMISES",
                "content": [
                    {"type": "body", "text": "I promise:\n\nI will tell you I love you. Out loud. Every day.\nI will not hit you and call it discipline.\nI will not shame you and call it toughening up.\nI will not ignore your tears\nand call it making you a man."},
                    {"type": "divider"},
                    {"type": "body", "text": "I will be the father\nI needed but never had."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father teaching child dark warm room",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT I'LL TEACH YOU",
                "content": [
                    {"type": "body", "text": "I'll teach you:\n\nThat crying is not weakness.\nThat asking for help is not failure.\nThat your worth isn't your marks.\nThat a real man is kind, not loud.\nThat love is not earned through achievements."},
                    {"type": "divider"},
                    {"type": "body", "text": "I'll teach you everything\nthe world forgot to teach me."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "chain breaking dark powerful",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BREAKING THE CYCLE",
                "content": [
                    {"type": "body", "text": "My grandfather hit my father.\nMy father hit me.\nBut I'm the wall where the cycle stops."},
                    {"type": "body", "text": "I will not pass down the silence.\nI will not pass down the anger.\nI will not pass down the belief\nthat love must always hurt."},
                    {"type": "divider"},
                    {"type": "body", "text": "Some inheritances\nare not worth keeping."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise nursery room golden light peaceful",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Future Son,\nThe cycle breaks with me.\nYou will grow up different.\nI promise."},
                    {"type": "body", "text": "To every man who swore he'd be\na different kind of father:\nThat decision alone changes everything."},
                    {"type": "cta_text", "text": "Save this as a reminder of who you want to be.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Future Son,\n\nI don't know your name yet. But I already know the kind of father I refuse to be.\n\nI will tell you I love you. Every day. Out loud.\nI will not hit you and call it discipline.\nI will not shame you and call it toughening up.\n\nMy grandfather hit my father. My father hit me. But I'm the wall where the cycle stops.\n\nSome inheritances are not worth keeping.\n\nTo every man who has sworn to be a different kind of father — that decision alone changes everything.\n\nThe cycle breaks with you.\n\n#mensrise",
        "hashtags": "#dearfutureson #lettersneversent #mensrise #breakingcycles #fatherhood #parenting #healing #generationaltrauma #mensmentalhealth #change"
    },
    {
        "id": "N-06",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Ex",
        "music": "Bon Iver — Skinny Love (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty bed dark night city window",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Ex,"},
                    {"type": "divider"},
                    {"type": "body", "text": "I wrote this 11 times.\nDeleted it 10.\nThis is the version\nwhere I finally tell the truth."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "rain on window dark night blur",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT I NEVER SAID",
                "content": [
                    {"type": "body", "text": "When you left,\neveryone asked if I was okay.\nI said yes.\nBecause that's what men say."},
                    {"type": "divider"},
                    {"type": "body", "text": "The truth?\nI forgot how to eat for a week.\nI drove past your street at 1 AM\njust to feel something familiar.\nI kept your playlist on repeat\nuntil the songs lost their meaning."},
                    {"type": "body", "text": "But I told the boys 'I'm chill.'\nBecause heartbroken men\naren't allowed to be heartbroken."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone dark screen unsent message",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE THINGS I OWE YOU",
                "content": [
                    {"type": "body", "text": "I owe you an apology\nfor every time I shut down\ninstead of showing up.\n\nFor choosing silence over honesty.\nFor making you feel crazy\nwhen you just wanted me to feel."},
                    {"type": "divider"},
                    {"type": "body", "text": "I wasn't cold.\nI was scared.\nAnd nobody teaches boys\nthe difference."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "two coffee cups one empty dark table",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE HONEST PART",
                "content": [
                    {"type": "body", "text": "I don't want you back.\nI want the version of me\nthat existed before I learned\nto build walls instead of bridges."},
                    {"type": "divider"},
                    {"type": "body", "text": "You deserved someone\nwho could say 'I'm hurting'\ninstead of 'I'm fine.'\n\nI hope you found him.\nI hope I become him."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "open road dark dawn first light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Ex,\nThank you for teaching me\nthat I had walls.\nNow I'm learning\nhow to take them down."},
                    {"type": "body", "text": "To every man who bottled up his heartbreak:\nIt's okay to hurt. It's okay to grieve.\nHeartbreak is not a weakness. It's proof you loved."},
                    {"type": "cta_text", "text": "Share this with someone going through it.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Ex,\n\nWhen you left, everyone asked if I was okay. I said yes. Because that's what men say.\n\nThe truth: I forgot how to eat. I drove past your street at 1 AM. I kept your playlist on repeat until the songs lost meaning. But I told the boys 'I'm chill.' Because heartbroken men aren't allowed to be heartbroken.\n\nI owe you an apology for every time I shut down instead of showing up. I wasn't cold. I was scared. Nobody teaches boys the difference.\n\nI don't want you back. I want the version of me that can say 'I'm hurting' instead of 'I'm fine.'\n\nHeartbreak is not weakness. It's proof you loved.\n\n#mensrise",
        "hashtags": "#dearex #lettersneversent #mensrise #heartbreak #breakup #mensmentalhealth #vulnerability #healing #love #movingon"
    },
    {
        "id": "N-07",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Boss",
        "music": "Radiohead — How To Disappear Completely (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "office building dark night lights on",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Boss,"},
                    {"type": "divider"},
                    {"type": "body", "text": "This is the email I wrote at 11 PM\nand deleted at 11:01 PM.\nBecause EMIs don't care about dignity."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "laptop screen dark office late night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT I WANTED TO SAY",
                "content": [
                    {"type": "body", "text": "I wanted to tell you:\n\nThe '10-minute task' took 4 hours.\nThe 'quick call' ruined my Sunday.\n'We're like a family here'\nmeans I can't say no.\nAnd 'hustle culture'\nis just a prettier word for exploitation."},
                    {"type": "divider"},
                    {"type": "body", "text": "But I smiled in the meeting.\nBecause men don't complain about work.\nWe just burn out quietly."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty cubicle dark office night monitor glow",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE COST",
                "content": [
                    {"type": "body", "text": "I gave you:\n— My 20s\n— My weekends\n— My health\n— My sleep\n— My relationship (she got tired of waiting)"},
                    {"type": "divider"},
                    {"type": "body", "text": "You gave me:\nAn 'Employee of the Quarter' mug.\nAnd a 4% raise\nthat didn't beat inflation."},
                    {"type": "body", "text": "My loyalty was a one-way street.\nYours was a quarterly review."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "exit sign dark hallway office",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE WAKE-UP CALL",
                "content": [
                    {"type": "body", "text": "Last month, a colleague was hospitalized.\nAnxiety attack at his desk.\n26 years old.\n\nYour response: 'Who can cover his work?'"},
                    {"type": "divider"},
                    {"type": "body", "text": "That was the moment I realized:\nI'm not an employee.\nI'm a unit of output.\nAnd when I break down,\nyou'll just find another unit."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man leaving office building dark night street",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Boss,\nI'm not quitting yet.\nBut I'm done pretending\nthis is what life is for."},
                    {"type": "body", "text": "To every man drowning in corporate culture:\nYour job is what you do. Not who you are.\nNo promotion is worth your mental health."},
                    {"type": "cta_text", "text": "Save this. Read it before your next 11 PM email.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Boss,\n\nThis is the email I wrote at 11 PM and deleted at 11:01 PM. Because EMIs don't care about dignity.\n\nI gave you my 20s. My weekends. My health. My relationship. You gave me an Employee of the Quarter mug and a 4% raise that didn't beat inflation.\n\nLast month, a colleague was hospitalized — anxiety attack at 26. Your response: 'Who can cover his work?'\n\nThat's when I realized: I'm not an employee. I'm a unit of output.\n\nTo every man drowning in corporate culture: Your job is what you do. Not who you are.\n\nNo promotion is worth your mental health.\n\n#mensrise",
        "hashtags": "#dearboss #lettersneversent #mensrise #burnout #corporatelife #hustleculture #mentalhealth #quitting #worklifebalance #indianworkforce"
    },
    {
        "id": "N-08",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Society",
        "music": "Hans Zimmer — Time (reversed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "crowd faces dark shadows anonymous",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Society,"},
                    {"type": "divider"},
                    {"type": "body", "text": "You told me to 'man up.'\nSo I did.\nNow I don't know\nhow to be human."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "puppet strings dark theatrical",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "YOUR INSTRUCTIONS",
                "content": [
                    {"type": "body", "text": "Your rules for being a man:\n\n1. Don't cry\n2. Provide for everyone\n3. Protect without needing protection\n4. Be strong but not aggressive\n5. Be emotional but not too emotional\n6. Be successful but humble\n7. Be sensitive but not weak\n8. Lead but don't be dominating"},
                    {"type": "divider"},
                    {"type": "body", "text": "You gave us contradictions\nand called it masculinity."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man screaming silent dark void",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHAT 'MAN UP' COSTS",
                "content": [
                    {"type": "body", "text": "'Man up' costs:\n\n— 3.5x higher suicide rate\n— 5-7 years off his life\n— 93% of workplace deaths\n— Friendships he can't maintain\n— Emotions he can't name\n— A therapist he'll never see"},
                    {"type": "divider"},
                    {"type": "body", "text": "'Man up' is the most dangerous\nphrase in the English language.\nBecause it sounds like encouragement\nbut functions like a death sentence."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "broken mask dark floor pieces",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT I WANT INSTEAD",
                "content": [
                    {"type": "body", "text": "I don't want to 'man up.'\nI want to 'human up.'\n\nI want to feel without apology.\nHurt without judgment.\nHeal without permission.\nLove without performance."},
                    {"type": "divider"},
                    {"type": "body", "text": "I don't want a softer masculinity.\nI want an honest one.\nWhere strength includes\nthe strength to say 'I'm not okay.'"}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man facing horizon dark dawn powerful",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Society,\nStop telling us to man up.\nStart letting us be human."},
                    {"type": "body", "text": "The next time someone says 'man up' to a boy,\nremember: you're not building strength.\nYou're building silence."},
                    {"type": "cta_text", "text": "Share this. Change the language.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Society,\n\nYou told me to 'man up.' So I did. Now I don't know how to be human.\n\nYour rules: Don't cry. Provide. Protect. Be strong but not aggressive. Emotional but not too emotional. Sensitive but not weak.\n\nYou gave us contradictions and called it masculinity.\n\n'Man up' costs us: 3.5x suicide rate. 5-7 years off our lives. 93% of workplace deaths. Emotions we can't name. A therapist we'll never see.\n\nI don't want to 'man up.' I want to 'human up.'\n\nStop telling us to man up. Start letting us be human.\n\n#mensrise",
        "hashtags": "#dearsociety #lettersneversent #mensrise #manup #toxicmasculinity #mensmentalhealth #masculinity #emotions #change #humanup"
    },
    {
        "id": "N-09",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Mother",
        "music": "Yiruma — River Flows In You",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "kitchen light dark house warm glow",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Maa,"},
                    {"type": "divider"},
                    {"type": "body", "text": "You'll never know\nthe weight I carry for you.\nBecause the whole point\nis that you never find out."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "mother cooking dark warm light kitchen indian",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT YOU DON'T KNOW",
                "content": [
                    {"type": "body", "text": "You don't know that:\n\nI took the job I hate\nbecause it pays enough for your medicines.\n\nI skipped meals for a month\nso I could send more money home.\n\nI told you 'everything is great here'\nwhile eating Maggi for the 5th night in a row."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because your son being happy\nis the only happiness you want.\nSo I lie. To protect your only wish."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone call dark room night emotional",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PHONE CALLS",
                "content": [
                    {"type": "body", "text": "Every phone call is a performance.\n\n'Haan Maa, kha liya.'\n(I haven't eaten since morning.)\n\n'Haan Maa, theek hoon.'\n(I cried in the bathroom today.)\n\n'Haan Maa, paisa aa jayega.'\n(I don't know how I'll pay rent.)"},
                    {"type": "divider"},
                    {"type": "body", "text": "The greatest acting in India\nisn't in Bollywood.\nIt's in the phone calls\nindian sons make to their mothers."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old saree folded dark warm light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT I WANT TO SAY",
                "content": [
                    {"type": "body", "text": "I want to say:\n\nI'm tired, Maa.\nNot of you. Never of you.\nOf the world that expects me\nto be your hero\nwhen I can barely save myself."},
                    {"type": "divider"},
                    {"type": "body", "text": "But I won't say it.\nBecause the one thing\nheavier than the weight I carry\nis the thought of putting it\non your shoulders."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "mother and son silhouette dark golden light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Maa,\nI carry this weight\nbecause you carried me first.\nThat's the least I can do."},
                    {"type": "body", "text": "To every son silently carrying\nthe weight of his mother's world:\nShe's proud of you.\nEven on the days you're not proud of yourself."},
                    {"type": "cta_text", "text": "Send this to your mother.\nOr save it for a day you need strength.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Maa,\n\nYou'll never know the weight I carry for you. Because the whole point is that you never find out.\n\nI took the job I hate because it pays for your medicines. I skipped meals to send more money home. I told you 'everything is great' while eating Maggi for the 5th night in a row.\n\nEvery phone call is a performance. 'Haan Maa, theek hoon.' The greatest acting in India isn't in Bollywood. It's in the phone calls Indian sons make to their mothers.\n\nI'm tired, Maa. Not of you. Never of you. Of the world that expects me to be your hero when I can barely save myself.\n\nBut I carry this weight because you carried me first.\n\n#mensrise",
        "hashtags": "#dearmother #lettersneversent #mensrise #maa #indianson #mothers #sacrifice #mensmentalhealth #family #love #india"
    },
    {
        "id": "N-10",
        "series": "Letters Never Sent",
        "series_code": "N",
        "title": "Dear Me",
        "music": "Max Richter — On The Nature Of Daylight",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "mirror dark room single light reflection",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LETTERS NEVER SENT",
                "content": [
                    {"type": "headline", "text": "Dear Me,"},
                    {"type": "divider"},
                    {"type": "body", "text": "I owe you the biggest apology\nof all.\n\nBecause nobody was harder on you\nthan I was."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "journal open dark pen handwriting",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE ACCUSATIONS",
                "content": [
                    {"type": "body", "text": "I called you:\n\nNot smart enough.\nNot successful enough.\nNot good-looking enough.\nNot brave enough.\nNot man enough."},
                    {"type": "divider"},
                    {"type": "body", "text": "I held you to standards\nthat I would never impose\non anyone I loved.\n\nExcept you.\nBecause hating yourself\nfelt safer than hoping."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man looking at stars dark night rooftop",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE FORGIVENESS",
                "content": [
                    {"type": "body", "text": "I forgive you for:\n\nThe times you stayed silent when you should have spoken.\nThe relationships you sabotaged because you felt unworthy.\nThe dreams you abandoned because someone laughed.\nThe years you wasted trying to be someone else."},
                    {"type": "divider"},
                    {"type": "body", "text": "You were doing the best you could\nwith the tools you were given.\nAnd the tools were terrible."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "sunrise through curtains dark room waking",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "THE PROMISE",
                "content": [
                    {"type": "body", "text": "From today:\n\nI will stop punishing you\nfor not being perfect.\nI will stop comparing your Chapter 3\nto someone else's Chapter 20.\nI will protect your peace\nthe way I protect everyone else's."},
                    {"type": "divider"},
                    {"type": "body", "text": "You deserve the love\nyou keep giving away to others."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man smiling gentle dark warm portrait",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Dear Me,\nI'm sorry.\nI forgive you.\nWe're going to be okay."},
                    {"type": "body", "text": "Self-forgiveness is the hardest letter to write.\nBut it's the most important one to send."},
                    {"type": "cta_text", "text": "Save this. Read it on the hard days.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Dear Me,\n\nI owe you the biggest apology of all. Nobody was harder on you than I was.\n\nI called you not smart enough, not successful enough, not man enough. I held you to standards I would never impose on anyone I loved.\n\nToday I forgive you. For the silence. The sabotaged relationships. The abandoned dreams. The years spent trying to be someone else.\n\nYou were doing the best you could with the tools you were given. And the tools were terrible.\n\nFrom today, I will stop punishing you for not being perfect. You deserve the love you keep giving away to others.\n\nDear Me — I'm sorry. I forgive you. We're going to be okay.\n\n#mensrise",
        "hashtags": "#dearme #lettersneversent #mensrise #selfforgiveness #selfcompassion #healing #mensmentalhealth #growth #innerpeace #loveyourself"
    },
    # =========================================================================
    # SERIES O: "What They Don't Teach You" — Life truths/advice
    # =========================================================================
    {
        "id": "O-01",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Money",
        "music": "Hans Zimmer — Interstellar Main Theme",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "wallet cash dark table moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Your salary\nis not your worth."},
                    {"type": "divider"},
                    {"type": "body", "text": "But they'll make you feel\nlike it is.\nEvery single day."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "indian wedding expensive dark lights",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MONEY SCRIPT",
                "content": [
                    {"type": "body", "text": "The first question at every family gathering:\n'Kitna kamate ho?'\n(How much do you earn?)\n\nNot: 'Are you happy?'\nNot: 'Are you learning?'\nNot: 'Are you healthy?'"},
                    {"type": "divider"},
                    {"type": "body", "text": "In India, a man's CTC\nis his character certificate.\nHis package is his personality.\nHis bank balance is his backbone."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man counting money dark worried",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT NOBODY TELLS YOU",
                "content": [
                    {"type": "body", "text": "Nobody tells you:\n\n— The raise won't fix the emptiness\n— The car won't fix the loneliness\n— The flat won't fix the anxiety\n— The promotion won't make your father proud\n   (nothing will, and that's his problem, not yours)"},
                    {"type": "divider"},
                    {"type": "body", "text": "Money solves money problems.\nIt doesn't solve identity problems.\nAnd most men have identity problems\ndressed up as money problems."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "simple room dark peaceful minimal",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE REAL MATH",
                "content": [
                    {"type": "body", "text": "A man earning 5 LPA who sleeps well,\nloves his work, and has time for his people\nis wealthier than\n\na man earning 50 LPA who hasn't had\na genuine conversation in 3 months,\ntakes pills to sleep,\nand can't remember the last time he laughed."},
                    {"type": "divider"},
                    {"type": "body", "text": "Wealth is time.\nWealth is peace.\nWealth is presence.\nSalary is just one column in the spreadsheet."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise simple road village golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Make money.\nBut don't let money make you."},
                    {"type": "body", "text": "Your worth was decided before\nyour first paycheck.\nDon't let a number redefine it."},
                    {"type": "cta_text", "text": "Save this for the next time\nsomeone reduces you to your CTC.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Your salary is not your worth.\n\nThe first question at every Indian gathering: 'Kitna kamate ho?' Not 'Are you happy?' Not 'Are you healthy?'\n\nNobody tells you: The raise won't fix the emptiness. The car won't fix the loneliness. Money solves money problems. Not identity problems.\n\nA man earning 5 LPA who sleeps well, loves his work, and has his people is wealthier than a man earning 50 LPA who takes pills to sleep and can't remember his last real conversation.\n\nWealth is time. Wealth is peace. Salary is just one column.\n\nMake money. But don't let money make you.\n\n#mensrise",
        "hashtags": "#aboutmoney #whattheydontteachyou #mensrise #salary #ctc #indianmen #money #selfworth #mentalhealth #success"
    },
    {
        "id": "O-02",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Loneliness",
        "music": "Ólafur Arnalds — Near Light",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty apartment city lights window dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Loneliness hits hardest\nin your late 20s."},
                    {"type": "divider"},
                    {"type": "body", "text": "And nobody warns you\nbecause everyone assumes\nadults can handle being alone."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man eating alone dark table night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW IT CREEPS IN",
                "content": [
                    {"type": "body", "text": "At 22, you have a squad.\nAt 24, one gets married.\nAt 26, another moves cities.\nAt 27, the group chat is just forwards.\nAt 28, you realize Saturday night\nis you, a screen, and silence."},
                    {"type": "divider"},
                    {"type": "body", "text": "It doesn't crash into your life.\nIt tiptoes in.\nAnd by the time you notice,\nit's been sitting there for years."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "crowded street man alone dark faces blur",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE LONELY PARADOX",
                "content": [
                    {"type": "body", "text": "You can be lonely in a meeting of 20.\nLonely at a wedding of 500.\nLonely in a city of 20 million."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because loneliness isn't about\nhow many people are around you.\nIt's about how many of them\nactually know you.\n\nThe real you.\nNot the 'I'm fine' you."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone contacts list dark screen glow",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT ACTUALLY HELPS",
                "content": [
                    {"type": "body", "text": "What doesn't help:\n— Scrolling at 2 AM\n— Dating apps (loneliness is not horniness)\n— Throwing yourself into work\n— Pretending you don't need people"},
                    {"type": "divider"},
                    {"type": "body", "text": "What helps:\n— One honest conversation per week\n— Saying 'I've been struggling' to one person\n— Joining something (gym, class, group)\n— Being the friend you wish you had\n— Accepting that needing people is human, not weak"}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "two people talking dark warm cafe light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Loneliness is not a life sentence.\nIt's a signal.\nThat something needs to change."},
                    {"type": "body", "text": "You don't need 50 friends.\nYou need 1 real one.\nStart there."},
                    {"type": "cta_text", "text": "Send this to someone who might be feeling alone tonight.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Nobody warns you that loneliness hits hardest in your late 20s.\n\nAt 22, you have a squad. By 28, Saturday night is you, a screen, and silence. It doesn't crash in. It tiptoes. And by the time you notice, it's been sitting there for years.\n\nLoneliness isn't about how many people are around you. It's about how many actually know you. The real you.\n\nWhat helps: One honest conversation a week. Saying 'I've been struggling' to one person. Being the friend you wish you had.\n\nYou don't need 50 friends. You need 1 real one. Start there.\n\n#mensrise",
        "hashtags": "#aboutloneliness #whattheydontteachyou #mensrise #loneliness #late20s #mensmentalhealth #connection #friendship #alone #healing"
    },
    {
        "id": "O-03",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Friendships",
        "music": "Explosions In The Sky — First Breath After Coma",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty table four chairs dark night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Most of your friendships\nwon't survive your 20s."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because someone did something wrong.\nBut because nobody did anything at all."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old college photos dark faded wall",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SLOW FADE",
                "content": [
                    {"type": "body", "text": "It starts with:\n'Bhai, let's meet this weekend.'\n'Yeah, for sure.'\n\nThen it becomes:\n'Next weekend pakka.'\n'Definitely.'\n\nThen it becomes:\n'Happy birthday bro.'\n'Thanks bro.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "That's it. That's how\na 10-year friendship dies.\nNot with a bang. With a forwarded meme."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "crossroads dark night two paths",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHY IT HAPPENS TO MEN",
                "content": [
                    {"type": "body", "text": "Women maintain friendships through talking.\nMen maintain friendships through doing things together.\n\nWhen life gets busy and the 'doing'\nstops — cricket, chai, drives —\nthe friendship has nowhere to live."},
                    {"type": "divider"},
                    {"type": "body", "text": "Men are never taught\nhow to maintain a friendship\nwith just words.\nSo when actions stop,\neverything stops."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man texting dark phone glow room",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT ACTUALLY WORKS",
                "content": [
                    {"type": "body", "text": "The friendships that survive:\n\n— One call a month (not a text, a call)\n— Showing up when it matters (funeral > birthday)\n— Saying 'I miss hanging out' without feeling weird\n— Making plans and actually keeping them\n— Being honest when asked 'how are you?'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Friendship after 25 is a choice.\nIt takes effort. Like anything worth having."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "two friends walking dark golden sunset",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Don't wait until the funeral\nto tell someone they mattered."},
                    {"type": "body", "text": "Text that person. Right now.\nSay: 'Haven't talked in a while. You good?'\nThat's all it takes to restart."},
                    {"type": "cta_text", "text": "Tag a friend you've been meaning to call.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Most of your friendships won't survive your 20s.\n\nNot because anyone did something wrong. But because nobody did anything at all.\n\n'Bhai, let's meet this weekend.' 'Yeah, for sure.' Repeat for 3 years. Then it becomes 'Happy birthday bro.' 'Thanks bro.' That's how a 10-year friendship dies.\n\nMen maintain friendships through activities. When the activities stop, the friendship has nowhere to live. We were never taught to maintain connections with just words.\n\nFriendship after 25 is a choice. Make the call. Keep the plan. Show up.\n\nDon't wait until the funeral to tell someone they mattered.\n\n#mensrise",
        "hashtags": "#aboutfriendships #whattheydontteachyou #mensrise #malefriendship #friendship #growing #20s #connection #brotherhood #realtalk"
    },
    {
        "id": "O-04",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Marriage",
        "music": "Nils Frahm — Ambre",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "wedding band dark table alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Marriage is not\na finish line."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's the start of a race\nnobody trained you for."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "indian wedding mandap dark empty",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE EXPECTATION",
                "content": [
                    {"type": "body", "text": "Indian society's marriage timeline for men:\n\n— 25: 'Beta, start looking'\n— 27: 'Sharma ji ka beta is already married'\n— 28: 'Rishtas are coming, just meet them'\n— 30: 'Kuch toh problem hoga' (Something must be wrong)\n— 32: 'Ab toh ho jao settle' (Just settle down)"},
                    {"type": "divider"},
                    {"type": "body", "text": "As if marriage is a checkbox.\nNot a partnership that determines\nthe next 50 years of your life."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "couple sitting apart dark bench night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT NOBODY SAYS AT THE WEDDING",
                "content": [
                    {"type": "body", "text": "They don't tell you:\n\n— You will feel lonely even with someone beside you\n— Love is not enough; you need compatibility\n— Fights are not failure; silence is\n— Your in-laws are part of the deal\n— You will lose parts of yourself\n   and need to fight to get them back"},
                    {"type": "divider"},
                    {"type": "body", "text": "The wedding is one day.\nThe marriage is every day after.\nAnd every day is a choice."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "two people holding hands dark intimate",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE TRUTH ABOUT MARRIAGE",
                "content": [
                    {"type": "body", "text": "A good marriage:\n— Doesn't complete you (you should already be whole)\n— Doesn't fix loneliness (it can amplify it)\n— Requires therapy-level communication\n— Means choosing the same person on bad days\n— Is the hardest and most rewarding work you'll do"},
                    {"type": "divider"},
                    {"type": "body", "text": "Marry because you want to grow with someone.\nNot because society said it's time.\nTiming is personal. Not cultural."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "old couple walking dark golden light path",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Better to marry the right person at 40\nthan the wrong person at 27\nbecause aunties were asking."},
                    {"type": "body", "text": "Take your time.\nThis is the most important decision of your life.\nDon't outsource it to society."},
                    {"type": "cta_text", "text": "Save this. Share it with a friend facing rishta pressure.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Marriage is not a finish line. It's the start of a race nobody trained you for.\n\n25: 'Beta, start looking.' 27: 'Sharma ji ka beta is married.' 30: 'Something must be wrong with you.'\n\nAs if marriage is a checkbox. Not a partnership that defines the next 50 years.\n\nWhat they don't say at the wedding: You will feel lonely even with someone beside you. Love is not enough — you need compatibility. Your marriage requires therapy-level communication.\n\nBetter to marry the right person at 40 than the wrong person at 27 because aunties were asking.\n\nTake your time. This decision is yours.\n\n#mensrise",
        "hashtags": "#aboutmarriage #whattheydontteachyou #mensrise #marriage #rishta #indianmen #relationships #dating #pressure #realtalk"
    },
    {
        "id": "O-05",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Your Parents",
        "music": "Yiruma — Kiss The Rain",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "old photo frame dark shelf dust",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Your parents are\nfiguring it out too."},
                    {"type": "divider"},
                    {"type": "body", "text": "They didn't have a manual.\nThey just had love.\nAnd sometimes that wasn't enough.\nBut it was everything they had."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "parents aging dark warm home light",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE REALIZATION",
                "content": [
                    {"type": "body", "text": "Somewhere between 23 and 28,\nyou look at your parents and realize:\n\nThey were the same age as you\nwhen they had you.\nThey were just as scared.\nJust as confused.\nJust as unprepared."},
                    {"type": "divider"},
                    {"type": "body", "text": "The people you thought had all the answers\nwere making it up as they went.\nJust like you are now."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father watching tv dark old room",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY COULDN'T GIVE",
                "content": [
                    {"type": "body", "text": "Your father couldn't give you emotional intelligence\nbecause his father never gave it to him.\n\nYour mother couldn't teach you boundaries\nbecause hers were violated by culture.\n\nThey gave you what they had.\nNot what you needed.\nThere's a difference.\nAnd recognizing it is not betrayal."},
                    {"type": "divider"},
                    {"type": "body", "text": "You can love your parents\nand still acknowledge\nthey got some things wrong.\nBoth can be true."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old hands wrinkled dark close up warm",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT YOU CAN DO NOW",
                "content": [
                    {"type": "body", "text": "You can:\n— Forgive them without excusing the damage\n— Set boundaries without cutting them off\n— Love them without becoming them\n— Honor their sacrifice without sacrificing yourself\n— Be the parent to yourself they couldn't be"},
                    {"type": "divider"},
                    {"type": "body", "text": "Healing doesn't require their permission.\nOr their understanding.\nIt only requires yours."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "parent and child walking dark warm light behind",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "They did their best.\nYour job is to do better.\nNot out of anger.\nOut of love."},
                    {"type": "body", "text": "Call them today.\nNot to fix everything.\nJust to hear their voice."},
                    {"type": "cta_text", "text": "Save this for the days\nyou're angry at who raised you.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Your parents are figuring it out too.\n\nSomewhere between 23 and 28, you realize: they were your age when they had you. Just as scared. Just as confused. The people you thought had all the answers were making it up.\n\nYour father couldn't give you emotional intelligence because his father never gave it to him. They gave you what they had. Not what you needed. There's a difference.\n\nYou can love them and still acknowledge they got things wrong. Both can be true.\n\nThey did their best. Your job is to do better. Not out of anger. Out of love.\n\n#mensrise",
        "hashtags": "#aboutparents #whattheydontteachyou #mensrise #parents #family #healing #generationaltrauma #indianfamily #love #growth"
    },
    {
        "id": "O-06",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Ambition",
        "music": "Brian Eno — An Ending (Ascent)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "mountain peak dark clouds moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Not everyone needs to\nchange the world."},
                    {"type": "divider"},
                    {"type": "body", "text": "Sometimes the most ambitious thing\nyou can do is build a quiet life\nthat doesn't need to be posted."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "hustle culture neon sign dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE HUSTLE LIE",
                "content": [
                    {"type": "body", "text": "Instagram says: Grind 24/7.\nLinkedIn says: Always be building.\nYouTube says: Passive income by 25.\nFamily says: Be the best."},
                    {"type": "divider"},
                    {"type": "body", "text": "And you sit there thinking:\nWhat if I just want a stable job,\na small home, people I love,\nand time to breathe?\n\nIs that failure?\nOr is that the whole point?"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "simple workshop tools dark warm light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "REDEFINING AMBITION",
                "content": [
                    {"type": "body", "text": "What if ambition looked like:\n\n— Being present for your kid's school play\n— Sleeping 8 hours without guilt\n— Having friendships that last decades\n— Doing work you don't dread\n— Knowing yourself deeply\n— Needing less, not earning more"},
                    {"type": "divider"},
                    {"type": "body", "text": "The world rewards visible ambition.\nBut the best lives are often invisible.\nBuilt quietly. Enjoyed privately."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sitting garden dark evening peaceful",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PERMISSION",
                "content": [
                    {"type": "body", "text": "You have permission to:\n\n— Not start a startup\n— Not become a CEO\n— Not hustle through your 20s\n— Not sacrifice everything for a title\n— Not have your life figured out\n— Just... live."},
                    {"type": "divider"},
                    {"type": "body", "text": "Average is not a dirty word.\nMost people are average.\nAnd most average people,\nif they stop comparing,\nare actually happy."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunset simple field dark golden peaceful",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "The bravest ambition\nmight be choosing peace\nin a world addicted to chaos."},
                    {"type": "body", "text": "You don't owe the world your burnout.\nYou owe yourself a life worth waking up to."},
                    {"type": "cta_text", "text": "Save this for the next time\nLinkedIn makes you feel behind.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Not everyone needs to change the world.\n\nInstagram says grind. LinkedIn says hustle. YouTube says passive income by 25.\n\nWhat if you just want a stable job, a small home, people you love, and time to breathe? Is that failure? Or is that the whole point?\n\nAmbition can be: being present for your kid. Sleeping 8 hours without guilt. Friendships that last decades. Needing less, not earning more.\n\nAverage is not a dirty word. The bravest ambition might be choosing peace in a world addicted to chaos.\n\n#mensrise",
        "hashtags": "#aboutambition #whattheydontteachyou #mensrise #hustle #ambition #peace #slow #mentalhealth #success #redefine"
    },
    {
        "id": "O-07",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Failure",
        "music": "Ludovico Einaudi — Divenire",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "shattered glass dark floor spotlight",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Failure is not\nthe opposite of success."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's the tuition you pay\nbefore success lets you in."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "exam hall empty dark chairs",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE INDIAN FAILURE STORY",
                "content": [
                    {"type": "body", "text": "In India, failure means:\n\nFailed JEE = life over.\nFailed in business = family shame.\nLost a job = 'What will people say?'\nRelationship didn't work = 'Something wrong with him.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "We live in a culture\nwhere one failure erases\n100 successes.\nWhere 'log kya kahenge'\nis more powerful than any dream."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phoenix rising dark flames artistic",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT FAILURE ACTUALLY TEACHES",
                "content": [
                    {"type": "body", "text": "Every failure taught you something\nsuccess never could:\n\n— Who stays when things fall apart\n— What you actually want (not what you were told to want)\n— That you can survive the thing you feared most\n— That the 'worst case scenario' is rarely fatal\n— That starting over is not starting from zero"},
                    {"type": "divider"},
                    {"type": "body", "text": "The scar is not the story.\nThe healing is."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark inspirational minimal background",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "FAILURES YOU KNOW",
                "content": [
                    {"type": "stat_block", "text": "Dhirubhai Ambani: Failed as a gas station attendant\nbefore building Reliance"},
                    {"type": "stat_block", "text": "APJ Abdul Kalam: Failed to become a fighter pilot\nbefore becoming a Missile Man and President"},
                    {"type": "stat_block", "text": "Amitabh Bachchan: Went bankrupt in 1999\nbefore becoming the biggest star again through KBC"},
                    {"type": "stat_block", "text": "Every success story is a failure story\nthat didn't quit."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "road ahead dark dawn light breaking",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "You are not your failure.\nYou are what you do\nafter the failure."},
                    {"type": "body", "text": "The world will remember your comeback.\nNot your fall.\nGet up. One more time."},
                    {"type": "cta_text", "text": "Save this for the bad days.\nThey will come. And they will pass.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Failure is not the opposite of success. It's the tuition.\n\nIn India, one failure erases 100 successes. Failed JEE = life over. Lost a job = family shame. 'Log kya kahenge' is more powerful than any dream.\n\nBut failure taught you things success never could: who stays when things fall apart, what you actually want, that you can survive the thing you feared most.\n\nDhirubhai Ambani failed before Reliance. Kalam failed before becoming President. Amitabh went bankrupt before KBC.\n\nYou are not your failure. You are what you do after.\n\n#mensrise",
        "hashtags": "#aboutfailure #whattheydontteachyou #mensrise #failure #success #comeback #resilience #indianmen #motivation #growth"
    },
    {
        "id": "O-08",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Therapy",
        "music": "Ólafur Arnalds — Particles",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "therapy couch dark room warm light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Therapy is not\njust for the broken."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's for anyone brave enough\nto admit they don't have\nall the answers."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man hesitating at door dark hallway",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT MEN SAY ABOUT THERAPY",
                "content": [
                    {"type": "body", "text": "'I don't need therapy. I'm fine.'\n'That's for women/rich people/crazy people.'\n'Talking won't fix my EMIs.'\n'My problems aren't that serious.'\n'I can handle it on my own.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Translation:\n'I'm terrified of what I'll find\nif I stop running from myself.'"}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark data background minimal",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE THERAPY GAP — MEN",
                "content": [
                    {"type": "stat_block", "text": "Only 1 in 4 therapy patients in India are men"},
                    {"type": "stat_block", "text": "Men are 3x less likely to seek\nmental health help than women"},
                    {"type": "stat_block", "text": "Average time a man waits before seeking help:\n7-10 years after first symptoms"},
                    {"type": "stat_block", "text": "Men who attend therapy report 70% improvement\nin quality of life within 6 months"}
                ],
                "source": "Sources: NIMHANS, WHO, American Psychological Association"
            },
            {
                "type": "body",
                "bg_keyword": "peaceful room dark warm light journal",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT THERAPY ACTUALLY IS",
                "content": [
                    {"type": "body", "text": "Therapy is:\n— A gym for your mind\n— Having someone whose job is to listen\n— Learning why you react the way you do\n— Understanding patterns from childhood\n— Getting tools, not just comfort"},
                    {"type": "divider"},
                    {"type": "body", "text": "You don't wait for your car to break down\nbefore servicing it.\nWhy wait for your mind to break\nbefore maintaining it?"}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "open door light streaming dark room",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Going to therapy\ndoesn't mean you're weak.\nIt means you're done\nletting the weight win."},
                    {"type": "body", "text": "Start here:\niCall: 9152987821\nBetterLyf: betterlyf.com\nVandrevala Foundation: 1860-2662-345"},
                    {"type": "cta_text", "text": "Save this. Share it. Normalize it.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Therapy is not just for the broken. It's for anyone brave enough to admit they don't have all the answers.\n\nOnly 1 in 4 therapy patients in India are men. Men wait 7-10 years after first symptoms before seeking help. 7-10 YEARS.\n\nTherapy is a gym for your mind. You don't wait for your car to break down before servicing it. Why wait for your mind?\n\nStart here:\niCall: 9152987821\nBetterLyf: betterlyf.com\nVandrevala Foundation: 1860-2662-345\n\nGoing to therapy doesn't mean you're weak. It means you're done letting the weight win.\n\n#mensrise",
        "hashtags": "#abouttherapy #whattheydontteachyou #mensrise #therapy #mentalhealth #mensmentalhealth #help #healing #counseling #india"
    },
    {
        "id": "O-09",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Your Body",
        "music": "Max Richter — Dream 3",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "human body dark artistic silhouette",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Your body is the only\nmachine you can't replace."},
                    {"type": "divider"},
                    {"type": "body", "text": "And you're running it\non 4 hours of sleep,\nchai, and stress."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "gym dark empty night moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT MEN DO TO THEIR BODIES",
                "content": [
                    {"type": "body", "text": "20s: 'My body can handle anything.'\n— Skips meals\n— Sleeps 4-5 hours\n— Drinks every weekend\n— Sits 12 hours a day\n— Ignores chest pain as 'gas'"},
                    {"type": "divider"},
                    {"type": "body", "text": "30s: 'Why does everything hurt?'\n\nYour body kept score\nof every night you betrayed it.\nAnd now it's collecting."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "heart dark medical artistic",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE BODY DATA — MEN",
                "content": [
                    {"type": "stat_block", "text": "Indian men: avg heart attack age 50\n(Western men: 65)"},
                    {"type": "stat_block", "text": "45% of Indian men are physically inactive"},
                    {"type": "stat_block", "text": "Men are 50% less likely to get\nannual health checkups"},
                    {"type": "stat_block", "text": "Male body image issues:\nup 300% in the last decade\n(but barely discussed)"}
                ],
                "source": "Sources: ICMR, Lancet India, WHO"
            },
            {
                "type": "body",
                "bg_keyword": "man stretching dark morning window light",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE MINIMUM",
                "content": [
                    {"type": "body", "text": "You don't need a 6-pack.\nYou need:\n\n— 7-8 hours of sleep (non-negotiable)\n— Water before chai\n— Movement 30 min/day (walk counts)\n— One annual health checkup\n— Learning to say 'I'm exhausted'\n   without feeling like you've failed"},
                    {"type": "divider"},
                    {"type": "body", "text": "Health is not vanity.\nIt's the platform everything else stands on.\nIf it collapses, nothing else matters."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man breathing fresh air dark dawn light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Your body is not\na machine to grind.\nIt's a home to live in."},
                    {"type": "body", "text": "Treat it like one.\nYour future self will thank you."},
                    {"type": "cta_text", "text": "Save this. Book that checkup.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Your body is the only machine you can't replace.\n\nAnd you're running it on 4 hours of sleep, chai, and stress.\n\nIndian men have heart attacks 15 years earlier than Western men. Average age: 50. 45% are physically inactive. 50% skip annual checkups.\n\nYou don't need a 6-pack. You need 7-8 hours of sleep. Water before chai. 30 minutes of movement. One annual checkup.\n\nYour body kept score of every night you betrayed it. It's collecting now.\n\nYour body is not a machine to grind. It's a home to live in.\n\n#mensrise",
        "hashtags": "#aboutyourbody #whattheydontteachyou #mensrise #menshealth #health #fitness #sleep #bodyimage #indianmen #wellness"
    },
    {
        "id": "O-10",
        "series": "What They Don't Teach You",
        "series_code": "O",
        "title": "About Happiness",
        "music": "Sigur Rós — Hoppípolla",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty road dark horizon infinite",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THEY DON'T TEACH YOU",
                "content": [
                    {"type": "headline", "text": "Happiness is not\na destination."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's not waiting for you\nafter the degree,\nthe job,\nthe wedding,\nor the promotion."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man chasing something dark abstract",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE HAPPINESS LIE",
                "content": [
                    {"type": "body", "text": "'I'll be happy when...'\n\n— I get into IIT → got in. Still unhappy.\n— I get a job → got it. Still empty.\n— I earn 20 LPA → earning it. Still anxious.\n— I get married → married. Still lonely.\n— I have kids → have them. Still searching."},
                    {"type": "divider"},
                    {"type": "body", "text": "The goalpost keeps moving\nbecause happiness was never at the goalpost.\nIt was in the running."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "simple moment chai dark warm hands",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHERE HAPPINESS ACTUALLY LIVES",
                "content": [
                    {"type": "body", "text": "Happiness lives in:\n\n— The chai at 6 AM when the house is quiet\n— The friend who remembers your coffee order\n— The song that takes you back to 2015\n— Finishing something you almost quit\n— Laughing until your stomach hurts\n— Being alone and not feeling lonely"},
                    {"type": "divider"},
                    {"type": "body", "text": "Happiness is small.\nWe just keep looking for it in big places."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "calm water reflection dark peaceful",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PERMISSION TO BE CONTENT",
                "content": [
                    {"type": "body", "text": "Contentment is not complacency.\nPeace is not laziness.\nSaying 'I have enough' is not giving up."},
                    {"type": "divider"},
                    {"type": "body", "text": "The happiest men I've met\naren't the richest, most successful, or most traveled.\n\nThey're the ones who stopped\nchasing someone else's definition of enough\nand built their own."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man smiling genuine dark warm portrait golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Stop chasing happiness.\nStart noticing it."},
                    {"type": "body", "text": "It's already here.\nIn the small things\nyou've been too busy to see."},
                    {"type": "cta_text", "text": "Save this. Read it slowly.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Happiness is not a destination.\n\n'I'll be happy when I get into IIT.' Got in. Still unhappy. 'When I earn 20 LPA.' Earning it. Still anxious. 'When I get married.' Married. Still lonely.\n\nThe goalpost keeps moving because happiness was never at the goalpost.\n\nHappiness lives in the chai at 6 AM. The friend who remembers your coffee order. The song that takes you back. Laughing until your stomach hurts.\n\nHappiness is small. We keep looking for it in big places.\n\nStop chasing happiness. Start noticing it.\n\n#mensrise",
        "hashtags": "#abouthappiness #whattheydontteachyou #mensrise #happiness #contentment #peace #mentalhealth #mindfulness #gratitude #realtalk"
    },
    # =========================================================================
    # SERIES P: "The Price of Silence" — Mental health focused
    # =========================================================================
    {
        "id": "P-01",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "The Mask",
        "music": "Hans Zimmer — Time (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "theatrical mask dark table cracked",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "Every man you know\nis wearing a mask."},
                    {"type": "divider"},
                    {"type": "body", "text": "The smile in the meeting.\nThe 'I'm good, bro' in the chat.\nThe laugh that's a little too loud.\nAll masks. All the time."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man getting ready mirror dark morning",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE DAILY PERFORMANCE",
                "content": [
                    {"type": "body", "text": "6:30 AM: Put on the mask.\n— 'Good morning!' (didn't sleep last night)\n— 'Great presentation!' (having a panic attack)\n— 'Let's grab dinner!' (please don't cancel)\n— 'I'm keeping busy!' (drowning)\n— 'All good at home!' (haven't spoken in days)"},
                    {"type": "divider"},
                    {"type": "body", "text": "11:30 PM: Take off the mask.\nStare at the ceiling.\nAnd wonder how much longer\nyou can keep this up."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "cracked surface dark close up",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHY MEN WEAR THE MASK",
                "content": [
                    {"type": "body", "text": "Because the one time he was honest:\n— His friend said 'bro, just be positive'\n— His family said 'others have it worse'\n— His boss said 'leave personal stuff at home'\n— His partner said 'I can't deal with this'"},
                    {"type": "divider"},
                    {"type": "body", "text": "He learned:\nHonesty is punished.\nPerformance is rewarded.\nSo he performs.\nUntil there's nothing left behind the mask."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark data background cracked texture",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE COST OF THE MASK",
                "content": [
                    {"type": "stat_block", "text": "Men who suppress emotions:\n2x higher risk of heart disease"},
                    {"type": "stat_block", "text": "Emotional suppression linked to\n40% higher mortality risk"},
                    {"type": "stat_block", "text": "Men report 'appearing strong'\nas the #1 barrier to seeking help"},
                    {"type": "divider"},
                    {"type": "body", "text": "The mask doesn't protect you.\nIt suffocates you.\nSlowly enough that you don't notice\nuntil you can't breathe."}
                ],
                "source": "Sources: Harvard Health, Journal of Psychosomatic Research"
            },
            {
                "type": "cta",
                "bg_keyword": "man removing mask dark artistic light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "You don't have to take off\nthe whole mask at once.\nJust start with one person.\nOne truth. One crack."},
                    {"type": "body", "text": "The bravest thing a man can do today\nis answer 'how are you?' honestly."},
                    {"type": "cta_text", "text": "Share this with a man you suspect is hiding.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Every man you know is wearing a mask.\n\n'I'm good, bro.' 'All good at home.' 'Just keeping busy.' All masks.\n\nBecause the one time he was honest, his friend said 'just be positive,' his boss said 'leave personal stuff at home,' his partner said 'I can't deal with this.'\n\nHe learned: honesty is punished, performance is rewarded. So he performs.\n\nEmotional suppression doubles heart disease risk. Increases mortality by 40%. The mask doesn't protect you. It suffocates you.\n\nYou don't have to take it all off at once. Start with one person. One truth.\n\n#mensrise",
        "hashtags": "#themask #priceofsilence #mensrise #mensmentalhealth #emotionalsuppression #vulnerability #mentalhealth #honest #healing #men"
    },
    {
        "id": "P-02",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "3 AM Thoughts",
        "music": "Ólafur Arnalds — re:member",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "phone clock 3am dark bedroom",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "3:00 AM.\nThe world is asleep.\nBut his mind is louder\nthan it's been all day."},
                    {"type": "divider"},
                    {"type": "body", "text": "This is when the mask comes off.\nAnd the real thoughts arrive."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "ceiling fan dark bedroom night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "WHAT MEN THINK ABOUT AT 3 AM",
                "content": [
                    {"type": "body", "text": "'Am I enough?'\n'Did I make the right choice?'\n'What if I never figure it out?'\n'Who would actually miss me?'\n'When did I last feel genuinely happy?'\n'How long can I keep pretending?'"},
                    {"type": "divider"},
                    {"type": "body", "text": "These aren't dramatic thoughts.\nThese are the thoughts of every second man\nyou pass on the street.\nThey just never say them out loud."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man staring at window dark night rain",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE 3 AM SPIRAL",
                "content": [
                    {"type": "body", "text": "It starts with one thought:\n'I should have done that differently.'\n\nThen becomes:\n'I always mess things up.'\n\nThen becomes:\n'I'm not good at anything.'\n\nThen becomes:\n'Nobody would notice if I wasn't here.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "The spiral doesn't need a reason.\nIt just needs silence.\nAnd 3 AM has plenty of that."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "first light dawn through curtains dark",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT HE DOES AT 6 AM",
                "content": [
                    {"type": "body", "text": "The alarm rings.\nHe gets up.\nSplashes water on his face.\nLooks in the mirror.\nPuts the mask back on.\nSays 'I'm fine' to the first person who asks.\n\nAnd nobody knows\nthat 3 hours ago,\nhe was bargaining with himself\nto get through one more day."},
                    {"type": "divider"},
                    {"type": "body", "text": "This is not weakness.\nThis is war.\nAnd he fights it every single night."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise breaking dark clouds golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "If 3 AM is your hardest hour:\nYou're not crazy.\nYou're not weak.\nYou're human."},
                    {"type": "body", "text": "Keep this number saved:\nVandrevala Foundation: 1860-2662-345 (24/7)\niCall: 9152987821\n\nThe night always ends. Hold on."},
                    {"type": "cta_text", "text": "Save this. For tonight. Or any night.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "3 AM. The world is asleep. But his mind is louder than it's been all day.\n\n'Am I enough?' 'Who would actually miss me?' 'How long can I keep pretending?'\n\nThese aren't dramatic thoughts. These are the thoughts of every second man you pass on the street. They just never say them out loud.\n\nAt 6 AM, he splashes water on his face, puts the mask back on, and says 'I'm fine.' Nobody knows that 3 hours ago, he was bargaining with himself to get through one more day.\n\nThis is not weakness. This is war. And he fights it every night.\n\nVandrevala Foundation: 1860-2662-345 (24/7)\n\n#mensrise",
        "hashtags": "#3amthoughts #priceofsilence #mensrise #mentalhealth #mensmentalhealth #anxiety #insomnia #depression #healing #yourenotalone"
    },
    {
        "id": "P-03",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "The Breaking Point",
        "music": "Clint Mansell — Lux Aeterna",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "cracking dam wall dark water pressure",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "Strong men don't break\nsuddenly."},
                    {"type": "divider"},
                    {"type": "body", "text": "They break slowly.\nOver years.\nUntil one small thing —\na dropped glass, a wrong word —\nfinishes what years of silence started."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sitting on floor head in hands dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW IT LOOKS",
                "content": [
                    {"type": "body", "text": "From outside:\n'He snapped over nothing.'\n'He just lost it.'\n'It came out of nowhere.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "From inside:\n'I carried this for 10 years.\nNobody noticed.\nNobody asked.\nAnd when the last straw landed,\nthey called it an overreaction.'"},
                    {"type": "body", "text": "It wasn't the last straw.\nIt was the ten thousand before it."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "glass shattering dark slow motion",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE BREAKING POINTS",
                "content": [
                    {"type": "body", "text": "Common breaking points for men:\n\n— Job loss after years of overwork\n— Divorce and losing access to kids\n— Death of a parent he never reconciled with\n— Financial ruin from family expectations\n— Being falsely accused\n— Years of untreated depression\n— The cumulative weight of 'I'm fine'"},
                    {"type": "divider"},
                    {"type": "body", "text": "The break isn't the problem.\nThe years of silence before it were."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "kintsugi gold crack repair dark beautiful",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "AFTER THE BREAK",
                "content": [
                    {"type": "body", "text": "Breaking is not the end.\nIt's the beginning of honesty.\n\nIn Japan, they repair broken pottery with gold.\nThey call it Kintsugi.\nThe cracks become the most beautiful part."},
                    {"type": "divider"},
                    {"type": "body", "text": "You are not broken beyond repair.\nYou are being broken open.\nSo something real can finally come out."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "light through cracks dark wall golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "If you're close to breaking:\nThat's not weakness.\nThat's your body saying\n'I can't do this alone anymore.'"},
                    {"type": "body", "text": "Listen to it.\nCall someone. Today.\nVandrevala Foundation: 1860-2662-345"},
                    {"type": "cta_text", "text": "Share this with the strongest person you know.\nThey might need it most.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Strong men don't break suddenly. They break slowly. Over years. Until one small thing finishes what years of silence started.\n\nFrom outside: 'He snapped over nothing.' From inside: 'I carried this for 10 years. Nobody noticed.'\n\nIt wasn't the last straw. It was the ten thousand before it.\n\nBut breaking is not the end. In Japan, they repair broken pottery with gold — Kintsugi. The cracks become the most beautiful part.\n\nIf you're close to breaking, that's not weakness. That's your body saying 'I can't do this alone anymore.'\n\nListen to it. Call someone today.\n\n#mensrise",
        "hashtags": "#breakingpoint #priceofsilence #mensrise #mentalhealth #kintsugi #mensmentalhealth #breakdown #healing #vulnerability #strength"
    },
    {
        "id": "P-04",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "Anger Is Easy",
        "music": "Radiohead — Street Spirit (Fade Out)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "fist against wall dark cracked",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "Anger is the only emotion\nmen are allowed to have."},
                    {"type": "divider"},
                    {"type": "body", "text": "Sad? Be angry.\nScared? Be angry.\nHurt? Be angry.\nLonely? Be angry.\n\nAnger is the universal translation\nfor every feeling men can't name."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "iceberg underwater dark moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE ANGER ICEBERG",
                "content": [
                    {"type": "body", "text": "What people see: ANGER\n\nWhat's underneath:\n— Fear of not being enough\n— Grief he never processed\n— Loneliness he can't admit\n— Shame from childhood\n— Helplessness he was taught to hide\n— Love he doesn't know how to express"},
                    {"type": "divider"},
                    {"type": "body", "text": "Anger is not the problem.\nIt's the bodyguard\nfor every vulnerable emotion\nhe was told he couldn't have."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "boy being scolded dark shadows",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHERE IT STARTS",
                "content": [
                    {"type": "body", "text": "Age 6: He cries. 'Boys don't cry.'\nAge 8: He's scared. 'Don't be a girl.'\nAge 12: He's heartbroken. 'Get over it.'\nAge 16: He's overwhelmed. 'Man up.'\nAge 20: He punches a wall.\nEveryone says: 'He has anger issues.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "No. He has an entire emotional vocabulary\nthat was stolen from him as a child.\nAnger is the only word he has left."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man crying alone dark honest raw",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BEYOND ANGER",
                "content": [
                    {"type": "body", "text": "What if instead of punching the wall, he said:\n\n'I'm scared I'm not enough.'\n'I'm sad and I don't know why.'\n'I feel alone in a room full of people.'\n'I need a hug and I'm ashamed to ask.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "These sentences are harder to say\nthan any punch is to throw.\nBut they heal what anger never will."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "calm water dark after storm golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "The goal is not\nto stop being angry.\nIt's to find out\nwhat's underneath the anger."},
                    {"type": "body", "text": "Start naming it. Even to yourself.\n'I'm not angry. I'm...' and finish the sentence.\nThat's step one."},
                    {"type": "cta_text", "text": "Share this with someone who runs on anger.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Anger is the only emotion men are allowed to have.\n\nSad? Be angry. Scared? Be angry. Lonely? Be angry. Anger is the universal translation for every feeling men can't name.\n\nBut anger is just the bodyguard for every vulnerable emotion he was told he couldn't have. Underneath: fear, grief, loneliness, shame, helplessness.\n\nAt 6, he cried — 'boys don't cry.' At 20, he punches a wall — 'anger issues.' No. He has an emotional vocabulary that was stolen from him.\n\nThe goal isn't to stop being angry. It's to find what's underneath.\n\n'I'm not angry. I'm...' Finish the sentence. That's step one.\n\n#mensrise",
        "hashtags": "#angeriseasy #priceofsilence #mensrise #anger #emotions #mensmentalhealth #vulnerability #mentalhealth #healing #iceberg"
    },
    {
        "id": "P-05",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "The Comparison Trap",
        "music": "Trent Reznor — Social Network Theme",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "instagram feed glowing dark room",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "You're comparing\nyour behind-the-scenes\nto everyone else's\nhighlight reel."},
                    {"type": "divider"},
                    {"type": "body", "text": "And losing a game\nthat was rigged from the start."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "split screen dark instagram vs reality",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "INSTAGRAM vs REALITY",
                "content": [
                    {"type": "comparison_left", "text": "HIS INSTAGRAM:\n— New car\n— Vacation photos\n— 'CEO at 25'\n— Perfect relationship\n— Gym selfie #blessed"},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "HIS REALITY:\n— Loan at 14% interest\n— One trip, 47 photos\n— Unpaid intern with a title\n— They haven't talked in weeks\n— Goes once, posts, doesn't return for a month"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man scrolling phone dark bed night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE MALE COMPARISON TRAP",
                "content": [
                    {"type": "body", "text": "Women are told they're not pretty enough.\nMen are told they're not successful enough.\n\nHis Instagram feed:\n— Guys with better bodies\n— Guys with better cars\n— Guys with better salaries\n— Guys with better wives\n— Guys with better lives"},
                    {"type": "divider"},
                    {"type": "body", "text": "Male body image. Male financial anxiety.\nMale 'not enough.'\nAll fueled by a screen\nthat profits from his insecurity."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone turned off dark table peaceful",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE EXIT",
                "content": [
                    {"type": "body", "text": "The comparison trap has one exit:\nStop playing.\n\n— Unfollow accounts that make you feel less\n— Your timeline should inspire, not drain\n— Remember: nobody posts their failures\n— The man you're envying\n   is probably envying someone else"},
                    {"type": "divider"},
                    {"type": "body", "text": "Comparison is the thief of joy.\nSocial media is the getaway car."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man looking up from phone dark hopeful",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "The only person\nyou should be better than\nis who you were yesterday."},
                    {"type": "body", "text": "Put the phone down for an hour today.\nLook at your actual life.\nIt's probably better than you think."},
                    {"type": "cta_text", "text": "Save this. Read it next time you're doom-scrolling.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "You're comparing your behind-the-scenes to everyone else's highlight reel.\n\nHis Instagram: New car, vacation, 'CEO at 25.' His reality: 14% loan, one trip 47 photos, unpaid intern with a fancy title.\n\nMale comparison isn't about beauty standards. It's about success, money, status, body. 'Not enough' — fueled by a screen that profits from your insecurity.\n\nThe only person you should be better than is who you were yesterday.\n\nPut the phone down. Look at your actual life. It's probably better than you think.\n\n#mensrise",
        "hashtags": "#comparisontrap #priceofsilence #mensrise #socialmedia #instagram #mentalhealth #comparison #selfworth #mensmentalhealth #detox"
    },
    {
        "id": "P-06",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "When Work Becomes Identity",
        "music": "Max Richter — November",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "office building dark night single light on",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "When your job becomes\nyour identity,\nlosing your job\nbecomes losing yourself."},
                    {"type": "divider"},
                    {"type": "body", "text": "And that's exactly what happened\nto 1 in 4 men during the pandemic."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man at desk dark late night exhausted",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE BURNOUT CYCLE",
                "content": [
                    {"type": "body", "text": "Stage 1: I love my job.\nStage 2: I live for my job.\nStage 3: I have nothing outside my job.\nStage 4: My job is all I am.\nStage 5: My job is killing me.\nStage 6: I can't leave because without it, who am I?"},
                    {"type": "divider"},
                    {"type": "body", "text": "This isn't dedication.\nIt's self-destruction\nwith a LinkedIn endorsement."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark minimal data background",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "BURNOUT — THE MALE DATA",
                "content": [
                    {"type": "stat_block", "text": "Indian workers: 2nd most stressed\nin the world (McKinsey 2023)"},
                    {"type": "stat_block", "text": "62% of Indian employees\nexperience burnout regularly"},
                    {"type": "stat_block", "text": "Men are 2x more likely to define\nself-worth through career success"},
                    {"type": "stat_block", "text": "Unemployed men: 3x higher suicide risk\nthan employed men"}
                ],
                "source": "Sources: McKinsey Health Institute, Deloitte, NCRB"
            },
            {
                "type": "body",
                "bg_keyword": "empty desk dark chair name plate",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE QUESTION",
                "content": [
                    {"type": "body", "text": "If you lost your job tomorrow,\nwould you still know who you are?\n\nWould you still like yourself?\nWould you still have an identity?\nWould you still have people around you?"},
                    {"type": "divider"},
                    {"type": "body", "text": "If the answer is no,\nyou don't have a career.\nYou have a dependency.\nAnd dependencies always end in withdrawal."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man walking away from office dark free",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "You are not your job title.\nYou are not your email signature.\nYou existed before your career.\nYou'll exist after it."},
                    {"type": "body", "text": "Build a life outside work.\nSo when work falls apart,\nyou don't fall apart with it."},
                    {"type": "cta_text", "text": "Save this. Your career is a chapter. Not the book.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "When your job becomes your identity, losing it becomes losing yourself.\n\nThe burnout cycle: I love my job. I live for my job. My job is all I am. My job is killing me. I can't leave because without it, who am I?\n\n62% of Indian employees experience burnout. Men are 2x more likely to define self-worth through career. Unemployed men face 3x higher suicide risk.\n\nIf you lost your job tomorrow, would you still know who you are?\n\nBuild a life outside work. So when work falls apart, you don't fall apart with it.\n\n#mensrise",
        "hashtags": "#burnout #priceofsilence #mensrise #workidentity #corporatelife #hustle #mentalhealth #mensmentalhealth #career #selfworth"
    },
    {
        "id": "P-07",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "The Bottle",
        "music": "Jeff Buckley — Hallelujah (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "whiskey glass dark bar counter alone",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "He doesn't drink to celebrate.\nHe drinks to disappear."},
                    {"type": "divider"},
                    {"type": "body", "text": "And nobody calls it a problem\nbecause in India,\na man drinking\nis just a man being a man."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty bottles dark table night mess",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PROGRESSION",
                "content": [
                    {"type": "body", "text": "Year 1: Social drinking. Parties.\nYear 3: Stress drinking. After work.\nYear 5: Daily drinking. To sleep.\nYear 7: Can't function without it.\nYear 10: He's not drinking for fun.\n           He's drinking to survive another day."},
                    {"type": "divider"},
                    {"type": "body", "text": "The bottle didn't change.\nWhat he was running from grew bigger.\nAnd the bottle could never keep up."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark data background bottle shape",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "ALCOHOL & INDIAN MEN",
                "content": [
                    {"type": "stat_block", "text": "14.6% of Indian men consume alcohol\nvs 1.6% of women (NFHS-5)"},
                    {"type": "stat_block", "text": "India: 3rd largest alcohol market globally"},
                    {"type": "stat_block", "text": "2.6 lakh+ alcohol-related deaths\nper year in India"},
                    {"type": "stat_block", "text": "Only 10% of men with alcohol disorders\nseek treatment"},
                    {"type": "stat_block", "text": "Alcohol is a factor in 40%+\nof domestic violence cases"}
                ],
                "source": "Sources: NFHS-5, WHO, Lancet India, NIMHANS"
            },
            {
                "type": "body",
                "bg_keyword": "family broken dark shadows alcohol",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THE BOTTLE TAKES",
                "content": [
                    {"type": "body", "text": "First it takes the stress.\nThen it takes the sleep.\nThen it takes the health.\nThen it takes the money.\nThen it takes the marriage.\nThen it takes the children.\nThen it takes the dignity.\nThen it takes everything."},
                    {"type": "divider"},
                    {"type": "body", "text": "And what's left\nis a man who started drinking\nbecause he had too much to carry.\nNow he's lost everything\nhe was carrying it for."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "glass of water clear dark simple",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "If the bottle is your therapy,\nyou need a better therapist."},
                    {"type": "body", "text": "Alcohol De-addiction Helpline: 1800-11-0031 (toll-free)\nNIMHANS: 080-46110007\n\nRecovery starts with one honest sentence:\n'I need help.'"},
                    {"type": "cta_text", "text": "Share this. Save a life.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He doesn't drink to celebrate. He drinks to disappear.\n\n14.6% of Indian men consume alcohol. 2.6 lakh+ die from it annually. Only 10% seek treatment.\n\nFirst the bottle takes the stress. Then the sleep. Then the health. Then the money. Then the marriage. Then everything.\n\nA man who started drinking because he had too much to carry — now he's lost everything he was carrying it for.\n\nIf the bottle is your therapy, you need a better therapist.\n\nHelpline: 1800-11-0031 (toll-free)\n\n#mensrise",
        "hashtags": "#thebottle #priceofsilence #mensrise #alcohol #addiction #recovery #mensmentalhealth #india #sobriety #help"
    },
    {
        "id": "P-08",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "Nobody Checks On The Strong Friend",
        "music": "Ólafur Arnalds — Saman",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "pillar holding building dark cracks",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "Nobody checks on\nthe strong friend."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because he's always there for everyone.\nSo everyone assumes\nhe doesn't need anyone."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man surrounded by people dark alone in crowd",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE STRONG FRIEND",
                "content": [
                    {"type": "body", "text": "He's the one who:\n— Picks up the phone at 2 AM\n— Gives advice he can't follow himself\n— Pays the bill without asking\n— Drives everyone home\n— Says 'don't worry, I'll handle it'\n— Never, ever says 'I'm struggling'"},
                    {"type": "divider"},
                    {"type": "body", "text": "He built a reputation for being unbreakable.\nNow he's breaking.\nAnd nobody thinks to ask\nbecause they've never seen him crack."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty phone no notifications dark",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE IRONY",
                "content": [
                    {"type": "body", "text": "He has 30 people who would call him in a crisis.\n0 people he would call in his."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because he doesn't trust them.\nBut because he's spent so long\nbeing the strong one\nthat showing weakness now\nfeels like betraying the role\neveryone needs him to play."},
                    {"type": "body", "text": "The strongest people\nare often the most isolated.\nBecause strength looks like it doesn't need help."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "text message conversation dark phone",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT HE NEEDS TO HEAR",
                "content": [
                    {"type": "body", "text": "He doesn't need:\n'You're so strong.'\n'You always know what to do.'\n'I wish I had your life.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "He needs:\n'How are YOU? And I want the real answer.'\n'You don't have to be strong with me.'\n'I'm here. Even if you don't need me.\n Especially if you do.'"}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "two men talking dark warm honest",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Check on your strong friend.\nNot because he asked.\nBecause he never will."},
                    {"type": "body", "text": "Send him this post.\nOr just text him: 'You good? For real.'\nThat might be the first time anyone asked."},
                    {"type": "cta_text", "text": "Tag your strong friend. He needs this.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Nobody checks on the strong friend.\n\nHe picks up at 2 AM. Gives advice he can't follow. Pays the bill. Drives everyone home. Never says 'I'm struggling.'\n\nHe has 30 people who'd call him in a crisis. 0 he would call in his.\n\nNot because he doesn't trust them. Because being the strong one for so long means showing weakness feels like betrayal.\n\nCheck on your strong friend. Not because he asked. Because he never will.\n\nText him: 'You good? For real.' That might be the first time anyone has.\n\n#mensrise",
        "hashtags": "#strongfriend #priceofsilence #mensrise #checkin #mensmentalhealth #friendship #brotherhood #mentalhealth #support #caring"
    },
    {
        "id": "P-09",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "The Quiet Quitting Of Life",
        "music": "Sigur Rós — Untitled #3",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man standing still dark crowd moving blur",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "He didn't quit his job.\nHe quit life.\nQuietly.\nWithout telling anyone."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's not suicide.\nIt's something scarier.\nIt's choosing to stop living\nwhile still being alive."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "dark room curtains closed daytime",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE SIGNS",
                "content": [
                    {"type": "body", "text": "He stopped making plans.\nHe stopped replying to texts.\nHe stopped caring about his appearance.\nHe stopped eating properly.\nHe stopped arguing (because he stopped caring).\nHe stopped hoping things would get better."},
                    {"type": "divider"},
                    {"type": "body", "text": "He's physically present.\nBut he left a long time ago.\nAnd nobody noticed\nbecause he's still showing up to work."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "autopilot dashboard dark night driving",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "LIVING ON AUTOPILOT",
                "content": [
                    {"type": "body", "text": "Wake up. Commute. Work. Commute. Eat. Screen. Sleep.\nRepeat.\nRepeat.\nRepeat.\nRepeat.\n\nAsk him what he did last month\nand he can't tell you.\nBecause every day is the same.\nAnd none of them feel like living."},
                    {"type": "divider"},
                    {"type": "body", "text": "This is not depression in the clinical sense.\nThis is a man who has given up\non the idea that life could be more\nthan just survival."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "small plant growing through concrete dark",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "COMING BACK",
                "content": [
                    {"type": "body", "text": "Coming back doesn't start with big changes.\nIt starts with tiny ones:\n\n— One walk in the sun today\n— One honest answer to 'how are you?'\n— One new thing this week (even a new route home)\n— One phone call to someone real\n— One night where you choose not to numb"},
                    {"type": "divider"},
                    {"type": "body", "text": "You don't have to fix everything.\nJust feel one thing.\nFeel anything.\nThat's the first step back."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "door opening light flooding dark room",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "If you've been going through the motions\nwithout feeling anything:\nYou're not broken.\nYou're exhausted."},
                    {"type": "body", "text": "Exhaustion is treatable. Numbness is reversible.\nBut not alone.\n\nStart somewhere. Anywhere. Today."},
                    {"type": "cta_text", "text": "Share this. Someone you know is on autopilot.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He didn't quit his job. He quit life. Quietly. Without telling anyone.\n\nHe stopped making plans. Stopped replying. Stopped caring. He's physically present but he left a long time ago. Nobody noticed because he's still showing up to work.\n\nWake up. Commute. Work. Screen. Sleep. Repeat. None of it feels like living.\n\nComing back starts small: one walk in the sun, one honest answer, one thing you feel.\n\nIf you've been going through the motions — you're not broken. You're exhausted. And exhaustion is treatable.\n\nStart somewhere. Today.\n\n#mensrise",
        "hashtags": "#quietquitting #priceofsilence #mensrise #autopilot #numbness #mensmentalhealth #mentalhealth #depression #exhaustion #healing"
    },
    {
        "id": "P-10",
        "series": "The Price of Silence",
        "series_code": "P",
        "title": "It Gets Lighter",
        "music": "Ludovico Einaudi — Experience",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "heavy clouds breaking light through dark",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "THE PRICE OF SILENCE",
                "content": [
                    {"type": "headline", "text": "It gets lighter."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because the weight disappears.\nBut because you get stronger.\nAnd you stop carrying it alone."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "sunrise over dark valley golden light breaking",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "THE TRUTH ABOUT HEALING",
                "content": [
                    {"type": "body", "text": "Healing is not:\n— Forgetting the pain\n— Being positive 24/7\n— Never having bad days\n— Becoming a different person\n— A straight line"},
                    {"type": "divider"},
                    {"type": "body", "text": "Healing is:\n— Knowing what hurts you and choosing differently\n— Having a bad day and not spiraling for a week\n— Feeling sad and not judging yourself for it\n— Asking for help without shame\n— Building a life you don't need to escape from"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man smiling genuine dark warm light",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "PROOF THAT IT GETS LIGHTER",
                "content": [
                    {"type": "body", "text": "One year ago, you couldn't imagine\nbeing where you are today.\nAnd yet here you are.\n\nYou survived:\n— The breakup that felt like death\n— The job loss that felt like erasure\n— The loneliness that felt permanent\n— The 3 AM thoughts that said 'give up'\n— The silence that felt like forever"},
                    {"type": "divider"},
                    {"type": "body", "text": "You are still here.\nThat is not nothing.\nThat is everything."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "mountain summit sunrise dark golden",
                "bg_style": "brightness(0.3) saturate(0.5)",
                "label": "THE WAY THROUGH",
                "content": [
                    {"type": "body", "text": "The way through is:\n\n1. One conversation at a time\n2. One day at a time\n3. One decision at a time\n4. One deep breath at a time\n5. Surrounded by people who let you be real"},
                    {"type": "divider"},
                    {"type": "body", "text": "You don't need to fix your entire life today.\nYou just need to not give up today.\nTomorrow, you do it again.\nThat's the whole strategy."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise horizon man standing tall dark golden",
                "bg_style": "brightness(0.3) saturate(0.6)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "To every man still fighting\nthe silent war:\nKeep going.\nIt gets lighter.\nI promise."},
                    {"type": "body", "text": "You are not alone in this.\nThis community sees you.\nYour story isn't over."},
                    {"type": "cta_text", "text": "Share this with someone who needs hope today.\n\nFollow @mensrise.in\nYou matter."}
                ],
                "source": ""
            }
        ],
        "caption": "It gets lighter.\n\nNot because the weight disappears. But because you get stronger. And you stop carrying it alone.\n\nOne year ago, you couldn't imagine being where you are today. You survived the breakup, the job loss, the loneliness, the 3 AM thoughts. You are still here. That is not nothing. That is everything.\n\nHealing isn't a straight line. It's knowing what hurts you and choosing differently. Having a bad day without spiraling for a week. Asking for help without shame.\n\nYou don't need to fix everything today. Just don't give up today. Tomorrow, do it again.\n\nIt gets lighter. I promise.\n\n#mensrise",
        "hashtags": "#itgetslighter #priceofsilence #mensrise #hope #healing #mensmentalhealth #mentalhealth #recovery #youmatter #keepgoing"
    },
    # =========================================================================
    # SERIES Q: "Chanakya x Modern Man" — Ancient wisdom, modern application
    # =========================================================================
    {
        "id": "Q-01",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Silence",
        "music": "Ravi Shankar — Raga Mian Ki Todi (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "ancient indian temple dark fog moody",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Do not reveal what you have\nthought upon doing,\nbut by wise council\nkeep it secret.'"},
                    {"type": "body", "text": "— Chanakya, Arthashastra"},
                    {"type": "divider"},
                    {"type": "body", "text": "Translation: Stop announcing your moves.\nWork in silence. Let results be the noise."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "chess board dark strategy moody",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE ANCIENT TRUTH",
                "content": [
                    {"type": "body", "text": "Chanakya built an empire\nbefore anyone knew he was building."},
                    {"type": "body", "text": "He didn't post about it.\nHe didn't seek validation.\nHe moved in silence\nbecause he understood:\n\nWords create expectations.\nResults create respect.\nSilence creates power."},
                    {"type": "divider"},
                    {"type": "body", "text": "2,300 years later,\nthis lesson is more relevant than ever."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "social media notifications dark phone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MODERN TRAP",
                "content": [
                    {"type": "body", "text": "The modern man announces everything:\n— Starting a business (before doing the work)\n— Going to the gym (before building the habit)\n— Cutting toxic people (while texting them back)\n— Working on himself (for the Instagram caption)"},
                    {"type": "divider"},
                    {"type": "body", "text": "The dopamine hit from announcing\nreplaces the satisfaction of achieving.\n\nYou feel like you did something.\nBecause you told people you would.\nBut you didn't."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "warrior meditation dark ancient",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE PRACTICE",
                "content": [
                    {"type": "body", "text": "Practice strategic silence:\n\n— Don't announce goals. Achieve them first.\n— Don't share plans with people who don't need to know.\n— Speak only when your words add more than your silence would.\n— Let people underestimate you. It's an advantage.\n— The loudest person in the room is rarely the most powerful."},
                    {"type": "divider"},
                    {"type": "body", "text": "Silence is not weakness.\nIt's a weapon\nfor the man who knows how to use it."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "dawn over ancient ruins dark gold",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Speak only when\nyour words improve\nupon the silence.\n— Chanakya"},
                    {"type": "body", "text": "This week: Try one day of strategic silence.\nDon't announce. Don't explain. Just execute."},
                    {"type": "cta_text", "text": "Save this. Let Chanakya coach your next move.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Do not reveal what you have thought upon doing, but by wise council keep it secret.' — Chanakya\n\nStop announcing your moves. Work in silence. Let results be the noise.\n\nThe modern man announces everything before doing anything. Starting a business — before the work. Going to the gym — before the habit. The dopamine from announcing replaces the satisfaction of achieving.\n\nChanakya built an empire before anyone knew he was building.\n\nSpeak only when your words improve upon the silence. This week: one day of strategic silence. Don't announce. Execute.\n\n#mensrise",
        "hashtags": "#chanakya #chanakyaxmodernman #mensrise #silence #strategy #wisdom #arthashastra #indianwisdom #discipline #power"
    },
    {
        "id": "Q-02",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Trust",
        "music": "Anoushka Shankar — Traces of You",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "snake dark ancient artistic",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Test a servant while in\nthe discharge of his duty,\na relative in difficulty,\na friend in adversity,\nand a wife in misfortune.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Translation: Don't trust words.\nTrust patterns. Trust pressure. Trust time."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "broken trust dark cracked mirror",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MODERN BETRAYAL",
                "content": [
                    {"type": "body", "text": "Modern betrayal doesn't announce itself.\nIt comes as:\n\n— The friend who gossips behind your back\n— The partner who keeps options open\n— The colleague who takes credit for your work\n— The relative who's kind when they need money\n— The mentor who only invests in you when it benefits them"},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya didn't say 'trust no one.'\nHe said: test before you trust.\nWatch what people do,\nnot what they say."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "dark corridor two shadows meeting",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW TO TEST TRUST",
                "content": [
                    {"type": "body", "text": "Chanakya's trust tests, modernized:\n\n1. Share a small secret. See if it stays secret.\n2. Ask for help when you have nothing to offer in return.\n3. Watch who stays when you're failing.\n4. See who celebrates your success without jealousy.\n5. Notice who only calls when they need something."},
                    {"type": "divider"},
                    {"type": "body", "text": "Trust is not given.\nIt is earned.\nThrough repeated, tested, consistent behavior.\nEverything else is just words."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "inner circle fortress dark strategic",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILD YOUR INNER CIRCLE",
                "content": [
                    {"type": "body", "text": "Your inner circle should be:\n— Small (3-5 people max)\n— Tested by time and adversity\n— People who tell you the truth, not what you want to hear\n— People whose actions match their words\n— People who have nothing to gain from you except your friendship"},
                    {"type": "divider"},
                    {"type": "body", "text": "A king with 5 loyal advisors\nis stronger than a king\nwith 500 flatterers.\n— Chanakya, essentially."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "ancient fort dark dawn strategic",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Trust slowly.\nForgive wisely.\nForget never."},
                    {"type": "body", "text": "Your circle is your kingdom.\nGuard it like Chanakya guarded the Maurya empire."},
                    {"type": "cta_text", "text": "Save this. Share it with your inner circle.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Test a servant in duty, a relative in difficulty, a friend in adversity, and a wife in misfortune.' — Chanakya\n\nDon't trust words. Trust patterns. Trust pressure. Trust time.\n\nModern trust tests: Share a small secret — see if it stays. Ask for help when you have nothing to offer. Watch who stays when you're failing.\n\nYour inner circle: 3-5 people, tested by time, who tell you truth not flattery.\n\nTrust slowly. Forgive wisely. Forget never.\n\n#mensrise",
        "hashtags": "#chanakya #trust #chanakyaxmodernman #mensrise #wisdom #innercircle #betrayal #loyalty #strategy #indianwisdom"
    },
    {
        "id": "Q-03",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Money",
        "music": "Zakir Hussain — Tabla Solo (ambient)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "gold coins dark ancient treasury",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Wealth, a friend, a wife,\nand a kingdom may be regained;\nbut this body when lost\nmay never be recovered.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Translation: Don't sacrifice your health\nfor money you'll spend on doctors later."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "ancient marketplace dark artistic",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "CHANAKYA ON WEALTH",
                "content": [
                    {"type": "body", "text": "Chanakya's money rules:\n\n'Save one-third, spend one-third, invest one-third.'\n'Money in the hands of a fool is like a sword in the hands of a child.'\n'The miser is worse than the poor man.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "2,300 years before mutual funds,\nChanakya understood:\nWealth is not what you earn.\nIt's what you keep, grow, and use wisely."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "EMI credit card dark modern stress",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MODERN MONEY TRAP",
                "content": [
                    {"type": "body", "text": "Modern men spend:\n— To impress people they don't like\n— To fill emotional voids with objects\n— On EMIs for things that lose value\n— On weddings that last one day\n— On appearances that last one Instagram post"},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya would look at your\ncredit card statement and say:\n'A man who cannot control his desires\nwill be controlled by his debts.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "simple disciplined dark minimal wealth",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA'S MONEY PLAYBOOK",
                "content": [
                    {"type": "body", "text": "Apply today:\n\n1. Save before you spend (pay yourself first)\n2. Never lend money you can't afford to lose\n3. Multiple income streams = security\n4. Avoid debt for depreciating assets\n5. Financial discipline IS character\n6. The man who controls money controls his fate"},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya never earned wealth for himself.\nHe lived in a mud hut.\nBecause he knew:\nTrue wealth is freedom.\nNot possessions."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "simple hut dawn dark golden wise",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Wealth discipline\nis character discipline.\nMaster your money\nor it will master you."},
                    {"type": "body", "text": "Start this month:\nTrack every rupee for 30 days.\nYou'll be shocked where it goes."},
                    {"type": "cta_text", "text": "Save this. Build wealth Chanakya's way.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Wealth may be regained; but this body when lost may never be recovered.' — Chanakya\n\nDon't sacrifice health for money you'll spend on doctors later.\n\nChanakya's rules: Save one-third, spend one-third, invest one-third. 2,300 years before mutual funds, he understood wealth is not what you earn — it's what you keep.\n\nModern men spend to impress people they don't like, fill voids with objects, finance weddings that last a day.\n\nChanakya lived in a mud hut. Because true wealth is freedom, not possessions.\n\nMaster your money or it will master you.\n\n#mensrise",
        "hashtags": "#chanakya #money #chanakyaxmodernman #mensrise #wealth #finance #discipline #indianwisdom #savings #freedom"
    },
    {
        "id": "Q-04",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Enemies",
        "music": "Hans Zimmer — Why Do We Fall (Dark Knight)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "shadow figure dark doorway threatening",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Before you start a journey,\nknow who your enemy is.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Your biggest enemy in 2024\nisn't a person.\nIt's distraction, comfort, and your own ego."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "battlefield dark ancient strategy",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "CHANAKYA ON ENEMIES",
                "content": [
                    {"type": "body", "text": "Chanakya taught:\n\n'Never share your weaknesses with anyone.\nThey will be used against you.'\n\n'The enemy of my enemy is my friend.'\n\n'Treat your enemy's enemy as your ally,\nand your enemy's friend as your enemy.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya didn't teach paranoia.\nHe taught awareness.\nThe difference is:\nparanoia fears everyone.\nAwareness watches everyone."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "modern office politics dark corridor",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "YOUR MODERN ENEMIES",
                "content": [
                    {"type": "body", "text": "Your real enemies:\n\n1. Your phone (steals your time and focus)\n2. Comfort zone (kills your growth)\n3. Your ego (blinds you to your flaws)\n4. Instant gratification (destroys discipline)\n5. The wrong circle (people who keep you small)"},
                    {"type": "divider"},
                    {"type": "body", "text": "And sometimes:\n6. The version of yourself that's afraid to change.\n\nThat's the enemy Chanakya would tell you\nto defeat first."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "mirror dark reflection confrontation",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "HOW TO HANDLE OPPOSITION",
                "content": [
                    {"type": "body", "text": "Chanakya's playbook for modern opposition:\n\n— Don't react emotionally. Respond strategically.\n— Keep enemies close enough to watch, far enough to be safe.\n— Never fight a battle publicly that can be won privately.\n— Let your success be your loudest response.\n— The best revenge is a life they can't ignore."},
                    {"type": "divider"},
                    {"type": "body", "text": "A man who wastes energy on enemies\nhas none left for his mission."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "warrior standing alone dark dawn strategic",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Know your enemy.\nDefeat yourself first.\nThe rest becomes easy."},
                    {"type": "body", "text": "Chanakya never lost a battle.\nBecause he never entered one unprepared."},
                    {"type": "cta_text", "text": "Save this. Study it. Apply it.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Before you start a journey, know who your enemy is.' — Chanakya\n\nYour biggest enemy isn't a person. It's distraction, comfort, and ego.\n\nReal enemies: your phone (steals time), comfort zone (kills growth), ego (blinds you), instant gratification (destroys discipline), the wrong circle.\n\nChanakya's response playbook: Don't react emotionally. Never fight publicly what can be won privately. Let success be your loudest response.\n\nKnow your enemy. Defeat yourself first. The rest becomes easy.\n\n#mensrise",
        "hashtags": "#chanakya #enemies #chanakyaxmodernman #mensrise #strategy #selfmastery #wisdom #indianwisdom #discipline #mindset"
    },
    {
        "id": "Q-05",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Self-Control",
        "music": "Deuter — Earth Blue (meditative)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "ancient yogi meditation dark powerful",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'He who cannot control himself\ncannot control others.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Before you lead a team, a family,\nor a movement —\nlearn to lead yourself."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "still flame dark wind candle unmoving",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SIX ENEMIES WITHIN",
                "content": [
                    {"type": "body", "text": "Chanakya identified six internal enemies:\n\n1. Kama (lust/desire) — chasing pleasure without purpose\n2. Krodha (anger) — reacting before thinking\n3. Lobha (greed) — never having enough\n4. Moha (attachment) — clinging to what should be released\n5. Mada (pride) — believing you're above consequences\n6. Matsarya (envy) — measuring your life against others"},
                    {"type": "divider"},
                    {"type": "body", "text": "Master these six,\nand the external world\nbecomes manageable."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phone dopamine dark addictive scroll",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "MODERN SELF-CONTROL FAILURES",
                "content": [
                    {"type": "body", "text": "In 2024, the average man:\n\n— Picks up his phone 96 times a day\n— Watches 2+ hours of content he won't remember\n— Makes financial decisions based on emotion\n— Eats to cope, not to fuel\n— Says 'I'll start tomorrow' and means 'I'll start never'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya ruled an empire with no phone.\nYou can't rule your own morning routine.\n\nThe difference isn't intelligence.\nIt's discipline."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "spartan training dark disciplined simple",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILDING SELF-CONTROL",
                "content": [
                    {"type": "body", "text": "Start here:\n\n— Wake up at the same time every day (non-negotiable)\n— One hard thing before 9 AM\n— Say 'no' to one thing today that you usually say 'yes' to\n— 24-hour rule before any big decision\n— Evening review: Did I control myself or did impulse control me?"},
                    {"type": "divider"},
                    {"type": "body", "text": "Self-control is a muscle.\nIt atrophies without use\nand strengthens with practice.\nStart small. Be consistent."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "disciplined monk dark dawn simple powerful",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Master yourself.\nEverything else follows."},
                    {"type": "body", "text": "Chanakya's greatest victory wasn't over an enemy kingdom.\nIt was over his own desires.\nThat's what made him unstoppable."},
                    {"type": "cta_text", "text": "Save this. Practice one rule this week.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'He who cannot control himself cannot control others.' — Chanakya\n\nChanakya identified six internal enemies: desire, anger, greed, attachment, pride, envy. Master these, and the external world becomes manageable.\n\nIn 2024, the average man picks up his phone 96 times a day, watches 2+ hours he won't remember, and says 'I'll start tomorrow' meaning never.\n\nChanakya ruled an empire with no phone. You can't rule your morning routine. The difference isn't intelligence. It's discipline.\n\nMaster yourself. Everything else follows.\n\n#mensrise",
        "hashtags": "#chanakya #selfcontrol #chanakyaxmodernman #mensrise #discipline #wisdom #mastery #sixenemies #indianwisdom #mindset"
    },
    {
        "id": "Q-06",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Education",
        "music": "Debashish Bhattacharya — Slide Guitar Raga",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "ancient library scrolls dark lamp",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Education is the best friend.\nAn educated person\nis respected everywhere.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "But education and a degree\nare not the same thing."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "ancient gurukul dark wise teacher",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT CHANAKYA MEANT",
                "content": [
                    {"type": "body", "text": "Chanakya's education meant:\n— Understanding human nature\n— Learning strategy and negotiation\n— Studying history to avoid repeating mistakes\n— Building practical skills, not just theory\n— Knowing yourself deeply"},
                    {"type": "divider"},
                    {"type": "body", "text": "Modern education means:\n— Memorize. Exam. Forget. Repeat.\n— Degree. Job. EMI. Retire.\n\nChanakya would fail your exam.\nBut he'd build an empire with the question paper."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "books vs phone screen dark choice",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "REAL EDUCATION IN 2024",
                "content": [
                    {"type": "body", "text": "Real education today:\n\n— Read 1 book a month (not reels, books)\n— Learn a skill that pays without a boss\n— Study psychology (understand people = understand power)\n— Learn financial literacy (schools don't teach it)\n— Study failure (your own and others')"},
                    {"type": "divider"},
                    {"type": "body", "text": "The most dangerous man in any room\nis not the strongest.\nIt's the one who never stops learning."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty classroom dark vs full library",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE SECURITY OF KNOWLEDGE",
                "content": [
                    {"type": "body", "text": "Chanakya said:\n'Knowledge is the only treasure\nthat cannot be stolen.'\n\nJobs can be taken.\nMoney can be lost.\nStatus can be stripped.\n\nBut what you know — what you truly understand —\nstays with you in every storm."},
                    {"type": "divider"},
                    {"type": "body", "text": "Invest in your mind\nthe way you invest in your career.\nThe returns are permanent."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man reading dark lamp light peaceful",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Never stop learning.\nYour degree ends.\nYour education shouldn't."},
                    {"type": "body", "text": "Start this week: Pick one book.\nOne topic. One skill.\nThat's your real degree."},
                    {"type": "cta_text", "text": "Save this. Invest in your mind.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Education is the best friend. An educated person is respected everywhere.' — Chanakya\n\nBut education and a degree are not the same thing.\n\nChanakya's education: understanding people, strategy, history, self-knowledge. Modern education: memorize, exam, forget, repeat.\n\nReal education today: 1 book a month, a skill that pays without a boss, financial literacy, psychology.\n\n'Knowledge is the only treasure that cannot be stolen.' Jobs can go. Money can vanish. But what you truly understand stays forever.\n\nNever stop learning. Your degree ends. Your education shouldn't.\n\n#mensrise",
        "hashtags": "#chanakya #education #chanakyaxmodernman #mensrise #learning #wisdom #knowledge #indianwisdom #books #growth"
    },
    {
        "id": "Q-07",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Family",
        "music": "A.R. Rahman — Tere Bina (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "joint family silhouette dark warm home",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'A person should not be\ntoo honest.\nStraight trees are cut first\nand honest people are\ntaken advantage of first.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Even in family.\nEspecially in family."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "family dinner table dark warm but tense",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "DUTY vs IDENTITY",
                "content": [
                    {"type": "body", "text": "In India, family means:\n— Your dreams come second\n— Your boundaries are 'selfish'\n— Your career is their decision\n— Your marriage is their project\n— Your money is their right"},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya valued duty.\nBut he also knew:\nA man who loses himself to duty\nis useless to everyone.\nIncluding his family."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man between two worlds dark torn",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MODERN FAMILY TRAP",
                "content": [
                    {"type": "body", "text": "The Indian man is trapped between:\n\n— Respecting elders AND having boundaries\n— Supporting family AND having his own life\n— Being a good son AND being his own person\n— Family expectations AND personal happiness\n— Tradition AND progress"},
                    {"type": "divider"},
                    {"type": "body", "text": "The answer isn't choosing one over the other.\nIt's learning to hold both.\nWith wisdom. Not guilt."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "family tree roots dark artistic",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA'S FAMILY BALANCE",
                "content": [
                    {"type": "body", "text": "Chanakya's approach:\n\n— Protect your family fiercely, but don't let them control your destiny\n— Give generously, but not at the cost of your survival\n— Respect parents, but think for yourself\n— Keep family close, but maintain your inner fortress\n— Love without losing yourself in the loving"},
                    {"type": "divider"},
                    {"type": "body", "text": "Family is your root.\nBut even trees need space to grow."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "ancient tree dark strong roots golden light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Honor your roots.\nBut don't let them\nkeep you underground."},
                    {"type": "body", "text": "You can love your family\nand still choose your own path.\nBoth are possible. Both are necessary."},
                    {"type": "cta_text", "text": "Save this. It's the hardest lesson for Indian men.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Straight trees are cut first and honest people are taken advantage of first.' — Chanakya. Even in family.\n\nIn India, family means your dreams come second, your boundaries are 'selfish,' your money is their right.\n\nChanakya valued duty. But he knew: a man who loses himself to duty is useless to everyone. Including his family.\n\nProtect family fiercely, but don't let them control your destiny. Love without losing yourself in the loving.\n\nHonor your roots. But don't let them keep you underground.\n\n#mensrise",
        "hashtags": "#chanakya #family #chanakyaxmodernman #mensrise #indianfamily #duty #boundaries #wisdom #indianwisdom #identity"
    },
    {
        "id": "Q-08",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Friendship",
        "music": "Hariprasad Chaurasia — Flute Meditation",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "two warriors dark ancient brotherhood",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Do not put your trust\nin a bad companion\nnor even trust\nan ordinary friend.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Your circle determines your ceiling.\nChoose it like your life depends on it.\nBecause it does."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "five fingers hand dark powerful",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FIVE TYPES OF FRIENDS",
                "content": [
                    {"type": "body", "text": "Chanakya identified:\n\n1. The Opportunist — here for what you can give\n2. The Flatterer — agrees with everything (dangerous)\n3. The Fair-Weather — vanishes when storms come\n4. The Competitor — disguised as a friend, wants you to fail\n5. The True Friend — tells hard truths, stays in hard times"},
                    {"type": "divider"},
                    {"type": "body", "text": "Most men have 20 of the first four.\nAnd zero of the fifth.\n\nFind the fifth. Release the rest."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "campfire dark night two friends talking",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "HOW TO FIND YOUR CIRCLE",
                "content": [
                    {"type": "body", "text": "A true friend:\n— Tells you what you need to hear, not what you want\n— Celebrates your success without envy\n— Shows up in your failure without judgment\n— Keeps your secrets like his own\n— Pushes you to grow, not to stay comfortable"},
                    {"type": "divider"},
                    {"type": "body", "text": "And most importantly:\nA true friend makes you a better man.\nNot just a more entertained one."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "pruning garden dark selective growth",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE HARD TRUTH",
                "content": [
                    {"type": "body", "text": "Outgrowing friends is not betrayal.\nIt's evolution.\n\nThe friends who:\n— Mock your ambition\n— Enable your worst habits\n— Only call when they need something\n— Make you feel small for growing\n\n...are not friends.\nThey are comfortable anchors."},
                    {"type": "divider"},
                    {"type": "body", "text": "Cutting anchors hurts.\nBut staying tethered\nwill hurt more."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "warriors circle dark strategic bond",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Choose your circle.\nProtect your circle.\nBecome the friend\nyou wish you had."},
                    {"type": "body", "text": "You are the average of the 5 people\nyou spend the most time with.\nChoose wisely."},
                    {"type": "cta_text", "text": "Tag someone who makes you better.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Do not put your trust in a bad companion nor even trust an ordinary friend.' — Chanakya\n\nYour circle determines your ceiling.\n\nFive types of friends: the opportunist, the flatterer, the fair-weather, the competitor, and the true friend. Most men have 20 of the first four and zero of the fifth.\n\nOutgrowing friends isn't betrayal. It's evolution. Friends who mock your ambition and enable your worst habits are comfortable anchors. Cutting them hurts. Staying tethered hurts more.\n\nChoose your circle. Become the friend you wish you had.\n\n#mensrise",
        "hashtags": "#chanakya #friendship #chanakyaxmodernman #mensrise #circle #wisdom #brotherhood #indianwisdom #growth #realtalk"
    },
    {
        "id": "Q-09",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Power",
        "music": "Hans Zimmer — Gladiator Main Theme",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "throne room dark empty shadows",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'The biggest guru-mantra is:\nnever share your secrets\nwith anybody.\nIt will destroy you.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "Real power is invisible.\nThe man who needs to show power\nhas already lost it."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "puppet strings dark hands control",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "VISIBLE vs INVISIBLE POWER",
                "content": [
                    {"type": "body", "text": "Visible power: Titles, cars, followers, loud voices.\nInvisible power: Knowledge, patience, relationships, timing."},
                    {"type": "divider"},
                    {"type": "body", "text": "Chanakya never sat on the throne.\nHe put others on it.\nAnd controlled the empire from the shadows.\n\nBecause the most powerful person in the room\nis rarely the one everyone's looking at.\nIt's the one everyone's listening to."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "modern boardroom dark power dynamics",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "MODERN POWER MOVES",
                "content": [
                    {"type": "body", "text": "Chanakya's power principles, modernized:\n\n1. Information is power. Know more than you reveal.\n2. Timing is power. The right move at the wrong time is the wrong move.\n3. Patience is power. Let others rush and make mistakes.\n4. Network is power. It's not what you know — it's who trusts you.\n5. Restraint is power. The ability to NOT react is the greatest weapon."},
                    {"type": "divider"},
                    {"type": "body", "text": "Power is not about domination.\nIt's about strategic positioning."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "chess endgame dark strategic pieces",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE POWER WARNING",
                "content": [
                    {"type": "body", "text": "Chanakya also warned:\n\n'Power intoxicates.\nBut only the weak get drunk.'\n\nPower without character destroys the holder.\nPower without purpose destroys others.\nPower without wisdom destroys everything."},
                    {"type": "divider"},
                    {"type": "body", "text": "Seek power to serve. Not to rule.\nThat's the difference between a king\nand a tyrant."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "wise man shadow dark powerful light behind",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Real power doesn't announce itself.\nIt doesn't need to.\nYou feel it when it enters the room."},
                    {"type": "body", "text": "Build power through knowledge, restraint, and character.\nThe rest is noise."},
                    {"type": "cta_text", "text": "Save this. Study power. Use it wisely.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'The biggest guru-mantra is: never share your secrets with anybody.' — Chanakya\n\nReal power is invisible. Chanakya never sat on the throne. He put others on it and controlled the empire from the shadows.\n\nModern power: Information. Timing. Patience. Network. Restraint. The ability to NOT react is the greatest weapon.\n\nBut Chanakya warned: 'Power intoxicates. Only the weak get drunk.' Power without character destroys. Seek power to serve, not to rule.\n\nReal power doesn't announce itself. You feel it when it enters the room.\n\n#mensrise",
        "hashtags": "#chanakya #power #chanakyaxmodernman #mensrise #strategy #wisdom #leadership #indianwisdom #invisible #influence"
    },
    {
        "id": "Q-10",
        "series": "Chanakya x Modern Man",
        "series_code": "Q",
        "title": "On Legacy",
        "music": "A.R. Rahman — Vande Mataram (orchestral)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "ancient monument dark eternal timeless",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "CHANAKYA x MODERN MAN",
                "content": [
                    {"type": "headline", "text": "'Once you start a working\non something,\ndon't be afraid of failure\nand don't abandon it.'"},
                    {"type": "body", "text": "— Chanakya"},
                    {"type": "divider"},
                    {"type": "body", "text": "What will you leave behind\nwhen the noise stops?"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "chanakya statue dark historical powerful",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "CHANAKYA'S LEGACY",
                "content": [
                    {"type": "body", "text": "Chanakya left behind:\n— The Arthashastra (a masterwork on governance)\n— The Maurya Empire (unified India for the first time)\n— A philosophy that outlasted empires\n— Not wealth, not buildings — IDEAS."},
                    {"type": "divider"},
                    {"type": "body", "text": "He died in a mud hut.\nWith nothing material.\nBut 2,300 years later,\nyou're reading his words on a phone screen.\n\nThat's legacy."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "gravestone dark simple unnamed",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "YOUR LEGACY — THE HARD QUESTION",
                "content": [
                    {"type": "body", "text": "If you died tomorrow:\n\n— What would people say at your funeral?\n— Would they talk about your salary or your character?\n— Would they remember your car or your kindness?\n— Would your children know who you really were?\n— Would anyone's life be better because you lived?"},
                    {"type": "divider"},
                    {"type": "body", "text": "Legacy is not what you leave TO people.\nIt's what you leave IN people."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father teaching son dark warm golden",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILDING YOUR LEGACY",
                "content": [
                    {"type": "body", "text": "You don't need to change the world.\nYou need to change your world:\n\n— Raise children who don't need therapy to recover from their childhood\n— Build something that serves people beyond yourself\n— Be remembered for how you made people feel\n— Pass on wisdom, not just wealth\n— Leave people better than you found them"},
                    {"type": "divider"},
                    {"type": "body", "text": "The best legacy is a life lived honestly.\nEverything else is just decoration."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "eternal flame dark monument golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Your legacy is being written\nright now.\nIn every choice.\nEvery word.\nEvery act of courage."},
                    {"type": "body", "text": "Make it one worth reading\n2,300 years from now."},
                    {"type": "cta_text", "text": "This is Chanakya x Modern Man.\nSave the series. Study it. Live it.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "'Don't be afraid of failure and don't abandon it.' — Chanakya\n\nChanakya died in a mud hut with nothing material. 2,300 years later, you're reading his words on a phone screen. That's legacy.\n\nIf you died tomorrow: Would they remember your car or your kindness? Would your children know who you really were?\n\nLegacy is not what you leave TO people. It's what you leave IN people.\n\nRaise children who don't need therapy to recover from their childhood. Pass on wisdom, not just wealth. Leave people better than you found them.\n\nYour legacy is being written right now.\n\n#mensrise",
        "hashtags": "#chanakya #legacy #chanakyaxmodernman #mensrise #purpose #wisdom #indianwisdom #meaning #life #heritage"
    },
    # =========================================================================
    # SERIES R: "Built Different" — Resilience and strength stories
    # =========================================================================
    {
        "id": "R-01",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Boy From The Village",
        "music": "A.R. Rahman — Rang De Basanti (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "village road dark dusty evening india",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "He left the village\nwith ₹500 and a dream\nthat nobody believed in."},
                    {"type": "divider"},
                    {"type": "body", "text": "They said he'd be back in a month.\nThat was 10 years ago."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "train platform dark indian small town",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FIRST DAY",
                "content": [
                    {"type": "body", "text": "He didn't know anyone in the city.\nHe didn't have a contact.\nHe shared a room with 6 men.\nHe ate rice and dal for 3 months straight.\nHe applied to 200 places before one said yes."},
                    {"type": "divider"},
                    {"type": "body", "text": "The city didn't welcome him.\nIt tested him.\nAnd every test asked the same question:\n'How badly do you want this?'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man working multiple jobs dark night city",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE GRIND NOBODY SAW",
                "content": [
                    {"type": "body", "text": "Nobody saw the nights he cried\nmissing home.\nNobody saw the meals he skipped\nto save ₹50.\nNobody saw the humiliation\nof being mocked for his accent.\nNobody saw the rejection letters.\nNobody saw the loneliness."},
                    {"type": "divider"},
                    {"type": "body", "text": "They only saw the result.\nAnd called it 'luck.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "city skyline dark night success story",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHERE HE IS NOW",
                "content": [
                    {"type": "body", "text": "He has a flat. A career. Respect.\nHe sends money home every month.\nHis mother's house has a new roof."},
                    {"type": "divider"},
                    {"type": "body", "text": "But late at night,\nhe still dreams of the village.\nThe mango tree. The open sky.\nThe simplicity he traded for survival.\n\nHe didn't just leave a village.\nHe left a version of himself\nhe'll never get back."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise village and city split dark golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "To every boy from a small town\nfighting in a big city:\nYour roots are not your limits.\nThey are your foundation."},
                    {"type": "body", "text": "You are built different.\nBecause you started from different."},
                    {"type": "cta_text", "text": "Tag someone who came from nothing\nand built something.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He left the village with ₹500 and a dream nobody believed in. They said he'd be back in a month. That was 10 years ago.\n\nNobody saw the nights he cried. The meals he skipped. The 200 rejections. The mocked accent. They only saw the result and called it 'luck.'\n\nHe has a flat now. A career. He sends money home. His mother's house has a new roof. But late at night, he still dreams of the village.\n\nTo every boy from a small town fighting in a big city: Your roots are not your limits. They're your foundation.\n\nYou are built different. Because you started from different.\n\n#mensrise",
        "hashtags": "#builtdifferent #smalltown #mensrise #village #city #grind #indianmen #hustle #resilience #roots"
    },
    {
        "id": "R-02",
        "series": "Built Different",
        "series_code": "R",
        "title": "The First Generation Graduate",
        "music": "Ludovico Einaudi — Fly",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "graduation cap dark dramatic simple",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "He was the first in his family\nto hold a degree."},
                    {"type": "divider"},
                    {"type": "body", "text": "His father couldn't read\nthe diploma.\nBut he held it like it was\nthe deed to a new world."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "boy studying under streetlight dark india",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE JOURNEY",
                "content": [
                    {"type": "body", "text": "No tuition teachers.\nNo AC room to study in.\nNo laptop until final year.\nTextbooks shared between 3 students.\nStudied under a streetlight\nbecause the electricity was out again."},
                    {"type": "divider"},
                    {"type": "body", "text": "He didn't have a 'study environment.'\nHe had a dream\nand a mother who said\n'padh le beta, meri zindagi badal dega.'\n(Study, son. You'll change my life.)"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "classroom dark first generation lone student",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT NOBODY UNDERSTOOD",
                "content": [
                    {"type": "body", "text": "His classmates complained about professors.\nHe was grateful to be in the classroom.\n\nThey worried about placements.\nHe worried about whether his father\ncould survive another season of debt.\n\nThey had backup plans.\nHe was the plan.\nThe only plan his family had."},
                    {"type": "divider"},
                    {"type": "body", "text": "First-generation students\ndon't just carry books.\nThey carry generations."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father and son holding degree dark proud",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "THE MOMENT",
                "content": [
                    {"type": "body", "text": "Graduation day.\nHis father stood in the back.\nWearing his only good shirt.\nHands rough from decades of labor.\nEyes wet with something\nhe'd never admit was tears."},
                    {"type": "divider"},
                    {"type": "body", "text": "That degree wasn't paper.\nIt was proof.\nThat poverty is not a prison sentence.\nThat one generation can change\nthe trajectory of every generation after it."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "open book dark golden light education hope",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "If you're the first in your family\nto do something —\nanything —\nyou're not just built different.\nYou're building different."},
                    {"type": "body", "text": "For every generation that comes after you."},
                    {"type": "cta_text", "text": "Tag a first-generation achiever.\nThey deserve this recognition.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He was the first in his family to hold a degree. His father couldn't read the diploma. But he held it like it was the deed to a new world.\n\nNo tuition. No laptop. Textbooks shared between 3. Studied under a streetlight because electricity was out again.\n\nHis classmates had backup plans. He WAS the plan. The only plan his family had.\n\nGraduation day — his father in his only good shirt, eyes wet with something he'd never call tears. That degree wasn't paper. It was proof that poverty is not a prison sentence.\n\nIf you're the first to do something — you're building different.\n\n#mensrise",
        "hashtags": "#builtdifferent #firstgeneration #mensrise #education #graduate #indianmen #pride #poverty #change #generational"
    },
    {
        "id": "R-03",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Man Who Started Over At 35",
        "music": "Max Richter — Recomposed: Vivaldi Spring",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty road fresh start dark dawn",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "He lost everything at 35.\nAnd discovered\nthat 'everything' wasn't much\nto begin with."},
                    {"type": "divider"},
                    {"type": "body", "text": "So he started over.\nNot from zero.\nFrom experience."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man packing boxes dark empty room",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE LOST",
                "content": [
                    {"type": "body", "text": "The marriage ended.\nThe business failed.\nThe savings dried up.\nFriends turned into acquaintances.\nFamily whispered 'we told him so.'\n\n35 years old.\nBack at his parents' house.\nStaring at the ceiling of his childhood room."},
                    {"type": "divider"},
                    {"type": "body", "text": "Society says: 'By 35, you should have it figured out.'\nLife says: 'Sometimes 35 is where you start figuring it out.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man at desk new beginning dark morning",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE REBUILD",
                "content": [
                    {"type": "body", "text": "Day 1: Got out of bed. That was the win.\nMonth 1: Applied for jobs he thought were 'beneath him.' They weren't.\nMonth 3: Started therapy for the first time.\nMonth 6: Found work. Not dream work. Real work.\nYear 1: Paid off one debt.\nYear 2: Started smiling without forcing it."},
                    {"type": "divider"},
                    {"type": "body", "text": "The comeback was not glamorous.\nIt was slow, ugly, and invisible.\nBut it was real."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "phoenix metaphor dark rising embers",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE TRUTH ABOUT STARTING OVER",
                "content": [
                    {"type": "body", "text": "Starting over at 35 means:\n— You know what doesn't work (that's priceless)\n— You've lost the need to impress people\n— You value peace over status\n— You choose differently because you've paid the price of wrong choices\n— You're not naive. You're battle-tested."},
                    {"type": "divider"},
                    {"type": "body", "text": "35 is not too late.\n45 is not too late.\n55 is not too late.\nThe only 'too late' is never."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "new road dark golden sunrise ahead",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "It's never too late\nto become the man\nyou were supposed to be."},
                    {"type": "body", "text": "Your age is not a deadline.\nIt's a starting line.\nWith better shoes this time."},
                    {"type": "cta_text", "text": "Share this with someone who needs\npermission to start over.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He lost everything at 35. Marriage. Business. Savings. Friends. Back at his parents' house, staring at his childhood ceiling.\n\nSociety says by 35 you should have it figured out. Life says sometimes 35 is where you start figuring it out.\n\nDay 1: Got out of bed. That was the win. Month 3: Therapy for the first time. Year 2: Started smiling without forcing it.\n\nStarting over at 35 means you know what doesn't work. You value peace over status. You're not naive — you're battle-tested.\n\nIt's never too late to become the man you were supposed to be.\n\n#mensrise",
        "hashtags": "#builtdifferent #startover #mensrise #resilience #comeback #35 #secondchance #mensmentalhealth #growth #neverbegginning"
    },
    {
        "id": "R-04",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Night Shift Father",
        "music": "Ólafur Arnalds — Eulogy For Evolution",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "factory night shift dark lights industrial",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "He works while\nthe world sleeps.\nSo his family can sleep\nwhile the world works."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody makes reels about him.\nBut he's the backbone of a home\nthat doesn't know how close it came to breaking."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man leaving house dark 3am quiet street",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HIS NIGHT",
                "content": [
                    {"type": "body", "text": "10:00 PM: Tucks his daughter in.\n10:30 PM: Puts on his uniform.\n11:00 PM: Arrives at the factory/hospital/warehouse.\n6:00 AM: Comes home.\n6:30 AM: Makes chai before his wife wakes up.\n7:00 AM: Drops the kids at school.\n8:00 AM: Finally sleeps.\n2:00 PM: Wakes up. Helps with homework."},
                    {"type": "divider"},
                    {"type": "body", "text": "He hasn't slept more than 5 hours\nin 3 years.\nBut his daughter has never missed a meal."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "tired man dark circles exhausted but smiling",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE GIVES UP",
                "content": [
                    {"type": "body", "text": "He gives up:\n— His health (body isn't meant for 3 AM shifts)\n— His social life (when do you see friends?)\n— His sleep (the most basic human need)\n— Weekend mornings (he's recovering)\n— His youth (he looks 40 at 32)"},
                    {"type": "divider"},
                    {"type": "body", "text": "All so his kids can say:\n'We never lacked anything.'\nWithout knowing what it cost."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "child sleeping peaceful dark room secure",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE INVISIBLE HERO",
                "content": [
                    {"type": "body", "text": "His children will grow up\nand build careers in AC offices.\nThey'll complain about 9-to-5.\nThey'll post about 'work-life balance.'\n\nAnd they may never know\nthat balance was a luxury\ntheir father couldn't afford."},
                    {"type": "divider"},
                    {"type": "body", "text": "That's the deal.\nFathers give.\nChildren receive.\nAnd the receipt is invisible."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise factory shift change dark golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "To every night shift father:\nYour sacrifice is not invisible.\nWe see you.\nAnd so will they. Someday."},
                    {"type": "body", "text": "The world runs on the backs of men\nwho work while it sleeps.\nRespect them."},
                    {"type": "cta_text", "text": "Tag a father who works nights.\nHe deserves this.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He works while the world sleeps. So his family can sleep while the world works.\n\n10 PM: Tucks his daughter in. 11 PM: Factory shift. 6 AM: Home. Makes chai. Drops kids at school. 8 AM: Sleeps. 2 PM: Homework.\n\nHe hasn't slept more than 5 hours in 3 years. But his daughter has never missed a meal.\n\nHis children will grow up and complain about 9-to-5. They may never know that work-life balance was a luxury their father couldn't afford.\n\nTo every night shift father: Your sacrifice is not invisible. We see you.\n\n#mensrise",
        "hashtags": "#builtdifferent #nightshift #mensrise #father #sacrifice #workingclass #indianmen #fatherhood #grind #respect"
    },
    {
        "id": "R-05",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Immigrant's First Winter",
        "music": "Hans Zimmer — Mountains (Interstellar)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "snowy city street alone dark cold",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "His first winter abroad,\nhe didn't own a proper jacket."},
                    {"type": "divider"},
                    {"type": "body", "text": "He wore three t-shirts under a thin hoodie\nand told his mother the weather was 'nice.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty dorm room dark foreign country",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FIRST MONTH",
                "content": [
                    {"type": "body", "text": "He couldn't cook. He learned.\nHe couldn't do laundry. He learned.\nHe couldn't navigate. He got lost 50 times.\nHe couldn't understand accents. He nodded and smiled.\nHe couldn't sleep. He stared at the ceiling\nand counted the days since he last heard Hindi."},
                    {"type": "divider"},
                    {"type": "body", "text": "Independence is glamorous in movies.\nIn real life, it's eating burnt rice\nin a cold room\nwhile pretending this is what you wanted."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "grocery store foreign aisle dark alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE DOESN'T POST",
                "content": [
                    {"type": "body", "text": "Instagram: Snow! New city! So beautiful!\nReality: He cried in the bathroom.\n\nInstagram: Home-cooked meal! Adulting!\nReality: He called his mom to ask how to make dal.\n\nInstagram: Library grind! Dream university!\nReality: He's the only brown face in the room\nand nobody knows his name."},
                    {"type": "divider"},
                    {"type": "body", "text": "Behind every 'living the dream' post\nis a man questioning\nif the dream was worth the price."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man video calling family dark warm phone glow",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "WHAT KEEPS HIM GOING",
                "content": [
                    {"type": "body", "text": "The 5-minute video call with family.\nThe one friend from back home who texts 'kaise hai bhai?'\nThe masala from mom's last care package.\nThe promise he made to himself\non the flight over:\n'I will not let this be for nothing.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "And so he survives the winter.\nAnd the next one.\nAnd the next.\nUntil survival starts feeling like living."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "spring after winter dark flowers light hope",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "To every man alone\nin a new country:\nThe winter ends.\nIt always ends.\nAnd you will be stronger\nthan the cold."},
                    {"type": "body", "text": "You are built different.\nBecause you chose the harder path\nso others wouldn't have to."},
                    {"type": "cta_text", "text": "Tag an immigrant brother.\nRemind him spring is coming.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "His first winter abroad, he didn't own a proper jacket. Three t-shirts under a hoodie. Told his mom the weather was 'nice.'\n\nHe couldn't cook, couldn't do laundry, couldn't sleep. Independence is glamorous in movies. In real life, it's burnt rice in a cold room.\n\nInstagram: Snow! So beautiful! Reality: He cried in the bathroom. Instagram: Dream university! Reality: He's the only brown face and nobody knows his name.\n\nBut the 5-minute video call, the friend who texts 'kaise hai bhai,' the promise on the flight — 'I will not let this be for nothing.'\n\nThe winter ends. It always does.\n\n#mensrise",
        "hashtags": "#builtdifferent #immigrant #mensrise #nri #abroad #winter #indianstudents #lonely #resilience #homesick"
    },
    {
        "id": "R-06",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Son Who Became The Father",
        "music": "Nils Frahm — Re",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "hospital corridor dark fluorescent lights",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "One day he was the son.\nThe next day,\nhe was the father."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because he had a child.\nBecause his father couldn't stand anymore."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old man in bed dark son standing beside",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHEN ROLES REVERSE",
                "content": [
                    {"type": "body", "text": "It starts small.\n'Beta, can you handle this bill?'\n'Beta, take me to the doctor.'\n'Beta, I forgot where I put...'\n\nThen one day you realize:\nYou're not just helping.\nYou're leading.\nThe man who raised you\nnow needs you to carry him."},
                    {"type": "divider"},
                    {"type": "body", "text": "And nobody teaches you\nhow to grieve someone who's still alive."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man feeding old father dark tender",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE WEIGHT",
                "content": [
                    {"type": "body", "text": "He manages:\n— His father's medicines and appointments\n— His mother's anxiety\n— His own family's needs\n— His job's demands\n— The financial pressure of care\n— The guilt of not doing enough"},
                    {"type": "divider"},
                    {"type": "body", "text": "He's 28. Or 32. Or 40.\nIt doesn't matter.\nWhen your parent needs you,\nyour age becomes irrelevant.\nYou just become the adult in the room."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father son old photo dark contrast",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE BEAUTIFUL PART",
                "content": [
                    {"type": "body", "text": "In caregiving, he discovers:\n\nThe father who never said 'I love you'\nnow holds his hand and doesn't let go.\n\nThe man who was strong as iron\nnow says 'thank you, beta' with wet eyes.\n\nThe wall between them — built by decades of silence —\ncrumbles when words stop mattering\nand presence becomes everything."},
                    {"type": "divider"},
                    {"type": "body", "text": "Sometimes the hardest season\nholds the deepest love."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "two hands holding dark old and young",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "To every son\nwho became the parent:\nYou didn't ask for this.\nBut you showed up anyway.\nThat's what being built different means."},
                    {"type": "body", "text": "It's okay to grieve what was.\nWhile honoring what is."},
                    {"type": "cta_text", "text": "Tag a son who carries this weight.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "One day he was the son. The next, the father. Not because he had a child. Because his father couldn't stand anymore.\n\nIt starts small: 'Beta, handle this bill.' Then you realize you're not helping — you're leading. The man who raised you now needs you to carry him.\n\nNobody teaches you how to grieve someone who's still alive.\n\nBut in caregiving, something beautiful happens. The father who never said 'I love you' now holds his hand. The wall between them crumbles when presence becomes everything.\n\nSometimes the hardest season holds the deepest love.\n\n#mensrise",
        "hashtags": "#builtdifferent #roleReversal #mensrise #caregiving #father #son #aging #indianfamily #love #strength"
    },
    {
        "id": "R-07",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Dropout Who Built An Empire",
        "music": "Hans Zimmer — Inception (Time)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty desk dropout dark dramatic",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "He dropped out.\nThey called him a failure.\nHe called it a head start."},
                    {"type": "divider"},
                    {"type": "body", "text": "In India, dropping out is a death sentence.\nUnless you make it a rebirth."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "garage startup dark simple workspace",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE UNCONVENTIONAL PATH",
                "content": [
                    {"type": "body", "text": "His family said: 'Log kya kahenge?'\nHis relatives said: 'Barbaad ho jayega.'\nHis friends said: 'Pagal hai.'\n\nHe said nothing.\nHe just worked.\n18 hours a day.\nFor years.\nWith no guarantee it would pay off."},
                    {"type": "divider"},
                    {"type": "body", "text": "The unconventional path has no syllabus.\nNo textbook. No answer key.\nJust you, your bet, and the void."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man failing trying again dark montage",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FAILURES NOBODY KNOWS",
                "content": [
                    {"type": "body", "text": "Before the success:\n— 3 businesses that failed\n— ₹12 lakh in debt at 24\n— Friends who stopped calling\n— A father who said 'I told you so'\n— 2 years where he earned ₹0\n— One night where he almost gave up for good"},
                    {"type": "divider"},
                    {"type": "body", "text": "The 'overnight success' took 7 years\nof invisible grinding.\nBut the world only sees the 8th year."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "office own company dark impressive night",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE LESSON",
                "content": [
                    {"type": "body", "text": "This isn't a story that says 'drop out.'\nIt's a story that says:\n\nThe path doesn't have to be straight\nfor the destination to be right.\n\nSome of the most successful men in India\ntook the route nobody approved of."},
                    {"type": "divider"},
                    {"type": "body", "text": "A degree is one door.\nDiscipline, courage, and relentless work\nare skeleton keys.\nThey open every door."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "empire built dark golden lights city",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Your path is yours.\nNobody else has to understand it.\nThey just have to watch you prove it."},
                    {"type": "body", "text": "Built different isn't about talent.\nIt's about not quitting when everyone says you should."},
                    {"type": "cta_text", "text": "Share this with someone on the unconventional path.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "He dropped out. They called him a failure. He called it a head start.\n\nBefore the success: 3 failed businesses, ₹12 lakh debt at 24, 2 years earning ₹0, one night where he almost gave up for good.\n\nThe 'overnight success' took 7 years. The world only sees year 8.\n\nThis isn't saying 'drop out.' It's saying: the path doesn't have to be straight for the destination to be right. A degree is one door. Discipline, courage, and relentless work are skeleton keys.\n\nYour path is yours. Nobody else has to understand it.\n\n#mensrise",
        "hashtags": "#builtdifferent #dropout #mensrise #unconventional #entrepreneur #indianstartup #resilience #grind #success #hustle"
    },
    {
        "id": "R-08",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Man Who Chose Therapy",
        "music": "Ólafur Arnalds — Near Light",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "therapy door opening dark light inside",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "The bravest thing he ever did\nwasn't the marathon.\nOr the startup.\nOr the move abroad."},
                    {"type": "divider"},
                    {"type": "body", "text": "It was sitting in a room\nand saying: 'I need help.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sitting in waiting room dark nervous",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE DECISION",
                "content": [
                    {"type": "body", "text": "He almost cancelled 3 times.\nHe sat in the parking lot for 20 minutes.\nHe told his friends he was 'at the gym.'\nHe thought: 'What if they think I'm crazy?'\nWhat if I'm not broken enough for this?'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Then he walked in.\nSat down.\nAnd for the first time in 30 years,\nsomeone asked 'how are you?'\nand waited for the real answer."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man talking honest dark warm safe space",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THERAPY GAVE HIM",
                "content": [
                    {"type": "body", "text": "In therapy, he discovered:\n\n— His anger was actually sadness wearing armor\n— His need to control everything came from childhood chaos\n— His workaholism was avoidance disguised as ambition\n— His inability to trust came from a betrayal he never processed\n— He was repeating his father's patterns without knowing it"},
                    {"type": "divider"},
                    {"type": "body", "text": "He didn't become a different person.\nHe became the person he always was\nbefore the world told him to hide."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man in mirror dark calm different",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE AFTER",
                "content": [
                    {"type": "body", "text": "After 6 months:\n— He sleeps without pills\n— He argues without destruction\n— He says 'I love you' without cringing\n— He cries without apologizing\n— He lost some friends (the ones who needed him broken)\n— He found himself (the version worth keeping)"},
                    {"type": "divider"},
                    {"type": "body", "text": "Therapy didn't fix him.\nIt gave him the tools to fix himself.\nEvery day. For the rest of his life."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise man peaceful dark calm golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Choosing therapy\nis not giving up.\nIt's choosing to fight\nwith the right weapons."},
                    {"type": "body", "text": "iCall: 9152987821\nVandrevala Foundation: 1860-2662-345\nBetterLyf: betterlyf.com"},
                    {"type": "cta_text", "text": "Share this. Normalize therapy for men.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "The bravest thing he ever did wasn't the marathon or the startup. It was sitting in a room and saying 'I need help.'\n\nHe almost cancelled 3 times. Sat in the parking lot for 20 minutes. Told friends he was 'at the gym.'\n\nIn therapy, he discovered: his anger was sadness in armor. His workaholism was avoidance. He was repeating his father's patterns.\n\nAfter 6 months: sleeps without pills, cries without apologizing, says 'I love you' without cringing.\n\nChoosing therapy isn't giving up. It's choosing to fight with the right weapons.\n\n#mensrise",
        "hashtags": "#builtdifferent #therapy #mensrise #mentalhealth #mensmentalhealth #brave #healing #counseling #change #growth"
    },
    {
        "id": "R-09",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Brother Who Stayed Sober",
        "music": "Sigur Rós — Glósóli",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "glass of water dark bar counter choice",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "1,460 days sober.\nNobody threw him a party.\nNobody gave him a trophy.\nHe just woke up.\nAnd chose not to drink.\nAgain."},
                    {"type": "divider"},
                    {"type": "body", "text": "That's 1,460 acts of courage\nin a world that celebrates 'cheers.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "broken bottle dark floor aftermath",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE BEFORE",
                "content": [
                    {"type": "body", "text": "Before sobriety:\n— He woke up not remembering the night\n— He said things sober-him would hate\n— He drove home when he shouldn't have\n— He hit someone he loved\n— He promised 'never again' 100 times\n— He lost count of what he'd lost"},
                    {"type": "divider"},
                    {"type": "body", "text": "The bottom isn't a place.\nIt's the moment you realize:\n'If I don't stop,\nI won't have anything left to lose.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sitting in AA meeting circle dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FIGHT",
                "content": [
                    {"type": "body", "text": "Day 1: Hell.\nWeek 1: Worse.\nMonth 1: Friends stopped inviting him out.\nMonth 3: 'Ek drink se kya hoga?' (Just one drink, what's the harm?)\nMonth 6: He realized: nobody understands\nwhat it takes to say 'no'\nwhen your whole body screams 'yes.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Sobriety isn't one decision.\nIt's a decision you make\nevery hour of every day.\nEspecially on the bad ones."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "sunrise peaceful clear morning dark to light",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "THE AFTER",
                "content": [
                    {"type": "body", "text": "What sobriety gave him:\n— Mornings without shame\n— Relationships without destruction\n— A body that works again\n— Emotions he can actually feel (the good AND the bad)\n— The respect of the one person who matters: himself"},
                    {"type": "divider"},
                    {"type": "body", "text": "He's not 'fixed.'\nHe's fighting. Every day.\nAnd winning. Every day.\n\nThat's what built different looks like."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "clear water glass sunrise golden light",
                "bg_style": "brightness(0.3) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "To every man fighting addiction:\nEvery sober day is a victory.\nEven the ones that don't feel like it."},
                    {"type": "body", "text": "De-addiction Helpline: 1800-11-0031 (toll-free)\nNIMHANS: 080-46110007\nAA India: aa.org.in"},
                    {"type": "cta_text", "text": "Share this with someone fighting the battle.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "1,460 days sober. Nobody threw a party. He just woke up and chose not to drink. Again. 1,460 acts of courage.\n\nBefore: waking up not remembering, saying things sober-him would hate, hitting someone he loved, promising 'never again' 100 times.\n\nDay 1: Hell. Month 3: 'Ek drink se kya hoga?' Nobody understands what it takes to say 'no' when your body screams 'yes.'\n\nSobriety gave him: mornings without shame, relationships without destruction, the respect of himself.\n\nEvery sober day is a victory. Even the ones that don't feel like it.\n\n#mensrise",
        "hashtags": "#builtdifferent #sobriety #mensrise #addiction #recovery #sober #alcohol #strength #fight #healing"
    },
    {
        "id": "R-10",
        "series": "Built Different",
        "series_code": "R",
        "title": "The Comeback",
        "music": "Hans Zimmer — S.T.A.Y. (Interstellar)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "boxing ring dark spotlight standing up",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "BUILT DIFFERENT",
                "content": [
                    {"type": "headline", "text": "You're not done yet."},
                    {"type": "divider"},
                    {"type": "body", "text": "You've been knocked down.\nMaybe more than once.\nBut the round isn't over.\nAnd you're still standing."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man getting up from floor dark powerful",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT A COMEBACK LOOKS LIKE",
                "content": [
                    {"type": "body", "text": "A comeback doesn't look like a movie montage.\n\nIt looks like:\n— Getting out of bed when you have no reason to\n— Applying for the 50th job after 49 rejections\n— Going to therapy when your ego says don't\n— Eating a proper meal after weeks of not caring\n— Saying 'I'm not okay' for the first time"},
                    {"type": "divider"},
                    {"type": "body", "text": "Small. Ugly. Invisible.\nBut every single one of those moments\nis a man choosing to live. Again."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "dark tunnel light at end dramatic",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "YOUR COMEBACK STARTS NOW",
                "content": [
                    {"type": "body", "text": "Not next Monday.\nNot next month.\nNot when conditions are perfect.\nNow.\n\nWith whatever you have.\nFrom wherever you are.\nIn whatever state you're in."},
                    {"type": "divider"},
                    {"type": "body", "text": "The man who starts from rock bottom\nhas one advantage nobody else has:\nNothing left to lose.\nAnd that makes him the most dangerous man\nin any room."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "forge fire dark metal being shaped",
                "bg_style": "brightness(0.2) saturate(0.4)",
                "label": "THE FORGE",
                "content": [
                    {"type": "body", "text": "Steel is made in fire.\nDiamonds are made under pressure.\nAnd the strongest men?\nThey're made in the moments\nwhere giving up was easier\nthan getting up.\n\nBut they got up anyway."},
                    {"type": "divider"},
                    {"type": "body", "text": "Your pain is not your punishment.\nIt's your preparation.\nFor a version of yourself\nthat wouldn't exist without the fire."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man standing sunrise powerful silhouette golden",
                "bg_style": "brightness(0.3) saturate(0.6)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "You. Are. Not. Done. Yet."},
                    {"type": "body", "text": "The comeback is always stronger\nthan the setback.\nYou just have to start.\nOne step. One day. One more try."},
                    {"type": "cta_text", "text": "Share this with someone who needs\nto hear they're not finished.\n\nFollow @mensrise.in\nYour story isn't over."}
                ],
                "source": ""
            }
        ],
        "caption": "You're not done yet.\n\nA comeback doesn't look like a movie. It looks like getting out of bed when you have no reason to. Applying for the 50th job. Going to therapy when your ego says don't. Saying 'I'm not okay' for the first time.\n\nSmall. Ugly. Invisible. But every one of those moments is a man choosing to live. Again.\n\nSteel is made in fire. The strongest men are made in moments where giving up was easier than getting up. But they got up anyway.\n\nYour pain is not punishment. It's preparation.\n\nYou. Are. Not. Done. Yet.\n\n#mensrise",
        "hashtags": "#builtdifferent #comeback #mensrise #resilience #strength #motivation #neverquit #mensmentalhealth #fighting #hope"
    },
    # =========================================================================
    # SERIES S: "The Father You Never Understood" — Realization posts about fathers
    # =========================================================================
    {
        "id": "S-01",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Never Said He Was Tired",
        "music": "A.R. Rahman — Maa Tujhe Salaam (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "father silhouette door coming home dark evening",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "Your father came home\nevery day.\nSmiled.\nAsked about your homework.\nYou never once asked\nabout his day."},
                    {"type": "divider"},
                    {"type": "body", "text": "Neither did anyone else."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "tired man desk dark night work lamp",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS",
                "content": [
                    {"type": "stat_block", "text": "72% of fathers feel emotionally invisible at home"},
                    {"type": "stat_block", "text": "Indian fathers work an average of 54 hours per week"},
                    {"type": "stat_block", "text": "83% of fathers have never been asked 'are you okay?' by their children"}
                ],
                "source": "Source: Pew Research Center 2023"
            },
            {
                "type": "body",
                "bg_keyword": "man eating alone late night kitchen dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "DROWNING QUIETLY",
                "content": [
                    {"type": "body", "text": "He ate last. Slept least.\nWorried most.\nAnd called it 'nothing, just tired.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "He wasn't tired.\nHe was drowning.\nBut drowning quietly —\nbecause loud drowning\nwould scare the kids."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "young father holding baby black and white photo",
                "bg_style": "brightness(0.2) saturate(0.2)",
                "label": "THE REALIZATION",
                "content": [
                    {"type": "body", "text": "The first time you realize\nyour father was just a man —\nyounger than you are now\nwhen he had you —"},
                    {"type": "divider"},
                    {"type": "body", "text": "carrying a world he never signed up for.\nAnd never once\nasking for credit."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "phone call warm light hands dark background",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Call your father.\nNot tomorrow.\nNow."},
                    {"type": "body", "text": "He spent decades asking\nif you were okay.\nIt's your turn to ask."},
                    {"type": "cta_text", "text": "Save this. Share it with someone\nwho still has time to make that call.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Your father came home every day. Smiled. Asked about your homework.\n\nYou never once asked about his day. Neither did anyone else.\n\n72% of fathers feel emotionally invisible at home. Indian fathers work an average of 54 hours a week. 83% of fathers have never been asked 'are you okay?' by their children.\n\nHe ate last. Slept least. Worried most. And called it 'nothing, just tired.'\n\nHe wasn't tired. He was drowning. But drowning quietly — because loud drowning would scare the kids.\n\nThe first time you realize your father was just a man — younger than you are now when he had you — carrying a world he never signed up for. And never once asking for credit.\n\nCall your father. Not tomorrow. Now.\n\n#mensrise",
        "hashtags": "#fathersday #dad #father #indiandad #mensrise #familylove #gratitude #realmen #fatherhood #respect"
    },
    {
        "id": "S-02",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "His Dreams Died So Yours Could Live",
        "music": "Arijit Singh — Tu Hi Hai",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "old guitar dusty corner dark forgotten",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "Your father had dreams too.\nBefore he became 'your father,'\nhe was a man with ambitions.\nA boy with a future."},
                    {"type": "divider"},
                    {"type": "body", "text": "Then you were born.\nAnd his future became yours."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "crumpled paper dark desk dreams abandoned",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE SACRIFICE",
                "content": [
                    {"type": "stat_block", "text": "67% of Indian fathers gave up personal career goals for family stability"},
                    {"type": "stat_block", "text": "Only 12% of Indian fathers pursued their original passion"},
                    {"type": "stat_block", "text": "The rest became whatever paid the bills — and smiled about it"}
                ],
                "source": "Source: National Family Health Survey India"
            },
            {
                "type": "body",
                "bg_keyword": "man at office window dark thinking distant",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE GAVE UP",
                "content": [
                    {"type": "body", "text": "He wanted to be a musician.\nAn engineer. A writer.\nBut the EMI was due.\nSchool fees were due.\nYour mother needed support."},
                    {"type": "divider"},
                    {"type": "body", "text": "So he became\nwhatever paid the bills.\nAnd smiled about it."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man late night dark window moonlight alone",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "WHAT HE REMEMBERED",
                "content": [
                    {"type": "body", "text": "He never told you about\nthe guitar he sold.\nThe admission letter he declined.\nThe city he never moved to."},
                    {"type": "divider"},
                    {"type": "body", "text": "He buried those dreams\nso deep even he forgot.\nBut sometimes, late at night,\nwhen everyone was asleep —\nhe remembered."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "father son conversation warm golden light",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Ask your father\nwhat he wanted to be.\nBefore he had to be\neverything."},
                    {"type": "body", "text": "His answer might be\nthe most important conversation\nyou've never had."},
                    {"type": "cta_text", "text": "Share this with someone\nwho should ask their father today.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Your father had dreams too. Before he became 'your father,' he was a man with ambitions. A boy with a future.\n\nThen you were born. And his future became yours.\n\n67% of Indian fathers gave up personal career goals for family stability. Only 12% pursued their original passion.\n\nHe wanted to be a musician. An engineer. A writer. But the EMI was due. So he became whatever paid the bills. And smiled about it.\n\nHe never told you about the guitar he sold. The admission letter he declined. The city he never moved to.\n\nHe buried those dreams so deep even he forgot. But sometimes, late at night, when everyone was asleep — he remembered.\n\nAsk your father what he wanted to be. Before he had to be everything.\n\n#mensrise",
        "hashtags": "#fathersacrifice #dad #indianfather #mensrise #family #dreams #gratitude #fatherhood #respect #realization"
    },
    {
        "id": "S-03",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Was Scared Too",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man standing dark corridor alone fearful shadow",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "You thought your father\nwas fearless.\nHe wasn't.\nHe was terrified.\nEvery single day."},
                    {"type": "divider"},
                    {"type": "body", "text": "He was just better\nat hiding it than you are."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark numbers financial stress man desk",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE FEAR BEHIND THE MASK",
                "content": [
                    {"type": "stat_block", "text": "89% of fathers report anxiety about their family's financial future"},
                    {"type": "stat_block", "text": "Only 5% of Indian men discuss their fears with their spouse"},
                    {"type": "stat_block", "text": "He carried fear like oxygen — constantly, invisibly"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father walking alone dark street night worried",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE FEARED",
                "content": [
                    {"type": "body", "text": "Scared of the medical bill.\nScared of the pink slip.\nScared his son would see him fail.\nScared his daughter would marry someone\nwho reminded her of his worst days."},
                    {"type": "divider"},
                    {"type": "body", "text": "He carried fear like oxygen.\nConstantly. Invisibly."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man putting on shirt mirror morning dark",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE BRAVEST THING",
                "content": [
                    {"type": "body", "text": "The bravest thing your father ever did\nwasn't the big moments.\nIt was waking up.\nEvery single morning.\nPutting on that shirt.\nAnd walking out the door."},
                    {"type": "divider"},
                    {"type": "body", "text": "Knowing today might be\nthe day it all falls apart.\nAnd going anyway."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "sunrise man silhouette standing strong golden dark",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Strength isn't fearlessness.\nIt's showing up afraid.\nEvery. Single. Day."},
                    {"type": "body", "text": "Your father did that\nfor decades.\nFor you."},
                    {"type": "cta_text", "text": "Share this with someone\nwho needs to see their father differently.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "You thought your father was fearless. He wasn't. He was terrified. Every single day. He was just better at hiding it than you are.\n\n89% of fathers report anxiety about their family's financial future. Only 5% of Indian men discuss their fears with their spouse.\n\nScared of the medical bill. The pink slip. His son seeing him fail. He carried fear like oxygen — constantly, invisibly.\n\nThe bravest thing your father ever did wasn't the big moments. It was waking up every morning. Putting on that shirt. Walking out the door. Knowing today might be the day it all falls apart. And going anyway.\n\nStrength isn't fearlessness. It's showing up afraid. Every. Single. Day.\n\nYour father did that for decades.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #strength #bravery #family #respect #realization #mensmentalhealth"
    },
    {
        "id": "S-04",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "The Man Before the Father",
        "music": "Amit Trivedi — Judaai (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "young man old photo sepia dark vintage",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "Before the receding hairline.\nBefore the belly.\nBefore 'Papa.'\nThere was a 22-year-old man\nwho had no idea\nwhat he was doing."},
                    {"type": "divider"},
                    {"type": "body", "text": "Just like you."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "calendar dark numbers time passing",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE UNPREPAREDNESS",
                "content": [
                    {"type": "stat_block", "text": "Average age of first-time father in India: 25"},
                    {"type": "stat_block", "text": "Average emotional preparedness: zero"},
                    {"type": "stat_block", "text": "He had no manual. No Google. No one asking if he was okay."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "new father holding newborn dark hospital warm",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PURE INSTINCT",
                "content": [
                    {"type": "body", "text": "He learned to change diapers\nfrom a manual that barely existed.\nFrom trial and error.\nFrom his mother yelling instructions.\nFrom 3 AM panic\nand pure instinct."},
                    {"type": "divider"},
                    {"type": "body", "text": "He figured it out\nbecause he had to.\nBecause you were depending on him.\nBefore he even knew what that meant."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "dusty photo album hands dark old memory",
                "bg_style": "brightness(0.2) saturate(0.2)",
                "label": "THE PHOTO YOU NEVER LOOKED AT",
                "content": [
                    {"type": "body", "text": "Somewhere in a dusty photo album\nis a picture of your father\nlooking younger than you.\nThinner. Scared.\nHolding you like you were made of glass."},
                    {"type": "divider"},
                    {"type": "body", "text": "That man — that boy —\nbecame everything\nyou take for granted."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "father older man sitting calm dark grace",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "He figured it out\nwithout a manual.\nWithout Google.\nWithout anyone asking\nif he was okay."},
                    {"type": "body", "text": "Give him grace.\nThe grace he never asked for\nbut always deserved."},
                    {"type": "cta_text", "text": "Find that photo album.\nLook at it together.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Before the receding hairline. Before the belly. Before 'Papa.' There was a 22-year-old man who had no idea what he was doing. Just like you.\n\nAverage age of first-time father in India: 25. Average emotional preparedness: zero.\n\nHe learned from trial and error. From 3 AM panic and pure instinct. He figured it out because he had to — because you were depending on him before he even knew what that meant.\n\nSomewhere in a dusty photo album is a picture of your father looking younger than you. Thinner. Scared. Holding you like you were made of glass.\n\nThat man — that boy — became everything you take for granted.\n\nGive him grace.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #grace #family #realization #youngfather #love #gratitude"
    },
    {
        "id": "S-05",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Argued With Your Mother — For You",
        "music": "Hans Zimmer — Interstellar Main Theme",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "couple arguing dark kitchen stress family",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "Every time your parents argued\nabout money, about your future,\nabout the school you'd go to —\nyour father was fighting."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not against your mother.\nFor you."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "bills receipts dark desk financial stress",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE MATH YOU COULDN'T SEE",
                "content": [
                    {"type": "stat_block", "text": "78% of marital arguments in Indian households involve children's future"},
                    {"type": "stat_block", "text": "Fathers report being the 'financial villain' — the one who says 'we can't afford it'"},
                    {"type": "stat_block", "text": "EMI + rent + school + groceries + emergency fund = 'We'll see next month'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man calculating bills dark night worried",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MAN WHO SAID NO",
                "content": [
                    {"type": "body", "text": "He was the one who said 'no'\nto the expensive shoes.\nTo the trip. To the phone.\nNot because he didn't want\nto give you everything."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because he was doing math\nyou couldn't see.\nEMI + rent + school + groceries\n+ emergency fund =\n'We'll see next month.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "mother father child dark warm home love",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "TWO KINDS OF LOVE",
                "content": [
                    {"type": "body", "text": "Your mother said yes with love.\nYour father said no with love too."},
                    {"type": "divider"},
                    {"type": "body", "text": "You just couldn't tell the difference\nat 14.\n\nBut the man who said 'no' the most\nwas usually the man\nwho worried the most."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "father walking child school morning dark golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "The man who said 'no' the most\nwas usually the man\nwho worried the most."},
                    {"type": "body", "text": "He wasn't the villain.\nHe was the architect\nof everything you have."},
                    {"type": "cta_text", "text": "Share this with someone\nwho needs to understand their father.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Every time your parents argued about money, about your future, about the school you'd go to — your father was fighting. Not against your mother. For you.\n\n78% of marital arguments in Indian households involve children's future. Fathers report being the 'financial villain' — the one who says 'we can't afford it.'\n\nHe said no to the shoes, the trip, the phone. Not because he didn't want to give you everything. Because he was doing math you couldn't see.\n\nYour mother said yes with love. Your father said no with love too. You just couldn't tell the difference at 14.\n\nThe man who said 'no' the most was usually the man who worried the most.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #family #sacrifice #realization #parenthood #love #understanding"
    },
    {
        "id": "S-06",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Aged Faster Than He Should Have",
        "music": "Arijit Singh — Tu Hi Hai",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "old wedding photo comparison dark time",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "Look at your father's\nwedding photo.\nNow look at him today."},
                    {"type": "divider"},
                    {"type": "body", "text": "That isn't just aging.\nThat's what carrying\na family does to a man's body."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark clock time stress aging man",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE COST OF CARRYING",
                "content": [
                    {"type": "stat_block", "text": "Indian primary earners show biological aging 8 years ahead of chronological age"},
                    {"type": "stat_block", "text": "Work stress accounts for 60% of premature aging in men"},
                    {"type": "stat_block", "text": "His body kept score of every worry his mouth never spoke"}
                ],
                "source": "Source: Indian Journal of Occupational Health"
            },
            {
                "type": "body",
                "bg_keyword": "man grey hair dark worried wrinkles close",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WRITTEN ON HIS FACE",
                "content": [
                    {"type": "body", "text": "The grey hair wasn't from age.\nIt was from the night you were sick\nand he drove 40 km\nto find an open pharmacy."},
                    {"type": "divider"},
                    {"type": "body", "text": "The wrinkles weren't from time.\nThey were from calculating\nif the salary would last\ntill the 30th."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father sitting dark quiet tired evening",
                "bg_style": "brightness(0.2) saturate(0.2)",
                "label": "THE STORY ON HIS SKIN",
                "content": [
                    {"type": "body", "text": "His body kept score\nof every worry his mouth never spoke.\nEvery sacrifice is written on his face."},
                    {"type": "divider"},
                    {"type": "body", "text": "Every late night.\nEvery skipped meal.\nEvery 'I'm fine.'\n\nIt all shows.\nNot in words.\nIn wrinkles."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "hands father son holding dark warm golden",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "His body tells the story\nhis mouth never will.\nLook closer."},
                    {"type": "body", "text": "Every line on his face\nis a chapter of your life\nhe paid for."},
                    {"type": "cta_text", "text": "Hold his hand today.\nTell him you see it.\n\nFollow @mensrise.in"}
                ],
                "source": "Source: Indian Journal of Occupational Health"
            }
        ],
        "caption": "Look at your father's wedding photo. Now look at him today.\n\nThat isn't just aging. That's what carrying a family does to a man's body.\n\nIndian primary earners show biological aging 8 years ahead of chronological age. Work stress accounts for 60% of premature aging in men.\n\nThe grey hair wasn't from age — it was from the night you were sick and he drove 40 km to find an open pharmacy. The wrinkles weren't from time — they were from calculating if the salary would last till the 30th.\n\nHis body kept score of every worry his mouth never spoke. Every sacrifice is written on his face.\n\nHis body tells the story his mouth never will. Look closer.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #sacrifice #aging #family #gratitude #realization #love"
    },
    {
        "id": "S-07",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Ate After Everyone",
        "music": "A.R. Rahman — Maa Tujhe Salaam (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "empty plate dark kitchen night after dinner",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "In an Indian home,\nthe father eats last.\nAlways.\nNot because he isn't hungry."},
                    {"type": "divider"},
                    {"type": "body", "text": "But because\nhe's still counting."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "food table family dinner dark India",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE LAST TO EAT",
                "content": [
                    {"type": "stat_block", "text": "64% of Indian households: the father eats after all other family members"},
                    {"type": "stat_block", "text": "41% of Indian fathers skip meals regularly to manage household expenses"},
                    {"type": "stat_block", "text": "'I already ate at office' — his most repeated lie"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "chicken piece plate giving sharing dark warm",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE BIGGER PIECE",
                "content": [
                    {"type": "body", "text": "He ate less\nso you could eat more.\nThe bigger piece of chicken\nwas always yours."},
                    {"type": "divider"},
                    {"type": "body", "text": "'I already ate at office'\nwas his most repeated lie.\nYou believed it every time."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "restaurant menu hands dark first time ordering",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE DAY YOU TAKE HIM OUT",
                "content": [
                    {"type": "body", "text": "The day you earn your own money\nand take your father to a restaurant —\nwatch his face\nwhen you say 'order anything.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "That hesitation. That confusion.\nThat isn't humility.\nThat's a man who forgot\nhe was allowed to want things."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "father son restaurant dark warm meal together",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Take your father out\nfor a meal.\nAnd watch a man remember\nhe matters."},
                    {"type": "body", "text": "He spent a lifetime\nmaking sure you were fed.\nLet him be fed today."},
                    {"type": "cta_text", "text": "Tag a friend who needs\nto do this for their father.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "In an Indian home, the father eats last. Always. Not because he isn't hungry. But because he's still counting.\n\n64% of Indian households — the father eats after everyone. 41% of Indian fathers skip meals regularly to manage expenses.\n\nHe ate less so you could eat more. The bigger piece of chicken was always yours. 'I already ate at office' was his most repeated lie. You believed it every time.\n\nThe day you earn your own money and take your father to a restaurant — watch his face when you say 'order anything.' That hesitation. That confusion. That isn't humility. That's a man who forgot he was allowed to want things.\n\nTake your father out for a meal. Watch a man remember he matters.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #sacrifice #family #food #gratitude #love #realization"
    },
    {
        "id": "S-08",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Walked So You Could Uber",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "crowded train Mumbai local dark morning rush",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "Your father took\nthe 6:15 AM local train\nfor 25 years.\nStanding.\nIn Mumbai heat.\nIn Delhi cold."},
                    {"type": "divider"},
                    {"type": "body", "text": "So you could book a cab\nwith one tap."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "clock hours dark time calculation commute",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE MATH OF HIS LIFE",
                "content": [
                    {"type": "stat_block", "text": "Average Indian father's commute: 2.5 hours per day"},
                    {"type": "stat_block", "text": "Over a 30-year career: 22,500 hours spent commuting"},
                    {"type": "stat_block", "text": "That is 2.5 years of his life. On a train."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man standing train crowded sweating dark compartment",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "GENERAL COMPARTMENT",
                "content": [
                    {"type": "body", "text": "Crushed between strangers.\nSweat-soaked shirt.\nStanding because seats were\nfor those who got there first."},
                    {"type": "divider"},
                    {"type": "body", "text": "And he was never first.\nBecause he dropped you\nto school first."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man with lunchbox shirt ironed morning dark early",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "2.5 YEARS OF HIS LIFE",
                "content": [
                    {"type": "body", "text": "2.5 years of his life.\nOn a train.\nNot sleeping. Not resting.\nNot living.\nJust... going."},
                    {"type": "divider"},
                    {"type": "body", "text": "To a job he probably didn't love.\nIn clothes he ironed himself.\nWith a lunch box your mother\npacked before sunrise."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "uber cab AC comfort dark car night",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "You ride in AC comfort\nbecause a man spent decades\nin a general compartment."},
                    {"type": "body", "text": "Remember that.\nNext time you're annoyed\nthe cab is 4 minutes away."},
                    {"type": "cta_text", "text": "Share this with someone\nwho needs this reminder.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Your father took the 6:15 AM local train for 25 years. Standing. In Mumbai heat. In Delhi cold. So you could book a cab with one tap.\n\nAverage Indian father's commute: 2.5 hours per day. Over a 30-year career: 22,500 hours. That's 2.5 years of his life on a train.\n\nCrushed between strangers. Sweat-soaked shirt. Standing because seats were for those who got there first. And he was never first — because he dropped you to school first.\n\n2.5 years. Not sleeping. Not resting. Not living. Just going. To a job he probably didn't love. In clothes he ironed himself. With a lunchbox your mother packed before sunrise.\n\nYou ride in AC comfort because a man spent decades in a general compartment. Remember that.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #commute #sacrifice #mumbai #family #gratitude #realization"
    },
    {
        "id": "S-09",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "He Cried When You Weren't Looking",
        "music": "Amit Trivedi — Judaai (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "dark bathroom shower running alone man",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "You've never seen\nyour father cry.\nThat doesn't mean\nhe didn't."},
                    {"type": "divider"},
                    {"type": "body", "text": "It means he waited\nuntil you were asleep."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "man hiding face dark shadow alone grief",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE HIDDEN GRIEF",
                "content": [
                    {"type": "stat_block", "text": "91% of Indian fathers hide emotional distress from their children"},
                    {"type": "stat_block", "text": "Only 3% of fathers have cried in front of their kids"},
                    {"type": "stat_block", "text": "He was that good at protecting you from his pain"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "funeral dark man organizing alone silent",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE HID",
                "content": [
                    {"type": "body", "text": "When his mother died,\nhe organized the funeral.\nWhen he lost his job,\nhe told your mother first —\nthen went for a walk."},
                    {"type": "divider"},
                    {"type": "body", "text": "When the doctor said\nit might be serious,\nhe sat in the parking lot\nfor 20 minutes before driving home.\nAnd when he walked in the door —\nhe smiled."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "shower running dark steam bathroom alone night",
                "bg_style": "brightness(0.15) saturate(0.2)",
                "label": "SHOWER WITH THE WATER RUNNING",
                "content": [
                    {"type": "body", "text": "There is a generation of men\nwho learned to cry in the bathroom.\nWith the shower running.\nSo nobody would hear."},
                    {"type": "divider"},
                    {"type": "body", "text": "Your father might be one of them.\nAnd you'd never know.\nBecause he was that good\nat protecting you from his pain."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "father son hug dark warm emotional embrace",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Tell your father it's okay.\nHe spent a lifetime\ntelling you that.\nNow it's your turn."},
                    {"type": "body", "text": "He protected you\nfrom his pain.\nProtect him now\nwith your presence."},
                    {"type": "cta_text", "text": "Send this to someone\nwho needs to have this conversation.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "You've never seen your father cry. That doesn't mean he didn't. It means he waited until you were asleep.\n\n91% of Indian fathers hide emotional distress from their children. Only 3% have cried in front of their kids.\n\nWhen his mother died, he organized the funeral. When he lost his job, he went for a walk. When the doctor said it might be serious, he sat in the parking lot for 20 minutes — then walked in and smiled.\n\nThere is a generation of men who learned to cry in the bathroom. With the shower running. So nobody would hear.\n\nYour father might be one of them. And you'd never know. Because he was that good at protecting you from his pain.\n\nTell him it's okay. He spent a lifetime telling you that. Now it's your turn.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #grief #emotions #family #love #realization #mensmentalhealth"
    },
    {
        "id": "S-10",
        "series": "The Father You Never Understood",
        "series_code": "S",
        "title": "Thank You Will Never Be Enough",
        "music": "A.R. Rahman — Maa Tujhe Salaam (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "father standing dark silhouette doorway light",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FATHER YOU NEVER UNDERSTOOD",
                "content": [
                    {"type": "headline", "text": "How do you thank a man\nwho gave up his life\nso you could have one?"},
                    {"type": "divider"},
                    {"type": "body", "text": "You probably can't.\nBut you can start."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "alarm clock dark early morning 5am",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THANK YOU FOR",
                "content": [
                    {"type": "body", "text": "Thank you for the school fees\nyou somehow always arranged.\nFor the 5 AM alarms\nyou never complained about.\nFor eating less. Sleeping less.\nWanting less.\nSo we could have more."},
                    {"type": "divider"},
                    {"type": "body", "text": "For being the villain\nwhen 'no' was the right answer.\nFor aging faster\nthan you should have."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "dark contrast giving taking man family",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE LEDGER",
                "content": [
                    {"type": "comparison_left", "text": "Things your father\nnever asked for:\nCredit.\nAppreciation.\nRest.\nRecognition.\nA thank you."},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "Things your father\nalways gave:\n\nEverything."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old man sitting dark peaceful waiting",
                "bg_style": "brightness(0.2) saturate(0.2)",
                "label": "HE'S BEEN WAITING",
                "content": [
                    {"type": "body", "text": "Thank you will never be enough.\nBut it's a start."},
                    {"type": "divider"},
                    {"type": "body", "text": "And he's been waiting\nto hear it\nlonger than you know."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "phone call dark warm hands father son",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "This isn't a post.\nIt's a reminder.\nSay it today.\nNot at his funeral.\nSay it while he can hear you."},
                    {"type": "body", "text": "Two words.\nThat's all it takes.\nThank you, Dad."},
                    {"type": "cta_text", "text": "Share this with every son\nwho still has time.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "How do you thank a man who gave up his life so you could have one?\n\nThank you for the school fees you somehow always arranged. For the 5 AM alarms you never complained about. For eating less. Sleeping less. Wanting less. So we could have more.\n\nThings your father never asked for: Credit. Appreciation. Rest. Recognition. A thank you.\n\nThings your father always gave: Everything.\n\nThank you will never be enough. But it's a start. And he's been waiting to hear it longer than you know.\n\nThis isn't a post. It's a reminder. Say it today. Not at his funeral. Say it while he can hear you.\n\n#mensrise",
        "hashtags": "#fatherhood #dad #indianfather #mensrise #thankyou #family #gratitude #love #realization #sayittoday"
    },
    # =========================================================================
    # SERIES T: "Perception vs Reality" — What the world sees vs what men experience
    # =========================================================================
    {
        "id": "T-01",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Provider",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man suit office dark window city skyline",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nA man with a job.\n\nWhat it actually is:\nA man whose entire identity\nhas been reduced\nto his salary."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody asks how he is.\nThey ask how much he makes."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "bank statement dark numbers stress night",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE NUMBERS",
                "content": [
                    {"type": "stat_block", "text": "76% of men say their self-worth is directly tied to their income"},
                    {"type": "stat_block", "text": "Men who lose jobs are 3x more likely to attempt suicide"},
                    {"type": "stat_block", "text": "'How much do you make?' — the only question society asks a man"}
                ],
                "source": "Source: American Journal of Men's Health"
            },
            {
                "type": "body",
                "bg_keyword": "man 3am phone bank statement dark alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE ACTUALLY SEES",
                "content": [
                    {"type": "body", "text": "The world sees 'provider.'\nHe sees the number at the bottom\nof the bank statement at 3 AM."},
                    {"type": "divider"},
                    {"type": "body", "text": "The world sees 'successful.'\nHe sees the EMIs, the tuition,\nthe rent, the insurance —\nall due on the same day."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "two sides dark contrast perception reality man",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SPLIT SCREEN",
                "content": [
                    {"type": "comparison_left", "text": "Society:\n'He has a good job.'"},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "Him:\n'If I lose this job,\nI lose everything.\nMy marriage. My home.\nMy respect. My reason.'"}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man looking mirror dark truth identity",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "A man is not his salary.\nSay it until you believe it."},
                    {"type": "body", "text": "Your worth was never\nin your bank account.\nIt was never supposed to be."},
                    {"type": "cta_text", "text": "Share this with a man\nwho needs to hear this.\n\nFollow @mensrise.in"}
                ],
                "source": "Source: American Journal of Men's Health"
            }
        ],
        "caption": "What they see: A man with a job.\nWhat it actually is: A man whose entire identity has been reduced to his salary.\n\n76% of men say their self-worth is directly tied to their income. Men who lose jobs are 3x more likely to attempt suicide.\n\nThe world sees 'provider.' He sees the bank statement at 3 AM. The world sees 'successful.' He sees the EMIs, the tuition, the rent — all due on the same day.\n\nSociety: 'He has a good job.'\nHim: 'If I lose this job, I lose everything. My marriage. My home. My respect. My reason.'\n\nA man is not his salary. Say it until you believe it.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #provider #mensmentalhealth #identity #salary #realmen #pressure #society #mentalhealth"
    },
    {
        "id": "T-02",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Strong One",
        "music": "Inception — Dream is Collapsing",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man holding wall cracking dark strain",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nA rock.\n\nWhat he feels:\nA man who's about to crack\nbut nobody's looking\nclosely enough to notice."},
                    {"type": "divider"},
                    {"type": "body", "text": "And the worst part?\nThey're proud of him for it."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark alone crowd invisible ignored",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE DANGEROUS COMPLIMENT",
                "content": [
                    {"type": "body", "text": "'You're so strong'\nis the most dangerous compliment\na man can receive."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because it means:\nwe've decided you don't need help.\nYou're on your own.\nKeep performing."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "two people dark contrast man woman emotion",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE TRANSLATION",
                "content": [
                    {"type": "comparison_left", "text": "What 'I'm fine' means for women:\n\nI need you to ask again."},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "What 'I'm fine' means for men:\n\nNobody's going to ask again,\nso this answer has to work."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sitting bench dark park alone night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PERFORMANCE",
                "content": [
                    {"type": "body", "text": "He's not strong.\nHe's exhausted.\nBut 'exhausted' doesn't get\na standing ovation."},
                    {"type": "divider"},
                    {"type": "body", "text": "'Strong' does.\nSo he keeps performing.\nLong past the point\nwhere a human should stop."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man hand on shoulder friend dark support",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Stop calling men strong.\nStart asking\nif they're okay."},
                    {"type": "body", "text": "Strength shouldn't mean\nbeing left alone to carry everything.\nCheck on your strong friend."},
                    {"type": "cta_text", "text": "Tag someone who needs\nto hear this today.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: A rock.\nWhat he feels: A man who's about to crack but nobody's looking closely enough to notice.\n\n'You're so strong' is the most dangerous compliment a man can receive. Because it means: we've decided you don't need help. You're on your own. Keep performing.\n\nWhat 'I'm fine' means for women: I need you to ask again.\nWhat 'I'm fine' means for men: Nobody's going to ask again, so this answer has to work.\n\nHe's not strong. He's exhausted. But 'exhausted' doesn't get a standing ovation. 'Strong' does. So he keeps performing.\n\nStop calling men strong. Start asking if they're okay.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #strong #mensmentalhealth #checkonyourfriend #realmen #strength #vulnerable #beokay #mentalhealth"
    },
    {
        "id": "T-03",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Angry Man",
        "music": "Thomas Bergersen — Final Frontier",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark shadow angry fist clenched alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nAn angry man.\n\nWhat it actually is:\nA man who was never given\nthe vocabulary for sadness."},
                    {"type": "divider"},
                    {"type": "body", "text": "And then they call him\nthe problem."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark brain scan depression diagnosis invisible",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE MISDIAGNOSIS",
                "content": [
                    {"type": "stat_block", "text": "90% of male depression presents as anger, irritability, or aggression — not sadness"},
                    {"type": "stat_block", "text": "Men are 4x less likely to be diagnosed with depression"},
                    {"type": "stat_block", "text": "Because nobody looks for sadness in an angry man"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man alone dark room head down grief invisible",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE CONVERSION",
                "content": [
                    {"type": "body", "text": "When a woman is sad,\nthe world asks what's wrong.\nWhen a man is sad,\nthe world tells him to get over it."},
                    {"type": "divider"},
                    {"type": "body", "text": "So he converts sadness\ninto the only emotion he's allowed:\nanger.\n\nAnd then they call him\nthe problem."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "three men dark portraits father husband friend",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT WAS UNDERNEATH",
                "content": [
                    {"type": "body", "text": "The angry father\nwasn't angry.\nHe was exhausted."},
                    {"type": "divider"},
                    {"type": "body", "text": "The angry husband\nwasn't angry.\nHe was lonely.\n\nThe angry friend\nwasn't angry.\nHe was drowning."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man dark quiet window rain sadness real",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Behind every 'angry' man\nis a man who was never\nallowed to be sad."},
                    {"type": "body", "text": "Look past the anger.\nAsk the real question.\nAsk it twice."},
                    {"type": "cta_text", "text": "Share this with someone\nwho sees an angry man\nand doesn't look deeper.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: An angry man.\nWhat it actually is: A man who was never given the vocabulary for sadness.\n\n90% of male depression presents as anger, irritability, or aggression — not sadness. Men are 4x less likely to be diagnosed with depression.\n\nWhen a woman is sad, the world asks what's wrong. When a man is sad, the world tells him to get over it. So he converts sadness into the only emotion he's allowed: anger.\n\nThe angry father wasn't angry. He was exhausted. The angry husband wasn't angry. He was lonely. The angry friend wasn't angry. He was drowning.\n\nBehind every 'angry' man is a man who was never allowed to be sad.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #anger #depression #mensmentalhealth #realmen #sadness #emotional #mentalhealth #breakthesilence"
    },
    {
        "id": "T-04",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Divorced Dad",
        "music": "Lorne Balfe — Mission Impossible (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man car dark night leaving children goodbye",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nA man who 'visits' his kids.\n\nWhat it actually is:\nA father who lost his home,\nhis kids, and his identity —\nin that order."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody asked what was best\nfor the father."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "court dark gavel family law divorce",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE SYSTEM",
                "content": [
                    {"type": "stat_block", "text": "92% of Indian custody cases: mothers receive custody"},
                    {"type": "stat_block", "text": "Divorced fathers are 8x more likely to commit suicide than divorced mothers"},
                    {"type": "stat_block", "text": "The court called it 'best interest of the child.' Nobody asked about the father."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "father reading bedtime story dark then empty bed",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "FROM DAD TO VISITOR",
                "content": [
                    {"type": "body", "text": "He went from reading\nbedtime stories every night\nto getting 'every other weekend.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "From being Dad\nto being a visitor\nin his own children's lives."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "empty apartment dark child drawing fridge toothbrush",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "SUNDAY NIGHT",
                "content": [
                    {"type": "body", "text": "The hardest day\nisn't the divorce hearing.\nIt's the Sunday night\nwhen he drops them back\nand drives home to an empty apartment."},
                    {"type": "divider"},
                    {"type": "body", "text": "With their drawings\nstill on his fridge.\nAnd their toothbrush\nstill in his bathroom.\nWaiting."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "father child holding hand dark park love",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Fatherhood isn't custody.\nIt's not a schedule.\nIt's a man who would give anything\nto tuck his kids in tonight."},
                    {"type": "body", "text": "See the divorced dad.\nSee the whole man.\nNot just the visiting hours."},
                    {"type": "cta_text", "text": "Share this.\nFor every father\nwho counts the days.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: A man who 'visits' his kids.\nWhat it actually is: A father who lost his home, his kids, and his identity — in that order.\n\n92% of Indian custody cases: mothers receive custody. Divorced fathers are 8x more likely to commit suicide than divorced mothers.\n\nHe went from reading bedtime stories every night to getting 'every other weekend.' From being Dad to being a visitor in his own children's lives.\n\nThe hardest day isn't the divorce hearing. It's Sunday night — dropping them off, driving home to an empty apartment. With their drawings still on his fridge. Their toothbrush in his bathroom. Waiting.\n\nFatherhood isn't custody. It's not a schedule. It's a man who would give anything to tuck his kids in tonight.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #divorceddad #fatherhood #custody #mensmentalhealth #father #family #divorce #realmen"
    },
    {
        "id": "T-05",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Successful Man",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "luxury car house title card dark empty success",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nThe car. The house. The title.\n\nWhat he sees:\nGolden handcuffs\nand a life that looks right\nbut feels empty."},
                    {"type": "divider"},
                    {"type": "body", "text": "The dream belonged\nto someone else."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man laptop pool dark work vacation empty",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PERFORMANCE",
                "content": [
                    {"type": "body", "text": "They see the LinkedIn profile.\nHe sees the 80-hour weeks.\nThey see the vacation photos.\nHe sees the work emails\nhe answered poolside."},
                    {"type": "divider"},
                    {"type": "body", "text": "They see 'living the dream.'\nHe sees a dream that belonged\nto someone else —\nmaybe his father,\nmaybe society —\nbut definitely not him."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "resume dark contrast real life split screen",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SPLIT SCREEN",
                "content": [
                    {"type": "comparison_left", "text": "Resume:\n15 years experience.\nVP, global team.\nAwards. Recognition."},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "Reality:\nNo close friends.\nSkipped his mother's birthday.\nDoesn't know his daughter's\nbest friend's name.\nHasn't been happy since 2018."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark office window night city lights empty",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE QUESTION HE NEVER ASKS",
                "content": [
                    {"type": "body", "text": "He's achieved everything\nthey said he should.\nHe checks every box\nsociety drew for him."},
                    {"type": "divider"},
                    {"type": "body", "text": "But in the quiet moments —\nbetween meetings,\nbetween milestones —\nhe asks himself:\n\nIs this it?"}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man standing dark simple peaceful free",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Success means nothing\nif you're performing\nsomeone else's dream."},
                    {"type": "body", "text": "Define your own.\nBefore the golden handcuffs\nbecome too comfortable to remove."},
                    {"type": "cta_text", "text": "Share this with a man\nliving the 'right' life\nbut feeling lost.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: The car. The house. The title.\nWhat he sees: Golden handcuffs and a life that looks right but feels empty.\n\nThey see the LinkedIn profile. He sees the 80-hour weeks. They see vacation photos. He sees work emails answered poolside.\n\nResume: 15 years experience, VP, global team.\nReality: No close friends. Skipped his mother's birthday. Doesn't know his daughter's best friend's name. Hasn't been happy since 2018.\n\nHe's achieved everything they said he should. But in the quiet moments between milestones, he asks: Is this it?\n\nSuccess means nothing if you're performing someone else's dream.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #success #goldencuffs #mensmentalhealth #purpose #realmen #ambition #meaningful #identity"
    },
    {
        "id": "T-06",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Quiet Man",
        "music": "Thomas Bergersen — Final Frontier",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark corner quiet reserved watching alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nHe's 'reserved.'\n\nWhat it actually is:\nA man who learned\nthat every time he opened up,\nit was used against him."},
                    {"type": "divider"},
                    {"type": "body", "text": "So he stopped opening up.\nAnd the world called him\n'emotionally unavailable.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sharing dark room betrayal wound",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THREE TIMES HE TRIED",
                "content": [
                    {"type": "body", "text": "He shared once.\nIn a relationship.\nIt was brought up\nin every argument after."},
                    {"type": "divider"},
                    {"type": "body", "text": "He shared once. At work.\nIt became office gossip by lunch.\n\nHe shared once. With friends.\nThey laughed.\n\nSo he stopped sharing."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man sitting dark quiet wall closed off",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PRICE OF OPENING UP",
                "content": [
                    {"type": "body", "text": "Men aren't closed off.\nThey've just learned\nthat opening up\ncomes at a price\nnobody warned them about."},
                    {"type": "divider"},
                    {"type": "body", "text": "Ridicule.\nWeaponized vulnerability.\nGossip.\nLoss of respect.\n\nThe math isn't hard to do."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark mirror reflection quiet strength",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT YOU CALL COLDNESS",
                "content": [
                    {"type": "body", "text": "What you call coldness\nis self-preservation.\n\nWhat you call emotionally unavailable\nis a man who got burned\nfor being emotionally available."},
                    {"type": "divider"},
                    {"type": "body", "text": "He isn't broken.\nHe's educated.\nBy experience."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "two men dark talking trust safe space",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Men aren't closed off.\nThey've just learned\nopening up comes at a price\nnobody warned them about."},
                    {"type": "body", "text": "Be a safe space.\nBe the exception\nto his experience."},
                    {"type": "cta_text", "text": "Share this with someone\nwho calls a man 'cold'\nwithout asking why.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: He's 'reserved.'\nWhat it actually is: A man who learned that every time he opened up, it was used against him.\n\nHe shared once in a relationship — it became ammunition. He shared at work — gossip by lunch. He shared with friends — they laughed. So he stopped sharing. And the world called him 'emotionally unavailable.'\n\nMen aren't closed off. They've just learned that opening up comes at a price nobody warned them about.\n\nWhat you call coldness is self-preservation. What you call emotionally unavailable is a man who got burned for being emotionally available.\n\nBe a safe space. Be the exception to his experience.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #quiet #emotionallyavailable #mensmentalhealth #vulnerability #realmen #trust #coldness #openup"
    },
    {
        "id": "T-07",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Heartbroken Man",
        "music": "Lorne Balfe — Mission Impossible (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark bar alone beer heartbreak silent",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\n'He moved on fast.'\n\nWhat actually happened:\nHe buried it.\nBecause nobody was coming\nto check on him."},
                    {"type": "divider"},
                    {"type": "body", "text": "He didn't move on.\nHe went quiet."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "man dark alone grieving breakup invisible",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE INVISIBLE GRIEF",
                "content": [
                    {"type": "stat_block", "text": "Men receive 80% less emotional support after breakups"},
                    {"type": "stat_block", "text": "Male post-breakup depression lasts 2x longer than female"},
                    {"type": "stat_block", "text": "The support infrastructure for heartbroken men simply does not exist"}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "dark contrast two sides breakup support difference",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SUPPORT GAP",
                "content": [
                    {"type": "comparison_left", "text": "When she's heartbroken:\nFriends. Family.\nWine nights. Self-care.\nTherapy recommendations.\nEveryone checks in."},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "When he's heartbroken:\nSilence.\nMaybe one friend:\n'Forget her bro.'\nAnd then nothing."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark night window rain alone grieving",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT 'MOVING ON' ACTUALLY MEANS",
                "content": [
                    {"type": "body", "text": "So he 'moves on.'\nWhich actually means:\nhe goes quiet\nand hopes the pain\nbecomes background noise."},
                    {"type": "divider"},
                    {"type": "body", "text": "It doesn't disappear.\nIt just gets quieter.\nUntil something reminds him.\nAnd it comes back loud."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "friend dark hand shoulder support man heartbreak",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "He didn't move on fast.\nHe just grieved alone.\nIn silence.\nLike he was taught to."},
                    {"type": "body", "text": "Check on your boy.\nNot just when he asks.\nEspecially when he doesn't."},
                    {"type": "cta_text", "text": "Send this to a friend\nwho just went through a breakup.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: 'He moved on fast.'\nWhat actually happened: He buried it. Because nobody was coming to check on him.\n\nMen receive 80% less emotional support after breakups. Male post-breakup depression lasts 2x longer than female.\n\nWhen she's heartbroken: friends, family, wine nights, therapy. When he's heartbroken: silence. Maybe one friend who says 'forget her bro.' And then nothing.\n\nSo he 'moves on.' Which actually means he goes quiet and hopes the pain becomes background noise.\n\nHe didn't move on fast. He just grieved alone. In silence. Like he was taught to.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #heartbreak #breakup #mensmentalhealth #grief #movingon #realmen #support #checkonyourfriend"
    },
    {
        "id": "T-08",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Husband",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "couple dark home husband wife asymmetry",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\nA partner.\n\nWhat he actually is:\nThe emotional punching bag\nnobody defends."},
                    {"type": "divider"},
                    {"type": "body", "text": "Nobody wrote\n'happy husband, happy life.'\nBecause nobody thought to ask."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "dark asymmetry scales unbalanced marriage home",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE ASYMMETRY",
                "content": [
                    {"type": "comparison_left", "text": "When she's upset:\nThe house adjusts.\nHe comforts.\nEveryone walks carefully."},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "When he's upset:\nHe adjusts.\nShe gets uncomfortable.\nHe 'needs to calm down.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark sitting alone couch adjusting himself",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE RULES",
                "content": [
                    {"type": "body", "text": "When she cries, he comforts.\nWhen he cries, she gets uncomfortable.\nThe rules are different.\nAnd nobody talks about it."},
                    {"type": "divider"},
                    {"type": "body", "text": "'Happy wife, happy life'\nis the only marriage advice\nmen ever get.\n\nNobody wrote\n'happy husband, happy life.'\nBecause nobody thought to ask."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man performing smiling dark marriage pressure",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PERFORMANCE",
                "content": [
                    {"type": "body", "text": "So he performs.\nProvides. Absorbs. Adjusts.\nSmiles when he's tired.\nAgrees when he disagrees.\nDisappears when he's in pain."},
                    {"type": "divider"},
                    {"type": "body", "text": "And calls it\nbeing a good husband."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "couple dark equal standing together strong",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Marriage should be\ntwo people protecting each other.\nNot one person performing\nwhile the other evaluates."},
                    {"type": "body", "text": "Ask your husband\nhow he's really doing.\nAnd wait for the real answer."},
                    {"type": "cta_text", "text": "Share this.\nFor every husband\nwho has been quietly adjusting.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: A partner.\nWhat he actually is: The emotional punching bag nobody defends.\n\nWhen she's upset, the house adjusts. When he's upset, he adjusts. When she cries, he comforts. When he cries, she gets uncomfortable.\n\n'Happy wife, happy life' is the only marriage advice men ever get. Nobody wrote 'happy husband, happy life.' Because nobody thought to ask.\n\nSo he performs. Provides. Absorbs. Adjusts. Smiles when he's tired. And calls it being a good husband.\n\nMarriage should be two people protecting each other. Not one person performing while the other evaluates.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #husband #marriage #mensmentalhealth #relationship #equality #realmen #partner #mentalhealth"
    },
    {
        "id": "T-09",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Immigrant Son",
        "music": "Thomas Bergersen — Final Frontier",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man foreign country dark apartment alone night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\n'He made it abroad.'\n\nWhat it actually is:\nA man who traded his home,\nhis mother's cooking,\nand his childhood friends\nfor a paycheck and loneliness."},
                    {"type": "divider"},
                    {"type": "body", "text": "The NRI life isn't\nwhat it looks like."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dal rice alone dark cold kitchen night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE REALITY",
                "content": [
                    {"type": "body", "text": "The NRI life looks like iPhones\nand foreign trips on Instagram.\n\nIn reality:\neating dal alone at 11 PM\nin a cold apartment."},
                    {"type": "divider"},
                    {"type": "body", "text": "Calling home and lying\nabout how great everything is.\nSending money home\nand keeping just enough to survive."}
                ],
                "source": ""
            },
            {
                "type": "comparison",
                "bg_keyword": "dark split screen instagram real life nri",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SPLIT SCREEN",
                "content": [
                    {"type": "comparison_left", "text": "What family sees:\nDollar salary.\nNice photos.\n'Settled abroad.'"},
                    {"type": "divider"},
                    {"type": "comparison_right", "text": "What he lives:\n6 people in a 2BHK.\n12-hour shifts.\nNo holidays. No home.\nA visa number, not a name."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark phone home calling India homesick",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT HE CARRIES",
                "content": [
                    {"type": "body", "text": "Being 'successful' in a country\nthat sees you as a visa number."},
                    {"type": "divider"},
                    {"type": "body", "text": "The man who left home\ncarries it everywhere.\nIn his accent.\nIn his lunch box.\nIn the way he says 'I'm fine'\nacross time zones."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man dark airport leaving home India diaspora",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "He left home\nso someone could stay.\nThat isn't success.\nThat's sacrifice."},
                    {"type": "body", "text": "Call your NRI friend.\nNot to ask about the weather.\nAsk if he's okay."},
                    {"type": "cta_text", "text": "Share this with every man\nfar from home.\nHe needs to know you see it.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: 'He made it abroad.'\nWhat it actually is: A man who traded his home, his mother's cooking, and his childhood friends for a paycheck and loneliness.\n\nThe NRI life looks like iPhones and foreign trips on Instagram. In reality: eating dal alone at 11 PM in a cold apartment. Calling home and lying about how great everything is.\n\nWhat family sees: Dollar salary, nice photos, 'settled abroad.'\nWhat he lives: 6 people in a 2BHK, 12-hour shifts, no holidays, no home.\n\nThe man who left home carries it everywhere. In his accent. In his lunch box. In the way he says 'I'm fine' across time zones.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #nri #immigrant #indianabroad #diaspora #mensmentalhealth #homesick #sacrifice #realmen"
    },
    {
        "id": "T-10",
        "series": "Perception vs Reality",
        "series_code": "T",
        "title": "The Good Man",
        "music": "Hans Zimmer — Time",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark giving helpful kind exploited",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "PERCEPTION VS REALITY",
                "content": [
                    {"type": "headline", "text": "What they see:\n'He's nice.'\n\nWhat it actually costs him:\nEverything."},
                    {"type": "divider"},
                    {"type": "body", "text": "The good man gets taken advantage of.\nAt work. In love. In friendship.\nEvery single time."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark office picking up slack working extra",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE COST OF GOODNESS",
                "content": [
                    {"type": "body", "text": "At work — he picks up everyone's slack.\nIn relationships — his kindness\nis confused for weakness.\nIn friendships — he's the one\nwho always shows up\nbut nobody shows up for."},
                    {"type": "divider"},
                    {"type": "body", "text": "And when he finally sets a boundary,\nthe world acts shocked.\nAs if a man wanting respect\nis somehow aggression."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark boundary wall standing up quiet strong",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SHOCK",
                "content": [
                    {"type": "body", "text": "The moment he says no\nfor the first time:\n'He changed.'\n'He's not the same anymore.'\n'He used to be so nice.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "No.\nHe woke up.\nThere's a difference."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man standing dark dignified respect boundary",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "GOOD VS FREE",
                "content": [
                    {"type": "body", "text": "Being good means:\nchoosing kindness even when\nyou have the power to be cruel."},
                    {"type": "divider"},
                    {"type": "body", "text": "Being free means:\nalways giving, always absorbing,\nnever protecting yourself.\n\nStop being free.\nStart being good with boundaries."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man dark standing dignified strong self-respect",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Being a good man\nin a world that exploits goodness\nis the hardest thing there is.\nKeep being good.\nBut stop being free."},
                    {"type": "body", "text": "Your kindness is a strength.\nNot a resource\nfor others to mine."},
                    {"type": "cta_text", "text": "Share this with every good man\nwho gives too much.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "What they see: 'He's nice.'\nWhat it actually costs him: Everything.\n\nThe good man gets taken advantage of. At work — he picks up everyone's slack. In relationships — his kindness is confused for weakness. In friendships — he always shows up but nobody shows up for him.\n\nAnd when he finally sets a boundary, the world acts shocked. As if a man wanting respect is somehow aggression.\n\nBeing good means choosing kindness even when you have the power to be cruel.\nBeing free means always giving, always absorbing, never protecting yourself.\n\nStop being free. Keep being good.\n\nBeing a good man in a world that exploits goodness is the hardest thing there is.\n\n#mensrise",
        "hashtags": "#perceptionvsreality #mensrise #goodman #boundaries #kindness #mensmentalhealth #selfrespect #realmen #nicepeople #strength"
    },
    # =========================================================================
    # SERIES U: "Brotherhood" — Male friendship, connection, what men need from each other
    # =========================================================================
    {
        "id": "U-01",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "Check On Your Strong Friend",
        "music": "Coldplay — Fix You (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man group chat phone dark laughing hiding",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "He's the one cracking jokes\nin the group chat.\nPlanning the trips.\nMaking sure everyone's okay."},
                    {"type": "divider"},
                    {"type": "body", "text": "But who's checking on him?\nWhen was the last time\nYOU asked?"}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark lonely man friends statistics alone",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE FRIENDSHIP CRISIS",
                "content": [
                    {"type": "stat_block", "text": "Men with fewer than 2 close friends have increased by 300% since 1990"},
                    {"type": "stat_block", "text": "15% of men report having no close friends at all"},
                    {"type": "stat_block", "text": "The funniest guy in the room is usually the saddest"}
                ],
                "source": "Source: Survey Center on American Life"
            },
            {
                "type": "body",
                "bg_keyword": "man organizing event planning others dark alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PATTERN",
                "content": [
                    {"type": "body", "text": "The funniest guy in the room\nis usually the saddest.\nThe one who organizes everything\nis usually the one falling apart."},
                    {"type": "divider"},
                    {"type": "body", "text": "The one who says\n'I'm good bro' the quickest\nis usually the one\nwho needs to be asked twice."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men cricket game dark friends together surface",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE GAP",
                "content": [
                    {"type": "body", "text": "Male friendship is built\non doing, not talking.\nYou play cricket together.\nYou drink together.\nYou watch matches together."},
                    {"type": "divider"},
                    {"type": "body", "text": "But you never sit together and say:\n'I'm struggling.'\n\nThat's the gap.\nThat's where men are dying.\nIn the gap between\nthe group chat and the truth."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "phone text message dark real question friend",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Text your strongest friend\nright now.\nNot a meme.\nNot a reel.\nJust: 'How are you really doing?'"},
                    {"type": "body", "text": "And wait\nfor the real answer."},
                    {"type": "cta_text", "text": "Tag your strong friend below.\nLet him know you're asking.\n\nFollow @mensrise.in"}
                ],
                "source": "Source: Survey Center on American Life"
            }
        ],
        "caption": "He's the one cracking jokes in the group chat. Planning the trips. Making sure everyone's okay. But who's checking on him? When was the last time YOU asked?\n\nMen with fewer than 2 close friends have increased by 300% since 1990. 15% of men report having no close friends at all.\n\nThe funniest guy in the room is usually the saddest. The one who organizes everything is usually the one falling apart. The one who says 'I'm good bro' the quickest needs to be asked twice.\n\nMale friendship is built on doing, not talking. You play cricket, drink, watch matches. But you never say: 'I'm struggling.' That's the gap. That's where men are dying.\n\nText your strongest friend right now. Not a meme. Just: 'How are you really doing?'\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #checkonyourfriendd #malefriendship #mensmentalhealth #strongfriend #realmen #groupchat #friendship #tribe"
    },
    {
        "id": "U-02",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "The Friend You Lost",
        "music": "A.R. Rahman — Khwaja Mere Khwaja (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "school friends dark old photo memory nostalgia",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "Remember your best friend\nfrom school?\nThe one you said\nyou'd be brothers forever with?"},
                    {"type": "divider"},
                    {"type": "body", "text": "When was the last time\nyou spoke?"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark phone scrolling contact unsaved drift",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW IT HAPPENED",
                "content": [
                    {"type": "body", "text": "You didn't fight.\nYou didn't have a falling out.\nLife just happened."},
                    {"type": "divider"},
                    {"type": "body", "text": "Jobs. Cities. Marriages.\nTime zones.\n\nAnd slowly,\n'I'll call you tomorrow'\nbecame never."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "old messages dark phone last conversation year ago",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE SADDEST PART",
                "content": [
                    {"type": "body", "text": "The saddest part of growing up\nas a man\nisn't the responsibility."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's the silence\nwhere your friendships\nused to be."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "two men dark memory laugh together young",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT YOU STILL HAVE",
                "content": [
                    {"type": "body", "text": "That friendship isn't dead.\nIt's just dormant.\nOne message away\nfrom coming back to life."},
                    {"type": "divider"},
                    {"type": "body", "text": "He probably thinks about you too.\nHe's probably waiting\nfor the same thing you are:\nsomeone to go first."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "phone text dark message sending friend reconnect",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Male friendships die quietly.\nRevive one today.\nSend that text."},
                    {"type": "body", "text": "You don't need a reason.\nYou don't need to explain.\nJust: 'Hey. I was thinking about you.'"},
                    {"type": "cta_text", "text": "Tag the friend\nyou've been meaning to call.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Remember your best friend from school? The one you said you'd be brothers forever with? When was the last time you spoke?\n\nYou didn't fight. You didn't have a falling out. Life just happened. Jobs. Cities. Marriages. Time zones. And slowly, 'I'll call you tomorrow' became never.\n\nThe saddest part of growing up as a man isn't the responsibility. It's the silence where your friendships used to be.\n\nThat friendship isn't dead. It's dormant. One message away from coming back to life. He's probably waiting for the same thing you are: someone to go first.\n\nMale friendships die quietly. Revive one today. Send that text.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #malefriendship #oldfreinds #reconnect #mensmentalhealth #realmen #friendship #brothers #drift"
    },
    {
        "id": "U-03",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "Men Don't Have Support Systems",
        "music": "Arijit Singh — Phir Le Aya Dil (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark crisis alone no help invisible",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "When a woman goes through a crisis,\nshe has:\nfriends, family, support groups,\ntherapists, online communities.\n\nWhen a man goes through a crisis,\nhe has: himself."},
                    {"type": "divider"},
                    {"type": "body", "text": "That is the whole problem."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark statistics alone man support gap",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE SUPPORT GAP",
                "content": [
                    {"type": "stat_block", "text": "Women have an average of 4 close confidants"},
                    {"type": "stat_block", "text": "Men have an average of 1.5 close confidants"},
                    {"type": "stat_block", "text": "28% of men say they have nobody to talk to about personal problems"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark no structure alone no network",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MISSING INFRASTRUCTURE",
                "content": [
                    {"type": "body", "text": "It's not that men don't want support.\nIt's that the infrastructure\ndoesn't exist."},
                    {"type": "divider"},
                    {"type": "body", "text": "There are no 'men's nights.'\nNo 'bro circles.'\nNo normalized space\nwhere a man can say\n'I'm not okay'\nwithout judgment."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men dark sitting talking honest vulnerable rare",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT WE NEED TO BUILD",
                "content": [
                    {"type": "body", "text": "We don't need to wait\nfor institutions to build it.\nWe need to build it ourselves."},
                    {"type": "divider"},
                    {"type": "body", "text": "One honest conversation.\nOne friend who asks twice.\nOne group chat that goes deeper\nthan cricket scores."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "men dark circle safe space honest brotherhood",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Be that space\nfor another man.\nStart with:\n'I'm here if you need to talk.'\nAnd mean it."},
                    {"type": "body", "text": "You don't need\nto be a therapist.\nYou just need to be present."},
                    {"type": "cta_text", "text": "Share this.\nHelp build the infrastructure\nthat doesn't exist yet.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "When a woman goes through a crisis, she has: friends, family, support groups, therapists, online communities.\n\nWhen a man goes through a crisis, he has: himself.\n\nWomen have an average of 4 close confidants. Men have 1.5. 28% of men say they have nobody to talk to about personal problems.\n\nIt's not that men don't want support. It's that the infrastructure doesn't exist. No 'men's nights.' No 'bro circles.' No normalized space where a man can say 'I'm not okay' without judgment.\n\nBe that space for another man. Start with 'I'm here if you need to talk.' And mean it.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #supportsystem #malefriendship #mensmentalhealth #vulnerable #realmen #menscircle #connection #tribe"
    },
    {
        "id": "U-04",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "Your Boys Saved Your Life",
        "music": "Coldplay — Fix You (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "men terrace night dark laughing nothing important",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "You don't know this yet,\nbut those dumb nights\nwith your friends —\nthe ones where you did\nnothing important —"},
                    {"type": "divider"},
                    {"type": "body", "text": "those were the nights\nthat kept you alive."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men sitting terrace 2am dark talking stars",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MEDICINE",
                "content": [
                    {"type": "body", "text": "It wasn't therapy.\nIt wasn't a self-help book.\nIt was sitting on a terrace at 2 AM.\nTalking about nothing.\nLaughing about everything."},
                    {"type": "divider"},
                    {"type": "body", "text": "It was the friend who drove\n30 minutes just to sit with you.\nThe one who knew you weren't okay\nwithout asking."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man friend shoulder dark support spontaneous drive",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "NO PRESCRIPTION NEEDED",
                "content": [
                    {"type": "body", "text": "Those moments were medicine.\nYou just didn't have a prescription."},
                    {"type": "divider"},
                    {"type": "body", "text": "The friend who showed up\nwithout being asked.\nThe one who cracked a joke\nwhen the silence got too heavy.\nThe one who stayed\nuntil you were okay."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men older dark still friends brotherhood years later",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT YOU HAVE",
                "content": [
                    {"type": "body", "text": "You have a support system.\nYou just didn't call it that.\nYou called it 'the boys.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Those boys — those men —\nare the reason you made it\nthrough the hard years.\nEven if nobody ever\nsaid it out loud."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "men group dark together strong brotherhood bond",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Your boys aren't just friends.\nThey're your support system.\nTreat them like it."},
                    {"type": "body", "text": "Invest in those friendships\nbefore you need them.\nNot only when you do."},
                    {"type": "cta_text", "text": "Tag your boys below.\nTell them they matter.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "You don't know this yet, but those dumb nights with your friends — the ones where you did nothing important — those were the nights that kept you alive.\n\nIt wasn't therapy. It wasn't a self-help book. It was sitting on a terrace at 2 AM talking about nothing. Laughing about everything. The friend who drove 30 minutes just to sit with you.\n\nThose moments were medicine. You just didn't have a prescription.\n\nYou have a support system. You just called it 'the boys.' Those men are the reason you made it through the hard years. Even if nobody ever said it out loud.\n\nYour boys aren't just friends. They're your support system. Treat them like it.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #theboys #malefriendship #mensmentalhealth #friends #support #realmen #tribe #connection"
    },
    {
        "id": "U-05",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "The Funeral Test",
        "music": "Hans Zimmer — No Time for Caution",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "funeral dark coffin pallbearers men carrying",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "Here's a test:\n\nIf you died tomorrow,\nhow many men would carry\nyour coffin\nwho truly knew you?"},
                    {"type": "divider"},
                    {"type": "body", "text": "Not the work you.\nNot the Instagram you.\nThe real you."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man phone dark contacts hundreds alone",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE ILLUSION",
                "content": [
                    {"type": "body", "text": "Most men have\nhundreds of contacts\nand zero people\nwho know their pain."},
                    {"type": "divider"},
                    {"type": "body", "text": "We've confused\nnetworking with connection.\nFollowers with friends.\nPresence with intimacy."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark statistics loneliness epidemic men modern",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE LONELIEST GENERATION",
                "content": [
                    {"type": "stat_block", "text": "The loneliest generation of men in history has the most connections on paper"},
                    {"type": "stat_block", "text": "And the fewest in reality"},
                    {"type": "stat_block", "text": "One real conversation is worth a thousand group chats"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men dark real conversation deep meaningful bond",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT REAL LOOKS LIKE",
                "content": [
                    {"type": "body", "text": "Real friendship is:\nThe friend who knows\nyour worst fear.\nThe one who's seen you break.\nThe one who didn't leave."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not the one\nwho liked your last post.\nNot the one in the group chat\nwho never calls."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "two men dark talking real honest bond",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Don't collect contacts.\nBuild bonds.\n\nOne real conversation\nis worth\na thousand group chats."},
                    {"type": "body", "text": "Make sure you have\nsomeone who truly knows you.\nBefore you need them to."},
                    {"type": "cta_text", "text": "Share this with\nthe man who knows the real you.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Here's a test: If you died tomorrow, how many men would carry your coffin who truly knew you? Not the work you. Not the Instagram you. The real you.\n\nMost men have hundreds of contacts and zero people who know their pain. We've confused networking with connection. Followers with friends. Presence with intimacy.\n\nThe loneliest generation of men in history has the most connections on paper and the fewest in reality.\n\nReal friendship is: the friend who knows your worst fear. The one who's seen you break. The one who didn't leave.\n\nDon't collect contacts. Build bonds. One real conversation is worth a thousand group chats.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #funeraltest #malefriendship #mensmentalhealth #realconnection #loneliness #bonds #realmen #tribe"
    },
    {
        "id": "U-06",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "Bro Talk Is Therapy",
        "music": "A.R. Rahman — Khwaja Mere Khwaja (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "two men car night dark driving talking",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "Two men sitting in a car,\nstaring at the road,\ntalking about life at midnight —"},
                    {"type": "divider"},
                    {"type": "body", "text": "that IS therapy.\nIt just doesn't bill you\n₹2000 an hour."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men chai stall dark night street talking",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "HOW MEN OPEN UP",
                "content": [
                    {"type": "body", "text": "Men don't need a couch.\nThey need a drive.\nA chai stall at 1 AM.\nA terrace with no signal."},
                    {"type": "divider"},
                    {"type": "body", "text": "Men open up sideways —\nnot face to face,\nbut shoulder to shoulder.\nDoing something. Going somewhere.\nThat's when the truth comes out."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men dark terrace sitting stars honest night",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE FORMAT",
                "content": [
                    {"type": "body", "text": "Not: 'Let's sit down\nand talk about feelings.'\n\nBut: 'Come for a drive.\nI need to get out.'"},
                    {"type": "divider"},
                    {"type": "body", "text": "Not: 'How are you emotionally?'\n\nBut: 'Ek chai piyein?\nKuch hua kya?'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men talking dark movement walking shoulder open",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT THIS CREATES",
                "content": [
                    {"type": "body", "text": "A conversation on a drive\ncan do what years of\nburied silence couldn't."},
                    {"type": "divider"},
                    {"type": "body", "text": "Because the forward motion —\nthe road moving beneath you —\nmakes it easier\nto let things move out of you."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "car night dark two men drive open road",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Create space\nfor those conversations.\nNot formal.\nJust a drive.\nAnd silence.\nAnd presence."},
                    {"type": "body", "text": "Your friendship\nmight save his life.\nWithout either of you\nknowing it."},
                    {"type": "cta_text", "text": "Tag the friend\nyou need to go on a drive with.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "Two men sitting in a car, staring at the road, talking about life at midnight — that IS therapy. It just doesn't bill you ₹2000 an hour.\n\nMen don't need a couch. They need a drive. A chai stall at 1 AM. A terrace with no signal. Men open up sideways — shoulder to shoulder, doing something, going somewhere. That's when the truth comes out.\n\nNot: 'Let's talk about feelings.' But: 'Come for a drive.'\n\nA conversation on a drive can do what years of buried silence couldn't. Because the forward motion makes it easier to let things move out of you.\n\nCreate space for those conversations. Your friendship might save his life without either of you knowing it.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #brotalk #malefriendship #mensmentalhealth #drive #chai #therapy #realmen #connection"
    },
    {
        "id": "U-07",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "The Man Who Showed Up",
        "music": "Coldplay — Fix You (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark hospital waiting room friend arriving",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "You remember the friend\nwho showed up\nwhen your father was\nin the hospital."},
                    {"type": "divider"},
                    {"type": "body", "text": "He didn't bring advice.\nHe just brought himself.\nThat man saved you."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark job loss sitting friend beside",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHEN HE SHOWED UP",
                "content": [
                    {"type": "body", "text": "When you lost your job.\nWhen she left.\nWhen the diagnosis came in.\nWhen you couldn't explain\nwhy you were falling apart."},
                    {"type": "divider"},
                    {"type": "body", "text": "He showed up.\nWith nothing.\nWith everything."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "two men dark sitting silence presence no words",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE MOST POWERFUL THING",
                "content": [
                    {"type": "body", "text": "The most powerful thing\na man can do for another man\nisn't fix his problem."},
                    {"type": "divider"},
                    {"type": "body", "text": "It's sit with him in it.\nNo solutions.\nNo toxic positivity.\nJust: 'I'm here.\nThis sucks.\nI'm not going anywhere.'"}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark grateful friend beside him quiet",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT PRESENCE DOES",
                "content": [
                    {"type": "body", "text": "It tells him:\nyou are not invisible.\nyou are not alone.\nyou are worth\nsomeone showing up for."},
                    {"type": "divider"},
                    {"type": "body", "text": "That is the entire therapy.\nWrapped in presence."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "man dark walking toward friend dark road",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Be the man who shows up.\nNot with answers.\nWith presence."},
                    {"type": "body", "text": "Show up for your brother\nbefore he asks.\nBecause the asking\nis the hardest part."},
                    {"type": "cta_text", "text": "Tag the man\nwho showed up for you.\nLet him know it mattered.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "You remember the friend who showed up when your father was in the hospital. When you lost your job. When she left. He didn't bring advice. He just brought himself. That man saved you.\n\nThe most powerful thing a man can do for another man isn't fix his problem. It's sit with him in it. No solutions. No toxic positivity. Just: 'I'm here. This sucks. I'm not going anywhere.'\n\nIt tells him: you are not invisible. You are not alone. You are worth someone showing up for.\n\nBe the man who shows up. Not with answers. With presence.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #showup #malefriendship #mensmentalhealth #presence #support #realmen #brothers #tribe"
    },
    {
        "id": "U-08",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "Men Need Men",
        "music": "Hans Zimmer — No Time for Caution",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "men dark talking circle honest brotherhood heavy",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "There are conversations\nyou can only have\nwith another man."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not because women can't understand.\nBut because some burdens\nneed a witness\nwho carries the same weight."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark pressure provide burden shoulder weight",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT ONLY A BROTHER UNDERSTANDS",
                "content": [
                    {"type": "body", "text": "The pressure to provide.\nThe fear of failure as a man.\nThe confusion about what\nmasculinity even means anymore."},
                    {"type": "divider"},
                    {"type": "body", "text": "The quiet terror\nof aging without purpose.\nThese conversations need brothers.\nNot therapists.\nNot social media.\nBrothers."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men dark eye contact understanding nodding deep",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE 'ME TOO' THAT HEALS",
                "content": [
                    {"type": "body", "text": "When another man says\n'me too' —\nnot from theory,\nbut from experience —"},
                    {"type": "divider"},
                    {"type": "body", "text": "something unlocks.\nSomething that years of advice\ncouldn't touch.\nBecause shared experience\nisn't empathy.\nIt's recognition."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men dark together strength tribe purpose",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT WE WERE BUILT FOR",
                "content": [
                    {"type": "body", "text": "Men were not built\nto carry this alone.\nEvery culture that thrived\nhad a version of brotherhood."},
                    {"type": "divider"},
                    {"type": "body", "text": "The campfire circle.\nThe council of elders.\nThe warrior band.\n\nWe've lost it.\nWe need to rebuild it."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "men dark circle standing together strong tribe",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Find your circle.\nBuild your tribe.\n\nYou were never meant\nto carry this alone."},
                    {"type": "body", "text": "A man with brothers\nis a man who can survive anything.\nA man without them\nis simply surviving."},
                    {"type": "cta_text", "text": "Share this with your tribe.\nLet them know what they are.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "There are conversations you can only have with another man. Not because women can't understand. But because some burdens need a witness who carries the same weight.\n\nThe pressure to provide. The fear of failure as a man. The confusion about what masculinity even means anymore. The quiet terror of aging without purpose. These conversations need brothers. Not therapists. Not social media. Brothers.\n\nWhen another man says 'me too' from experience — something unlocks. Because shared experience isn't empathy. It's recognition.\n\nMen were not built to carry this alone. Every culture that thrived had a version of brotherhood.\n\nFind your circle. Build your tribe. You were never meant to carry this alone.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #menneedmen #malefriendship #mensmentalhealth #tribe #circle #realmen #brothers #connection"
    },
    {
        "id": "U-09",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "The Group Chat vs Reality",
        "music": "Arijit Singh — Phir Le Aya Dil (slowed)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "group chat phone dark memes notifications activity",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "The group chat:\n147 memes.\n23 cricket opinions.\n0 real conversations."},
                    {"type": "divider"},
                    {"type": "body", "text": "You're surrounded by men.\nAnd completely alone."}
                ],
                "source": ""
            },
            {
                "type": "stat",
                "bg_keyword": "dark man phone stats loneliness male friendship",
                "bg_style": "brightness(0.15) saturate(0.3)",
                "label": "THE DEPTH GAP",
                "content": [
                    {"type": "stat_block", "text": "60% of men say their male friendships lack emotional depth"},
                    {"type": "stat_block", "text": "71% of men wish they could be more vulnerable with friends"},
                    {"type": "stat_block", "text": "The group chat is alive. The men in it might be dying."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men together surface dark laughing but empty",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE ART WE'VE PERFECTED",
                "content": [
                    {"type": "body", "text": "We've perfected the art\nof being together\nwithout being close."},
                    {"type": "divider"},
                    {"type": "body", "text": "Of laughing together\nwithout knowing each other's pain.\nThe group chat is alive.\nBut the men in it\nmight be dying.\nAnd nobody would know\nuntil it's too late."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark typing phone real message breakthrough",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "ONE MESSAGE",
                "content": [
                    {"type": "body", "text": "What if one person\ndropped a real message\nin the group chat?"},
                    {"type": "divider"},
                    {"type": "body", "text": "'Yaar, life's been heavy lately.\nAnyone else feel like\nwe never actually talk anymore?'\n\nWatch what happens.\nWatch who responds."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "group chat real conversation dark breakthrough message",
                "bg_style": "brightness(0.25) saturate(0.4)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "Drop one real message\nin the group chat today.\nBreak the pattern.\nWatch what happens."},
                    {"type": "body", "text": "Someone in that chat\nis waiting for exactly this.\nThey just need someone\nto go first."},
                    {"type": "cta_text", "text": "Send this to your group chat.\nLet it be the conversation starter.\n\nFollow @mensrise.in"}
                ],
                "source": ""
            }
        ],
        "caption": "The group chat: 147 memes. 23 cricket opinions. 0 real conversations. You're surrounded by men. And completely alone.\n\n60% of men say their male friendships lack emotional depth. 71% of men wish they could be more vulnerable with friends.\n\nWe've perfected the art of being together without being close. Of laughing together without knowing each other's pain. The group chat is alive. But the men in it might be dying. And nobody would know until it's too late.\n\nDrop one real message in the group chat today. Break the pattern. Watch what happens.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #groupchat #malefriendship #mensmentalhealth #real #vulnerable #depth #realmen #connection"
    },
    {
        "id": "U-10",
        "series": "Brotherhood",
        "series_code": "U",
        "title": "A Man's Promise",
        "music": "Coldplay — Fix You (instrumental)",
        "slides": [
            {
                "type": "hook",
                "bg_keyword": "man dark reading screen words light brotherhood",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "BROTHERHOOD",
                "content": [
                    {"type": "headline", "text": "To every man reading this —\nfrom us,\nmen who've also been silent."},
                    {"type": "divider"},
                    {"type": "body", "text": "We see you."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark morning alarm check everyone invisible",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WE SEE YOU",
                "content": [
                    {"type": "body", "text": "The morning alarms.\nThe empty lunches.\nThe calls you make\nto check on everyone\nwhile nobody calls you."},
                    {"type": "divider"},
                    {"type": "body", "text": "The 'I'm fine'\nthat was never fine.\n\nWe see it\nbecause we live it."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "man dark promise commitment brotherhood oath",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "THE PROMISE",
                "content": [
                    {"type": "body", "text": "I promise to check on\none man today.\nTo listen without fixing.\nTo sit without advising."},
                    {"type": "divider"},
                    {"type": "body", "text": "To say 'me too'\ninstead of 'man up.'\n\nTo build a brotherhood\nthat doesn't require\na crisis to activate."}
                ],
                "source": ""
            },
            {
                "type": "body",
                "bg_keyword": "men dark standing together strong community rise",
                "bg_style": "brightness(0.2) saturate(0.3)",
                "label": "WHAT WE'RE BUILDING",
                "content": [
                    {"type": "body", "text": "A space where men\ncan be honest\nwithout losing respect.\nStrong without being silent.\nVulnerable without being judged."},
                    {"type": "divider"},
                    {"type": "body", "text": "Not a movement.\nA brotherhood.\n\nOne man at a time."}
                ],
                "source": ""
            },
            {
                "type": "cta",
                "bg_keyword": "men dark rising together mensrise community follow",
                "bg_style": "brightness(0.25) saturate(0.5)",
                "label": "@mensrise.in",
                "content": [
                    {"type": "headline", "text": "This is @mensrise.in\nFollow if you believe\nmen deserve to be heard."},
                    {"type": "body", "text": "Share if you know a man\nwho needs this.\n\nWe're building it\ntogether."},
                    {"type": "cta_text", "text": "Tag every man in your life\nwho needs this community.\n\nFollow @mensrise.in — We rise together."}
                ],
                "source": ""
            }
        ],
        "caption": "To every man reading this — from us, men who've also been silent.\n\nWe see you. The morning alarms. The empty lunches. The calls you make to check on everyone while nobody calls you. The 'I'm fine' that was never fine. We see it because we live it.\n\nI promise to check on one man today. To listen without fixing. To sit without advising. To say 'me too' instead of 'man up.' To build a brotherhood that doesn't require a crisis to activate.\n\nA space where men can be honest without losing respect. Strong without being silent. Vulnerable without being judged.\n\nNot a movement. A brotherhood. One man at a time.\n\nFollow @mensrise.in — We rise together.\n\n#mensrise",
        "hashtags": "#brotherhood #mensrise #promise #malefriendship #mensmentalhealth #community #tribe #realmen #mensrise #werisetogether"
    },
]
