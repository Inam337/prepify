# Content for English skill tests: Urdu->English translation (Tenses), Active/Passive voice, idioms / expressive words.
# Source: "English Grammar & Composition IX-X" (PCTB) - Ch.1 Vocabulary (K. Expressive words and phrases), Ch.3 Tenses, Ch.4 Active & Passive Voice.
# English keys are the book's own model sentences; Urdu prompts are written for the English sentence.

def T(ur, en): return {'q': ur, 'ur': True, 'a': en}

# ------------------------------------------------------------ TRANSLATION (book Ch.3 Tenses) : grouped by tense
TRANS = [  # 56 sentences
 # to be / has / have / had
 T("پاکستان میرا پیارا وطن ہے۔", "Pakistan is my dear homeland."),
 T("وہ بہت چالاک آدمی تھا۔", "He was a very cunning man."),
 T("ہمارے سپاہی بہادر تھے۔", "Our soldiers were brave."),
 T("اس کے پاس ایک چاقو ہے۔", "He has a knife."),
 T("ان کے پاس بہت سی کتابیں ہیں۔", "They have many books."),
 T("بھکاری کے پاس ایک پیالہ تھا۔", "The beggar had a bowl."),
 # present indefinite
 T("وہ اچھی کتابیں پڑھتا ہے۔", "He reads good books."),
 T("ہم اپنا کام خود کرتے ہیں۔", "We do our work ourselves."),
 T("بکری دودھ دیتی ہے۔", "The goat gives milk."),
 T("وہ باقاعدگی سے ورزش نہیں کرتا۔", "He does not take exercise regularly."),
 T("ہم باکسنگ پسند نہیں کرتے۔", "We do not like boxing."),
 T("اچھے لڑکے کسی کو گالی نہیں دیتے۔", "Good boys do not abuse anyone."),
 # present continuous
 T("لڑکا امتحان کی اچھی تیاری کر رہا ہے۔", "The boy is preparing well for the examination."),
 T("ماہی گیر مچھلیاں پکڑ رہے ہیں۔", "The fishermen are catching fish."),
 T("میں اپنی گھڑی تلاش کر رہا ہوں۔", "I am looking for my watch."),
 T("بچے شور نہیں مچا رہے۔", "Children are not making a noise."),
 T("کیا بچہ سو رہا ہے؟", "Is the baby sleeping?"),
 T("مہمان یہاں کب پہنچ رہے ہیں؟", "When are the guests arriving here?"),
 # present perfect
 T("اس لڑکے نے سبق یاد کر لیا ہے۔", "That boy has learnt the lesson."),
 T("امجد نے انعام جیت لیا ہے۔", "Amjad has won the prize."),
 T("برسات کا موسم شروع ہو گیا ہے۔", "The rainy season has set in."),
 T("اس نے کتاب نہیں پھاڑی۔", "He has not torn the book."),
 T("کیا تم نے اپنا کام مکمل کر لیا ہے؟", "Have you finished your work?"),
 T("انہوں نے اپنا کام مکمل کیوں نہیں کیا؟", "Why have they not completed their work?"),
 # present perfect continuous
 T("بچہ دو گھنٹے سے رو رہا ہے۔", "The child has been weeping for two hours."),
 T("ہم کئی دنوں سے تمہارا انتظار کر رہے ہیں۔", "We have been waiting for you for several days."),
 T("اسلم دوپہر سے پتنگ اڑا رہا ہے۔", "Aslam has been flying the kite since noon."),
 T("وہ دو دن سے ورزش نہیں کر رہا۔", "He has not been taking exercise for two days."),
 # past indefinite
 T("ہم نے دریا عبور کیا۔", "We crossed the river."),
 T("حامد نے انعام جیتا۔", "Hamid won a prize."),
 T("دادی جان نے ہمیں ایک عجیب کہانی سنائی۔", "The grandmother told us a strange story."),
 T("تم نے اپنا وعدہ پورا نہیں کیا۔", "You did not fulfil your promise."),
 T("پولیس نے چور کو گرفتار نہیں کیا۔", "The police did not arrest the thief."),
 T("اس نے تمہیں کیوں بے عزت کیا؟", "Why did he insult you?"),
 # past continuous
 T("وہ تیز دوڑ رہا تھا۔", "He was running fast."),
 T("بچے شور مچا رہے تھے۔", "Children were making a noise."),
 T("میرے والد اپنے دوستوں کا انتظار کر رہے تھے۔", "My father was waiting for his friends."),
 T("صبح بارش ہو رہی تھی۔", "It was raining in the morning."),
 # past perfect
 T("ہم یہ خبر پہلے ہی سن چکے تھے۔", "We had already heard this news."),
 T("میں نے 1986ء سے پہلے اپنی جائیداد فروخت نہیں کی تھی۔", "I had not sold my property before 1986."),
 # future
 T("وہ کل لاہور جائے گا۔", "He will go to Lahore tomorrow."),
 T("ہم اپنا فرض ادا کریں گے۔", "We shall do our duty."),
 T("وہ خط لکھ رہا ہو گا۔", "He will be writing a letter."),
 T("میں اس مسئلے پر غور نہیں کروں گا۔", "I shall not consider this problem."),
 # passive voice (book's passive chapters)
 T("ہر سال قذافی سٹیڈیم میں میچ کھیلے جاتے ہیں۔", "Matches are played at the Gaddafi Stadium every year."),
 T("صبح کے وقت گائے کا دودھ دوہا جاتا ہے۔", "The cow is milked in the morning."),
 T("دریاؤں پر ڈیم بنائے جاتے ہیں۔", "Dams are built on rivers."),
 T("مجھے انعام دیا جاتا ہے۔", "I am given a prize."),
 T("خطوط ڈاک میں ڈالے جا رہے ہیں۔", "Letters are being posted."),
 T("پتنگیں اڑائی جا رہی ہیں۔", "Kites are being flown."),
 T("آپ کی درخواست پر غور کیا جا رہا ہے۔", "Your application is being considered."),
 T("طلبہ کی جوابی کاپیاں جانچی جا چکی ہیں۔", "Students' answer books have been marked."),
 T("بہت سی کتابیں اس موضوع پر لکھی گئی ہیں۔", "Many books have been written on this topic."),
 T("یہ خط واپس نہیں کیا گیا۔", "This letter has not been returned."),
 T("دشمن کا قلعہ فتح کیا گیا۔", "The enemy fort was captured."),
 T("چور کو پکڑ لیا گیا۔", "The thief was caught."),
 T("کھانا پکایا جا رہا تھا۔", "The food was being cooked."),
 T("خط ڈاکیے نے پہنچا دیا ہو گا۔", "The letter will have been delivered by the postman."),
]
assert len(TRANS) >= 56
# 8-sentence sets: indices into a second pool of different sentences
TRANS_A = [
 T("ہم صبح سویرے اٹھتے ہیں۔", "We get up early in the morning."),
 T("لڑکیاں گانے گا رہی ہیں۔", "The girls are singing songs."),
 T("کتے نے خرگوش کو پکڑ لیا ہے۔", "The dog has caught the rabbit."),
 T("وہ ایک گھنٹے سے کھیل رہا ہے۔", "He has been playing for one hour."),
 T("میں نے ایک کیمرہ خریدا۔", "I bought a camera."),
 T("لوگ پتنگیں اڑا رہے تھے۔", "People were flying kites."),
 T("اس نے خط نہیں لکھا۔", "He did not write the letter."),
 T("ہم کل پکنک پر جائیں گے۔", "We shall go on a picnic tomorrow."),
]
TRANS_B = [
 T("وہ ہر روز سکول وقت پر پہنچتا ہے۔", "He reaches school in time every day."),
 T("چوزے دوڑ رہے ہیں۔", "The chicks are running."),
 T("ہم نے یہ گیت سنے ہیں۔", "We have heard the songs."),
 T("کھلاڑی صبح سے فٹ بال کھیل رہے ہیں۔", "The players have been playing football since morning."),
 T("ہم نے ریل گاڑی پکڑ لی۔", "We boarded the train."),
 T("ہم گہری نیند سو رہے تھے۔", "We were sleeping soundly."),
 T("کھانا کھایا جا چکا ہے۔", "The meal has been eaten."),
 T("وہ کل اپنے دوست کو خط لکھے گا۔", "He will write a letter to his friend tomorrow."),
]
PARA_B = ("Write a paragraph of ten (10) sentences on the following topic: My School",
 "My School\n\nI study in Government High School. It is a large two-storey building with a green playground. Our school has about thirty rooms, a library, a science laboratory and a computer lab. There are about one thousand students and forty teachers. Our Principal is a kind and hard-working man. Our teachers are well qualified and take great interest in our studies. We start the day with the national anthem. Besides studies, we take part in games, debates and speech competitions. Every year our school stands first in the annual examination of the Board. I love my school very much and I am proud of it.")

