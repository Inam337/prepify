"""Rebuild the English skill-test JSONs (docs/eng/skills/*.json) from the PCTB 'English Grammar & Composition IX-X' book content,
then regenerate the PDFs:   python tools/mk_eng_book_content.py   (writes JSON + runs mk_eng_skills for the changed names)."""
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng_book_writing as W
import eng_book_grammar as G
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + '/docs/eng/skills/'

def save(name, title, marks, time, sections):
    json.dump(dict(title=title, marks=marks, time=time, sections=sections), open(OUT + name + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def sec(head, marks, items, style='rom', intro=None, or_=False):
    d = dict(head=head, marks=marks, style=style, items=items)
    if intro: d['intro'] = intro
    if or_: d['or'] = True
    return d

# ---- story / letter (any 4 of 7)
save('story_full', 'Story Writing – Any 4 out of 7', 32, '60 Minutes',
     [sec('Q.1  Develop any four of the following outlines into stories and write the moral of each.', '8 × 4 = 32', W.STORIES, 'num')])
save('letter_full', 'Letters and Applications – Any 4 out of 7', 32, '60 Minutes',
     [sec('Q.1  Write any four of the following letters / applications.', '8 × 4 = 32', W.LETTERS, 'num')])

# ---- passages
save('passage_full', 'Passage Comprehension – Any 4 out of 7', 40, '90 Minutes', W.PASSAGES_FULL)
def one_passage(p, title):
    s = dict(p); s['head'] = 'Q.1  Read the passage carefully and answer the questions at the end.'
    s['marks'] = '2 × 5 = 10'; s['style'] = 'rom'; s['or'] = False
    save(title[0], title[1], 10, '25 Minutes', [s])
one_passage(W.P_ANTS, ('passage_A', 'Passage Comprehension – Set A'))
one_passage(W.P_CAMP, ('passage_B', 'Passage Comprehension – Set B'))

# ---- writing sets (letter OR story OR dialogue)
BOY = W.S("Write a story with the moral \"No one trusts a liar\" (The Boy Who Cried \"Wolf\").",
 "The Boy Who Cried \"Wolf\"\n\nThere lived a shepherd boy in a village near a pasture. He took the village sheep and goats to graze and looked after them carefully, so all the villagers trusted him.\n\nOne fine morning he thought of making fun of the villagers. He climbed a hill and cried aloud, \"Wolf! Wolf!\" The villagers rushed to the pasture armed with sticks, but found no wolf. The naughty boy laughed at them. After a few days he repeated the trick and the worried villagers again came running, only to find him laughing.\n\nOne day a wolf really did come. The boy cried at the top of his voice, but the villagers thought that he was joking again and no one came. The wolf killed some sheep and goats and injured the boy. He learnt his lesson and never tricked anyone again.\n\nMoral: No one trusts a liar.")
TAILOR = W.S("Write a story on the proverb \"Look before you leap\" (The Tailor and the Elephant).",
 "The Tailor and the Elephant\n\nA tailor ran a shop in a town. An elephant used to pass his shop every day on the way to the river, and the kind tailor gave him a bun each time. In course of time they became good friends.\n\nOne day the tailor had a dispute with a customer and was feeling cross. When the elephant put his trunk through the window for the usual bun, the tailor pricked it with a needle. The elephant was hurt, but he silently went his way to drink.\n\nAfter drinking, the elephant filled his trunk with dirty, muddy water. He came back, put his trunk into the shop and emptied it. The whole shop was plastered with mud and all the fine dresses of the customers were spoiled. The tailor was sad, but it was too late.\n\nMoral: Look before you leap.")
def writing(name, title, letter, story, dlg):
    save(name, title, 8, '20 Minutes', [
        sec('Q.1  Write a letter / application', '8', [letter], 'none'),
        sec('Write a story', '8', [story], 'none', or_=True),
        sec('Write a dialogue', '8', [dlg], 'none', or_=True)])
writing('writing_A', 'Letter / Story / Dialogue – Set A', W.LETTERS_EXTRA[1], BOY, W.DIALOGUES[0])
writing('writing_B', 'Letter / Story / Dialogue – Set B', W.LETTERS_EXTRA[2], TAILOR, W.DIALOGUES[3])

# ---- translation (tenses)
drop = {3, 9, 15, 24, 30, 43, 47, 21}          # 58 -> 50 sentences
T50 = [t for i, t in enumerate(G.TRANS) if i not in drop]; assert len(T50) == 50, len(T50)
save('translation_full', 'Translation – Urdu to English (Attempt 40 out of 50)', 40, '50 Minutes',
     [sec('Q.1  Translate any forty of the following sentences into English.', '1 × 40 = 40', T50, 'num')])
save('translation_A', 'Translation – Urdu to English – Set A', 5, '12 Minutes',
     [sec('Q.1  Translate any five of the following sentences into English.', '1 × 5 = 5', G.TRANS_A)])
save('translation_B', 'Translation – Urdu to English – Set B', 5, '12 Minutes',
     [sec('Q.1  Translate any five of the following sentences into English.', '1 × 5 = 5', G.TRANS_B),
      sec(G.PARA_B[0], '5', [dict(q='', a=G.PARA_B[1], ur=False)], 'none', or_=True)])

# ---- active / passive voice
save('voice_full', 'Change the Voice – Full Test (Attempt 30 out of 40)', 30, '40 Minutes',
     [sec('Q.1  Change the voice of any thirty of the following sentences.', '1 × 30 = 30', G.VOICE, 'num')])
save('voice_A', 'Change the Voice – Active / Passive – Set A', 5, '10 Minutes',
     [sec('Q.1  Change the voice of any five of the following sentences.', '1 × 5 = 5', G.VOICE_A)])
save('voice_B', 'Change the Voice – Active / Passive – Set B', 5, '10 Minutes',
     [sec('Q.1  Change the voice of any five of the following sentences.', '1 × 5 = 5', G.VOICE_B)])

# ---- idioms / expressive words (book Ch.1 K)
cmp12 = [G.comp(i) for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]
col12 = [G.coll(i) for i in (0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12)]
snd12 = [G.snd(i) for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)]
save('idioms_full', 'Idioms and Expressive Words – Full Test (Attempt 30 out of 36)', 30, '45 Minutes',
     [sec('Q.1  Complete any ten of the following idiomatic comparisons.', '1 × 10 = 10', cmp12),
      sec('Q.2  Fill in the blanks with the correct collective noun (any ten).', '1 × 10 = 10', col12),
      sec('Q.3  Write the correct word for the sound made by each (any ten).', '1 × 10 = 10', snd12)])
save('idioms_A', 'Idioms, Phrases and Words – Set A', 5, '12 Minutes',
     [sec('Q.1  Use any five out of eight words / phrases / idioms in your sentences.', '1 × 5 = 5', G.USE_A)])
save('idioms_B', 'Idioms, Phrases and Words – Set B', 5, '12 Minutes',
     [sec('Q.1  Use any five out of eight words / phrases / idioms in your sentences.', '1 × 5 = 5', G.USE_B)])

names = ['story_full', 'letter_full', 'passage_full', 'passage_A', 'passage_B', 'writing_A', 'writing_B', 'translation_full', 'translation_A', 'translation_B',
         'voice_full', 'voice_A', 'voice_B', 'idioms_full', 'idioms_A', 'idioms_B']
if '--no-pdf' not in sys.argv:
    subprocess.check_call([sys.executable, '-X', 'utf8', ROOT + '/tools/mk_eng_skills.py'] + names)
