TITLE = 'Plant Physiology'
S = [
    # Exercise MCQs 1, 2, 3, 5, 6, 8, 9, 10, 11 (MCQs 4 and 7 are deleted in the ALP)
    ("Which of the following plant nutrients is required in large amount?", "Potassium", ["Iron", "Zinc", "Boron"], "Exercise MCQ 1", "Potassium is a macronutrient; iron, zinc and boron are micronutrients."),
    ("Which element is required by plants for the formation of chlorophyll?", "Magnesium", ["Phosphorus", "Calcium", "Sulphur"], "Exercise MCQ 2", "Magnesium is a component of chlorophyll."),
    ("The primary function of root hairs is:", "Increase surface area for absorption", ["Transport of nutrients", "Storage of food", "Synthesis of proteins"], "Exercise MCQ 3", "Root hairs have a large surface area for absorbing water and salts."),
    ("Water moves from the soil into root cells by:", "Osmosis", ["Active transport", "Diffusion", "Bulk flow"], "Exercise MCQ 5", "Water moves by osmosis, a passive transport."),
    ("The transpiration is regulated by:", "Guard cells", ["Mesophyll", "Xylem", "Phloem"], "Exercise MCQ 6", "Guard cells open and close the stomata."),
    ("Which ion plays a role in the opening of stomata?", "Potassium (K+)", ["Sodium (Na+)", "Calcium (Ca2+)", "Magnesium (Mg2+)"], "Exercise MCQ 8", "Guard cells take in potassium ions, so water enters them by osmosis."),
    ("In most plants the food is transported in the form of:", "Sucrose", ["Glucose", "Starch", "Maltose"], "Exercise MCQ 9", "Glucose is converted into sucrose for transport."),
    ("What is TRUE according to the pressure flow mechanism of food transport?", "Water enters the source, creating pressure", ["Water is pulled from the sink", "Movement of food in phloem is due to gravity", "Solutes move from low to high concentration"], "Exercise MCQ 10", "Water enters the sieve tubes at the source by osmosis and raises fluid pressure."),
    ("Succulent organs are present in:", "Xerophytes", ["Hydrophytes", "Mesophytes", "Halophytes"], "Exercise MCQ 11", "Xerophytes store water in soft, juicy stems or roots."),
    # 9.1 Nutrition in plants
    ("Which of the following organisms is an autotroph?", "Algae", ["Fungi", "Protozoans", "Animals"], "Chapter 9 introduction (p. 133)", "All algae and all plants prepare their own food."),
    ("Which macronutrient is a component of ATP and nucleic acids?", "Phosphorus", ["Potassium", "Calcium", "Sulphur"], "9.1 (p. 134)", "It is also necessary for seed germination and photosynthesis."),
    ("Which macronutrient is a structural component of cell walls?", "Calcium", ["Phosphorus", "Sulphur", "Potassium"], "9.1 (p. 134)", "Calcium also activates enzymes and influences water movement in cells."),
    ("Which micronutrient is a component of the enzyme that converts nitrates to ammonia?", "Molybdenum", ["Boron", "Zinc", "Chlorine"], "9.1 (p. 135)", "Listed in the micronutrient table of the book."),
    # 9.2 Transport in plants
    ("Which tissue is responsible for the transport of food in plants?", "Phloem", ["Xylem", "Epidermis", "Cortex"], "9.2 (p. 136)", "Xylem transports water and salts."),
    ("Xylem and phloem are absent in:", "mosses and liverworts", ["all land plants", "ferns", "conifers"], "9.2 (p. 136)", "In all land plants except mosses and liverworts, xylem and phloem transport materials."),
    ("Root hairs are extensions of the cells of the:", "epidermis", ["cortex", "endodermis", "pericycle"], "9.2 Root hair (p. 137)", "Root hairs are tiny hair-like extensions of epidermal cells."),
    ("The innermost boundary of the cortex of a root is the:", "endodermis", ["epidermis", "pericycle", "phloem"], "9.2 (p. 138)", "The endodermis receives water from the cortex."),
    ("The narrow layer of cells present on the inner side of the endodermis is the:", "pericycle", ["epidermis", "cortex", "root hair"], "9.2 (p. 138)", "Water from the pericycle moves into the xylem of the root."),
    # 9.3 Transpiration
    ("Most of the transpiration in plants occurs through the:", "stomata", ["lenticels", "cuticle", "root hairs"], "9.3 (p. 138)", "This is called stomatal transpiration."),
    ("Which are the only epidermal cells that contain chloroplasts?", "Guard cells", ["Root hair cells", "Mesophyll cells", "Companion cells"], "9.3 Stomata (p. 139)", "Sausage-shaped guard cells carry out photosynthesis."),
    ("During the day, guard cells take in potassium ions from surrounding cells by:", "active transport", ["osmosis", "diffusion", "filtration"], "9.3 Stomata (p. 139)", "This raises the solute concentration of the guard cells."),
    ("At evening the stoma closes because guard cells:", "lose turgor as water moves out", ["gain turgor as water enters", "take in more potassium ions", "make more glucose"], "9.3 Stomata (p. 140)", "Their inner sides touch each other and the stoma closes."),
    ("Wind speeds up transpiration by:", "carrying away humid air around the leaves", ["closing the stomata", "lowering the temperature of the leaf", "increasing humidity near the leaf"], "9.3 Factors (p. 140)", "More water can then evaporate."),
    # 9.4 Transport of water
    ("In most plants the number of stomata is greater on the:", "lower leaf surface", ["upper leaf surface", "stem only", "roots"], "9.3 Factors (p. 140)", "So transpiration from the lower surface is greater."),
    ("The pulling force in leaves, created by transpiration of water from their surfaces, is called:", "transpirational pull", ["osmotic pressure", "root pressure", "pressure flow"], "9.4 (p. 140)", "Leaves pull water up because roots cannot push it."),
    # 9.5 Translocation of food
    ("According to the pressure flow mechanism, dissolved food flows from a:", "source to a sink", ["sink to a source", "xylem to a phloem", "root to a leaf only"], "9.5 (p. 141)", "Sources are photosynthetic or storage tissues."),
    ("Which cells provide energy for the active transport of sucrose into the sieve tubes?", "Companion cells", ["Guard cells", "Root hair cells", "Mesophyll cells"], "9.5 (p. 142)", "Companion cells are present beside the sieve tubes of phloem."),
    # 9.6 - 9.8
    ("In woody stems, gaseous exchange takes place through special pores in the bark called:", "lenticels", ["stomata", "guard cells", "root hairs"], "9.6 (p. 143)", "Bark otherwise prevents gaseous exchange."),
    ("Guttation involves the release of water droplets through small pores at the:", "tips or edges of leaves", ["roots", "bark of stems", "surface of flowers"], "9.7 (p. 145)", "It occurs at night when stomata are closed."),
    ("Which plant excretes latex as a metabolic waste?", "Rubber plant", ["Acacia (keekar)", "Coniferous tree", "Ladyfinger"], "9.7 (p. 145)", "Keekar excretes gums, conifers resins and ladyfinger mucilage."),
]