# ------------------------------------------------------------ ACTIVE / PASSIVE (book Ch.3 passive lessons and Ch.4 'Active and Passive Voice')
def V(q, a, rule): return {'q': q, 'ur': False, 'a': a + ' [Rule: %s]' % rule}
R = dict(pi='is/am/are + V3', pc='is/am/are + being + V3', pp='has/have + been + V3',
         ps='was/were + V3', pt='was/were + being + V3', ppp='had + been + V3', fi='will/shall + be + V3', fp='will/shall + have + been + V3',
         act='Subject + verb (active)', mod='modal + be + V3')
VOICE = [  # book's own exercise sentences and model sentences
 V("She likes apples.", "Apples are liked by her.", R['pi']),
 V("The boy is climbing the wall.", "The wall is being climbed by the boy.", R['pc']),
 V("We did not hear a sound.", "A sound was not heard by us.", R['ps']),
 V("They have bought a horse.", "A horse has been bought by them.", R['pp']),
 V("The Board has given me a gold medal.", "I have been given a gold medal by the Board.", R['pp']),
 V("He praised the boy for his courage.", "The boy was praised by him for his courage.", R['ps']),
 V("The teacher was helping the students.", "The students were being helped by the teacher.", R['pt']),
 V("Why were they beating the boy?", "Why was the boy being beaten by them?", R['pt']),
 V("They have not done their job.", "Their job has not been done by them.", R['pp']),
 V("A car ran over an old man.", "An old man was run over by a car.", R['ps']),
 V("He will give you a box of chocolates.", "You will be given a box of chocolates by him.", R['fi']),
 V("He had told me to do it.", "I had been told by him to do it.", R['ppp']),
 V("They had not done their home task.", "Their home task had not been done by them.", R['ppp']),
 V("We shall have finished our work by March next.", "Our work will have been finished by us by March next.", R['fp']),
 V("He took away my books.", "My books were taken away by him.", R['ps']),
 V("The sudden noise frightened the child.", "The child was frightened by the sudden noise.", R['ps']),
 V("We use milk for making cheese.", "Milk is used by us for making cheese.", R['pi']),
 V("Why is he mending the chair?", "Why is the chair being mended by him?", R['pc']),
 V("The doctor asked her to stay in bed.", "She was asked by the doctor to stay in bed.", R['ps']),
 V("They caught the thief.", "The thief was caught by them.", R['ps']),
 V("The mother loves the children.", "The children are loved by the mother.", R['pi']),
 V("They are buying this house.", "This house is being bought by them.", R['pc']),
 V("She has not beaten the dog.", "The dog has not been beaten by her.", R['pp']),
 V("She bought five video films.", "Five video films were bought by her.", R['ps']),
 V("Why did she write such a letter?", "Why was such a letter written by her?", R['ps']),
 V("She was teaching the students.", "The students were being taught by her.", R['pt']),
 V("They had gained nothing.", "Nothing had been gained by them.", R['ppp']),
 V("He will write a letter.", "A letter will be written by him.", R['fi']),
 V("We shall have killed the snake.", "The snake will have been killed by us.", R['fp']),
 V("Khurshid helps Naushaba.", "Naushaba is helped by Khurshid.", R['pi']),
 # passive -> active (from the passive lessons)
 V("Matches are played at the Gaddafi Stadium every year.", "People play matches at the Gaddafi Stadium every year.", R['act']),
 V("The cow is milked in the morning.", "They milk the cow in the morning.", R['act']),
 V("Letters are being posted.", "They are posting letters.", R['act']),
 V("Your application is being considered.", "They are considering your application.", R['act']),
 V("A warrant has been issued against him.", "The court has issued a warrant against him.", R['act']),
 V("The door of the car was opened by the driver.", "The driver opened the door of the car.", R['act']),
 V("The picture is made by the boy.", "The boy makes the picture.", R['act']),
 V("Naushaba is helped by Khurshid.", "Khurshid helps Naushaba.", R['act']),
 V("A letter was written by Ali.", "Ali wrote a letter.", R['act']),
 V("The lesson will be learnt by the students.", "The students will learn the lesson.", R['act']),
]
VOICE_A = [
 V("The teacher praises the students.", "The students are praised by the teacher.", R['pi']),
 V("The boys are flying kites.", "Kites are being flown by the boys.", R['pc']),
 V("The farmer has sold the cow.", "The cow has been sold by the farmer.", R['pp']),
 V("The girl sang a song.", "A song was sung by the girl.", R['ps']),
 V("They were repairing the road.", "The road was being repaired by them.", R['pt']),
 V("He will invite us.", "We shall be invited by him.", R['fi']),
 V("You must obey your parents.", "Your parents must be obeyed by you.", R['mod']),
 V("The letter was written by Ahmad.", "Ahmad wrote the letter.", R['act']),
]
VOICE_B = [
 V("Hamid drives the car.", "The car is driven by Hamid.", R['pi']),
 V("The cook is preparing dinner.", "Dinner is being prepared by the cook.", R['pc']),
 V("The students have finished their work.", "Their work has been finished by the students.", R['pp']),
 V("The police caught the robbers.", "The robbers were caught by the police.", R['ps']),
 V("Nasir had written the letter.", "The letter had been written by Nasir.", R['ppp']),
 V("She will bake a cake.", "A cake will be baked by her.", R['fi']),
 V("Honesty is praised by everyone.", "Everyone praises honesty.", R['act']),
 V("The tree was cut down by the woodcutter.", "The woodcutter cut down the tree.", R['act']),
]

