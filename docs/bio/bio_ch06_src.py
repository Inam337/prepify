TITLE = 'Biomolecules'
S = [
    # Exercise MCQs 2-7, 9, 10, 11 (MCQs 1 and 8 are deleted in the ALP)
    ("How will you differentiate between monosaccharides and polysaccharides?", "Monosaccharides are single sugars", ["Polysaccharides are sweet in taste", "Monosaccharides are present in plant cell wall", "Polysaccharides dissolve easily"], "Exercise MCQ 2", "Monosaccharides are single sugar molecules while polysaccharides are large, insoluble and tasteless."),
    ("What is true about cellulose?", "It provides structural support in plants", ["It is sweet in taste", "It is digestible by human digestive system", "It is soluble in water"], "Exercise MCQ 3", "Cellulose forms the cell walls of plants."),
    ("Which of the following proteins is involved in oxygen transport?", "Haemoglobin", ["Insulin", "Collagen", "Keratin"], "Exercise MCQ 4", "Haemoglobin transports oxygen in the blood."),
    ("Which component of an amino acid determines its unique properties?", "R group (side group)", ["Amino group", "Carboxyl group", "Hydrogen group"], "Exercise MCQ 5", "Different amino acids contain different side groups."),
    ("Which proteins are involved in defence against pathogens?", "Antibodies", ["Myosin", "Fibrinogen", "Haemoglobin"], "Exercise MCQ 6", "Antibodies are part of the immune system."),
    ("Which of the following are the units of most lipids?", "Fatty acids and glycerol", ["Amino acids", "Nucleotides", "Simple sugars"], "Exercise MCQ 7", "Lipids are composed of glycerol and fatty acids."),
    ("Which of the following is NOT a function of proteins?", "Carry genetic information", ["Transport oxygen in the blood", "Help in digesting food", "Fight against pathogens"], "Exercise MCQ 9", "Genetic information is carried by DNA and RNA."),
    ("Which components make up a nucleotide?", "Sugar, phosphate, nitrogenous base", ["Amino acid, sugar, nitrogenous base", "Fatty acid, phosphate, nitrogenous base", "Protein, sugar, nitrogenous base"], "Exercise MCQ 10", "A nucleotide has a pentose sugar, a nitrogenous base and a phosphate group."),
    ("Which nitrogenous base is found in RNA but not in DNA?", "Uracil", ["Adenine", "Thymine", "Guanine"], "Exercise MCQ 11", "RNA has uracil in place of thymine."),
    # 6.1 Biomolecules
    ("Biomolecules make up what percentage of the dry mass of protoplasm?", "93%", ["50%", "75%", "7%"], "6.1 (p. 94)", "The remaining 7% is vitamins and inorganic substances."),
    ("The type of metabolism in which simpler substances are combined to form complex ones is called:", "anabolism", ["catabolism", "transcription", "translation"], "6.1 (p. 94)", "Energy is used in anabolic reactions."),
    ("The type of metabolism in which complex molecules are broken down into simpler ones, releasing energy, is called:", "catabolism", ["anabolism", "translation", "transcription"], "6.1 (p. 94)", "Catabolism releases energy."),
    # 6.2 Carbohydrates
    ("In carbohydrates the ratio of hydrogen to oxygen is:", "2:1", ["1:2", "1:1", "3:1"], "6.2 (p. 95)", "This is the same ratio as in water."),
    ("Sucrose (table sugar) is made of which two monosaccharides?", "Glucose and fructose", ["Two glucose molecules", "Glucose and galactose", "Fructose and ribose"], "6.2 Disaccharides (p. 96)", "Maltose, in contrast, is made of two glucose molecules."),
    ("Maltose is a disaccharide made of:", "two glucose molecules", ["glucose and fructose", "glucose and galactose", "two fructose molecules"], "6.2 Disaccharides (p. 96)", "Both subunits of maltose are glucose."),
    ("Glycogen, the animal starch, is mainly stored in:", "liver and muscles", ["skin and bones", "kidneys and lungs", "blood and brain"], "6.2 Polysaccharides (p. 96)", "Glycogen has highly branched glucose chains that are broken down when energy is needed."),
    ("The cell wall of fungi is made of:", "chitin", ["cellulose", "starch", "glycogen"], "6.2 Polysaccharides (p. 96)", "Chitin is a modified form of cellulose."),
    ("Lactose, a disaccharide, is found in:", "milk and dairy products", ["sugar beet", "cereals", "sugar cane"], "6.2 Sources (p. 97)", "Maltose is found in cereals and sucrose in sugar beet and sugar cane."),
    # 6.3 Proteins
    ("How many amino acids does the insulin protein contain?", "51", ["574", "20", "170"], "6.3 (p. 98)", "Haemoglobin has 574 amino acids."),
    ("The number of essential amino acids, which cannot be synthesized by our body, is:", "9", ["11", "20", "170"], "6.3 Amino acids (p. 98)", "The 11 non-essential amino acids can be synthesized in our bodies."),
    ("In the amino acid glycine the side group is:", "H", ["CH3", "COOH", "NH2"], "6.3 Amino acids (p. 98)", "In alanine the side group is CH3."),
    ("Fibrin is a protein that:", "makes blood clot to prevent loss of blood after an injury", ["transports oxygen in the blood", "makes up the muscle cells", "catalyses biochemical reactions"], "6.3 Functions (p. 99)", "Fibrin is a blood clotting protein."),
    # 6.4 Lipids
    ("A phospholipid molecule consists of:", "glycerol, two fatty acids and a phosphate group", ["glycerol and three fatty acids", "glycerol and one fatty acid", "two glycerols and a phosphate group"], "6.4 Main Groups (p. 100)", "Phospholipids make the core of all membranes."),
    ("Lipids help in the absorption of which vitamins in the digestive system?", "A, D, E and K", ["B and C", "A, B and C", "C, D and K only"], "6.4 Functions (p. 101)", "These are the fat-soluble vitamins."),
    ("Steroid hormones are derived from which lipid?", "Cholesterol", ["Glycerol", "Phospholipid", "Haemoglobin"], "6.4 Functions (p. 101)", "Some lipids help in the synthesis of hormones."),
    # 6.5 Nucleic acids
    ("The double helix model of DNA was proposed in 1953 by:", "Watson and Crick", ["Flemming and Hertwig", "Hooke and Brown", "Woese and Watson"], "6.5 (p. 102)", "They received the Nobel prize in 1962."),
    ("In DNA, cytosine forms a pair with guanine through how many hydrogen bonds?", "Three", ["Two", "One", "Four"], "6.5 (p. 103)", "Adenine and thymine are joined by two hydrogen bonds."),
    ("The segment of DNA that determines the synthesis of a polypeptide chain is called a:", "gene", ["nucleotide", "codon", "ribosome"], "6.5 Function of DNA (p. 103)", "Its nucleotide sequence determines the order of amino acids."),
    ("Which type of RNA transfers specific amino acids to the ribosomes?", "tRNA", ["mRNA", "rRNA", "DNA"], "6.5 RNA (p. 103)", "This ensures the correct sequence during protein synthesis."),
    # 6.6 Working of DNA and RNA
    ("The process of making an mRNA copy of the DNA sequence of a gene is called:", "transcription", ["translation", "replication", "metabolism"], "6.6 (p. 104)", "In translation the ribosome reads the mRNA to form a protein."),
]
