TITLE = 'Bioenergetics'
S = [
    # Exercise MCQs 1, 2, 4, 5, 6, 7, 8, 10 (MCQs 3 and 9 are deleted in the ALP)
    ("When we get energy from ATP, which bonds are broken?", "P-P bonds", ["C-H bonds", "C-N bonds", "C-O bonds"], "Exercise MCQ 1", "The bond between two phosphates is a high-energy bond."),
    ("Light reactions of photosynthesis occur in:", "Thylakoids of chloroplasts", ["Plasma membrane of cell", "Cytoplasm of cell", "Stroma of chloroplasts"], "Exercise MCQ 2", "Light reactions take place on the thylakoid membranes."),
    ("Which wavelengths of light are absorbed to maximum by chlorophylls?", "Red and blue", ["Green and blue", "Green and red", "Only green"], "Exercise MCQ 4", "Chlorophyll-a absorbs blue and red wavelengths."),
    ("When yeast ferments glucose, the products are:", "Alcohol and CO2", ["Alcohol and water", "Lactic acid", "CO2 and H2O"], "Exercise MCQ 5", "Pyruvic acid is broken down into ethyl alcohol and CO2."),
    ("Where do the dark reactions of photosynthesis occur?", "Stroma of chloroplast", ["Thylakoids of chloroplast", "Outer membrane", "Cytoplasm"], "Exercise MCQ 6", "Dark reactions take place in the stroma."),
    ("Which molecule donates electrons in the light-dependent reactions of photosynthesis?", "Water", ["NADPH", "Oxygen", "Carbon dioxide"], "Exercise MCQ 7", "Light breaks water; hydrogen atoms give electrons to chlorophyll."),
    ("Which process in aerobic respiration produces the most ATP?", "Electron transport chain", ["Glycolysis", "Krebs cycle", "Fermentation"], "Exercise MCQ 8", "The electron transport chain yields the largest number of ATP."),
    ("What is a common byproduct of anaerobic respiration in animal cells?", "Lactic acid", ["Oxygen", "Water", "Carbon dioxide"], "Exercise MCQ 10", "Pyruvic acid is converted into lactic acid in muscles."),
    # 8.1 ATP
    ("Bioenergetics is the study of:", "energy transformations in living organisms", ["structure of cell organelles", "digestion of food", "inheritance of traits"], "Introduction (pp. 119-120)", "It covers processes like respiration and photosynthesis."),
    ("In oxidation, a molecule:", "loses electrons", ["gains electrons", "gains hydrogen only", "loses protons only"], "Introduction (p. 119)", "In reduction a molecule gains electrons."),
    ("The special energy currency used by cells is a nucleotide called:", "adenosine triphosphate", ["adenosine monophosphate", "nicotinamide adenine dinucleotide", "flavin adenine dinucleotide"], "8.1 (p. 120)", "It is abbreviated as ATP."),
    ("The three subunits of an ATP molecule are:", "adenine, ribose and three phosphate groups", ["guanine, ribose and two phosphate groups", "adenine, glucose and three phosphate groups", "thymine, deoxyribose and three phosphate groups"], "8.1 (p. 120)", "Adenine is a nitrogenous base and ribose is a five-carbon sugar."),
    ("The scientist who proposed in 1941 that ATP is the main energy-transfer molecule was:", "Fritz Lipmann", ["Melvin Calvin", "Hans Krebs", "Robert Hooke"], "8.1 (p. 120)", "He was a Nobel prize winner."),
    ("About how much energy is released by breaking one phosphate bond per mole of ATP?", "7.3 kcal", ["3.6 kcal", "36 kcal", "73 kcal"], "8.1 (p. 121)", "This equals about 7,300 calories."),
    ("When the outer high-energy bond of ATP breaks, ATP becomes:", "ADP and inorganic phosphate", ["AMP and two phosphates", "NADP and phosphate", "glucose and phosphate"], "8.1 (p. 121)", "ADP is adenosine diphosphate."),
    # 8.2 Photosynthesis
    ("Which of these is the by-product of photosynthesis?", "Oxygen", ["Carbon dioxide", "Glucose", "ATP"], "8.2 (p. 121)", "Glucose is the main product and oxygen the by-product."),
    ("The two phases of photosynthesis are:", "light reactions and dark reactions", ["glycolysis and Krebs cycle", "aerobic and anaerobic reactions", "oxidation and fermentation"], "8.2 Mechanism (p. 121)", "Light reactions occur in thylakoids and dark reactions in stroma."),
    ("Dark reactions of photosynthesis were discovered by:", "Melvin Calvin", ["Hans Krebs", "Fritz Lipmann", "Walther Flemming"], "8.2 Dark Reactions (p. 123)", "They are also called the Calvin cycle."),
    ("In dark reactions, CO2 combines with 5-carbon compounds to form an unstable compound of how many carbons?", "6", ["3", "4", "5"], "8.2 Dark Reactions (p. 123)", "This 6-carbon compound splits into two 3-carbon compounds."),
    ("The main photosynthetic pigment in the thylakoid membranes is:", "chlorophyll-a", ["chlorophyll-b", "carotenoids", "pyruvic acid"], "8.2 Role of Chlorophyll (p. 124)", "Others are called accessory pigments."),
    # 8.3 Cellular respiration
    ("The most common food used by cells to get energy is:", "glucose", ["fructose", "starch", "protein"], "8.3 (p. 124)", "Cells oxidize glucose in cellular respiration."),
    ("In aerobic respiration, a molecule of glucose is first broken down into two molecules of:", "pyruvic acid", ["lactic acid", "ethyl alcohol", "acetyl coenzyme-A"], "8.3 Aerobic respiration (p. 124)", "Glucose (6-C) gives two pyruvic acid (3-C) molecules."),
    ("Anaerobic respiration is also called:", "fermentation", ["glycolysis", "photosynthesis", "oxidation"], "8.3 Anaerobic respiration (p. 125)", "It occurs in the absence of oxygen."),
    ("Lactic acid fermentation occurs in:", "skeletal muscles of humans and other animals", ["yeast cells", "chloroplasts", "plant roots only"], "8.3 Lactic Acid Fermentation (p. 125)", "Pyruvic acid is converted into lactic acid."),
    ("Glycolysis takes place in the:", "cytoplasm", ["mitochondrial matrix", "inner membrane of mitochondria", "stroma of chloroplast"], "8.3 Glycolysis (p. 126)", "Oxygen is not required for glycolysis."),
    ("Krebs cycle takes place in the:", "matrix of mitochondria", ["cytoplasm", "inner membrane of mitochondria", "thylakoids"], "8.3 Krebs Cycle (p. 126)", "It occurs when oxygen is available."),
    ("Glycolysis of one glucose molecule results in two pyruvic acid molecules, two ATPs and two:", "NADH", ["FADH2", "NADPH", "acetyl CoA"], "8.3 Glycolysis (p. 126)", "Two NADH are formed along with the ATPs."),
    ("The series of reactions called Krebs cycle was discovered by the British scientist:", "Sir Hans Krebs", ["Melvin Calvin", "Fritz Lipmann", "Robert Brown"], "8.3 Krebs Cycle (p. 126)", "Krebs cycle takes place in the mitochondrial matrix."),
    ("Before the Krebs cycle, each pyruvic acid is converted into carbon dioxide, NADH and:", "acetyl coenzyme-A", ["lactic acid", "ethyl alcohol", "FADH2"], "8.3 Krebs Cycle (p. 126)", "Acetyl coenzyme-A is then completely oxidized to carbon dioxide."),
    ("In the electron transport chain, electrons and hydrogen ions finally combine with oxygen to form:", "water", ["carbon dioxide", "glucose", "pyruvic acid"], "8.3 Electron Transport Chain (p. 127)", "NADH and FADH2 change back to NAD and FAD."),
]