# ------------------------------------------------------------ IDIOMS / EXPRESSIVE WORDS (book Ch.1 section K)
def I(q, a): return {'q': q, 'ur': False, 'a': a}
COMPARE = [('bitter', 'gall'), ('black', 'coal / night'), ('blind', 'a bat'), ('bold', 'a lion'), ('brittle', 'glass'), ('busy', 'a bee'), ('clear', 'crystal'), ('cold', 'ice'),
 ('dry', 'bone / dust'), ('firm', 'a rock'), ('green', 'grass'), ('hard', 'stone / flint'), ('heavy', 'lead'), ('hot', 'fire'), ('loud', 'thunder'), ('pale', 'a ghost'),
 ('quick', 'lightning'), ('smooth', 'velvet'), ('still', 'the grave / death'), ('stupid', 'a donkey'), ('sure', 'death'), ('sweet', 'honey'), ('ugly', 'a toad'),
 ('warm', 'wool'), ('white', 'snow'), ('blind', 'a bat')]
COLLECT = [('assembly', 'people'), ('brood', 'chickens / hens'), ('board', 'directors'), ('bunch', 'flowers / grapes / keys'), ('bundle', 'hay / sticks'), ('choir', 'singers'), ('clump', 'trees'),
 ('crew', 'sailors'), ('fleet', 'ships'), ('flock', 'geese / sheep'), ('gallery', 'pictures'), ('gang', 'labourers / robbers / thieves'), ('herd', 'cattle'), ('hive', 'bees'),
 ('litter', 'puppies'), ('pack', 'hounds / wolves'), ('range', 'hills / mountains'), ('shoal', 'fish'), ('troupe', 'actors'), ('team', 'players / oxen'), ('suite', 'rooms'), ('quiver', 'arrows')]
SOUNDS = [('dogs', 'bark'), ('bulls', 'bellow'), ('goats / kids', 'bleat'), ('donkeys', 'bray'), ('flies / bees', 'buzz'), ('geese', 'cackle'), ('crows / rooks', 'caw'), ('hens', 'cluck'),
 ('doves / pigeons', 'coo'), ('frogs / ravens', 'croak'), ('cocks', 'crow'), ('bears / tigers', 'growl'), ('serpents / snakes', 'hiss'), ('owls', 'hoot'), ('jackals / wolves', 'howl'),
 ('cats', 'mew'), ('horses', 'neigh'), ('ducks', 'quack'), ('lions / guns', 'roar'), ('mice', 'squeak'), ('elephants', 'trumpet'), ('birds / sparrows', 'twitter'), ('dog / foxes', 'yelp'), ('cattle', 'moo / bellow')]
SPELL = ['absence', 'acknowledge', 'across', 'address', 'already', 'altogether', 'amongst', 'beginning', 'believe', 'breathe', 'business', 'conquer', 'describe', 'divine', 'excellent', 'February', 'foreign',
 'government', 'grammar', 'height', 'knowledge', 'laboratory', 'length', 'library', 'marriage', 'necessary', 'niece', 'occasion', 'parallel', 'privilege', 'receive', 'separate', 'success', 'surprise', 'thorough', 'truly', 'usually', 'Wednesday', 'whether', 'writing']

def comp(i): a, b = COMPARE[i]; return I('as %s as ______' % a, 'as %s as %s' % (a, b))
def coll(i): a, b = COLLECT[i]; return I('a ______ of %s' % b.split(' / ')[0], 'a %s of %s' % (a, b))
def snd(i): a, b = SOUNDS[i]; return I('%s ______' % a, '%s %s' % (a, b))
def use(i): a, b = COMPARE[i]; return I('as %s as %s' % (a, b), 'Meaning: very %s.\nSentence: His hands were as %s as %s in the winter morning.' % (a, a, b.split(' / ')[0]))

# Hand-written sentences for Set A/B 'use in a sentence' items (book K list)
USE_A = [
 I("as busy as a bee", "Meaning: always working hard.\nSentence: My mother is as busy as a bee before Eid."),
 I("as quick as lightning", "Meaning: very fast.\nSentence: The cheetah ran as quick as lightning."),
 I("as sweet as honey", "Meaning: very pleasant.\nSentence: Her voice is as sweet as honey."),
 I("a flock of sheep", "Meaning: a group of sheep.\nSentence: The shepherd was guarding a flock of sheep."),
 I("a bunch of keys", "Meaning: a number of keys tied together.\nSentence: The watchman carried a bunch of keys."),
 I("the lion roars", "Meaning: the lion makes a deep loud sound.\nSentence: We heard the lion roar in the zoo."),
 I("a pack of wolves", "Meaning: a group of wolves.\nSentence: A pack of wolves attacked the village at night."),
 I("as stubborn as a donkey", "Meaning: very obstinate.\nSentence: He is as stubborn as a donkey and never listens to advice."),
]
USE_B = [
 I("as cold as ice", "Meaning: very cold.\nSentence: The water of the river was as cold as ice."),
 I("as firm as a rock", "Meaning: very firm and steady.\nSentence: Quaid-e-Azam's will was as firm as a rock."),
 I("as white as snow", "Meaning: perfectly white.\nSentence: The bride's dress was as white as snow."),
 I("a shoal of fish", "Meaning: a large group of fish.\nSentence: We saw a shoal of fish swimming in the pond."),
 I("a herd of cattle", "Meaning: a group of cattle.\nSentence: A herd of cattle was grazing in the field."),
 I("the cock crows", "Meaning: the cock makes its loud call.\nSentence: The cock crows early in the morning."),
 I("as bold as a lion", "Meaning: very brave.\nSentence: The soldier was as bold as a lion in the battle."),
 I("a swarm / hive of bees", "Meaning: a group of bees.\nSentence: The boy ran away when a hive of bees buzzed over him."),
]
