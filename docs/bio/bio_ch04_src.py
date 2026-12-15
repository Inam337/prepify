TITLE = 'Cell Cycle'
S = [
    # Exercise MCQs 1, 2, 4, 5, 6, 7, 9, 10 (MCQs 3 and 8 are deleted in the ALP)
    ("In which phase of cell cycle, maximum growth occurs in cell?", "G1 phase", ["M phase", "S phase", "G2 phase"], "Exercise MCQ 1", "G1 is also called the growth phase."),
    ("In which phase of cell cycle, the chromosomes duplicate?", "S phase", ["Mitosis", "G1 phase", "G2 phase"], "Exercise MCQ 2", "DNA of each chromosome is replicated in the S (synthesis) phase."),
    ("At which stage of mitosis chromosomes line up in the centre?", "Metaphase", ["Prophase", "Anaphase", "Telophase"], "Exercise MCQ 4", "Chromosomes arrange along the equator forming the metaphase plate."),
    ("If you observe a cell in which nuclear membrane is reforming around two sets of chromosomes, what stage of cell cycle is this?", "Telophase", ["Anaphase", "Prophase", "Metaphase"], "Exercise MCQ 5", "In telophase a new nuclear envelope forms around each set of chromosomes."),
    ("How does the centrosome contribute to mitosis?", "Makes mitotic spindle", ["Initiates DNA replication", "Forms the nuclear envelope", "Duplicates organelles"], "Exercise MCQ 6", "Centrosomes migrate to opposite sides and make spindle fibres."),
    ("Centrosomes make mitotic spindle in:", "Animal cells", ["Plant cells", "Prokaryotic cells", "All of these"], "Exercise MCQ 7", "In plant cells there is no centrosome."),
    ("Which event is unique to meiosis but not mitosis?", "Crossing over", ["DNA replication", "Chromosome alignment", "Nuclear division"], "Exercise MCQ 9", "Crossing over occurs in prophase-I of meiosis."),
    ("Why is meiosis-II necessary after meiosis-I?", "To separate sister chromatids", ["To replicate chromosomes", "To reduce chromosome number", "To ensure genetic recombination"], "Exercise MCQ 10", "In anaphase-II spindle fibres pull sister chromatids apart."),
    # 4.1 Cell cycle
    ("Interphase lasts for about what percentage of the total time of the cell cycle?", "90%", ["10%", "25%", "50%"], "4.1 Interphase (p. 63)", "The cell performs its life functions and prepares for division."),
    ("The two main phases of the cell cycle are:", "interphase and the mitosis phase", ["G1 and G2", "prophase and telophase", "meiosis I and meiosis II"], "4.1 (p. 63)", "Interphase has G1, S and G2."),
    ("During which phase does the cell check for any DNA damage that occurred during replication?", "G2 phase", ["G1 phase", "S phase", "Telophase"], "4.1 (p. 64)", "In G2 the cell makes necessary repairs and reorganizes its contents."),
    ("During the S phase, the total number of chromosomes in the cell:", "remains the same", ["is doubled", "is halved", "becomes zero"], "4.1 (p. 64)", "Each chromosome only consists of two sister chromatids after replication."),
    # 4.2 Mitosis
    ("Division in prokaryotes that is different from mitosis is called:", "binary fission", ["meiosis", "budding", "regeneration"], "4.2 (p. 65)", "Prokaryotes divide to make identical cells by binary fission."),
    ("The events of mitosis were discovered in the 1880s by:", "Walther Flemming", ["Oscar Hertwig", "Robert Hooke", "Robert Brown"], "4.2 (p. 65)", "He was a German biologist."),
    ("Karyokinesis means the division of the:", "nucleus", ["cytoplasm", "cell wall", "organelles"], "4.2 (p. 65)", "Cytokinesis is the division of cytoplasm."),
    ("During which phase of mitosis do the nuclear envelope and nucleolus break down?", "Prophase", ["Metaphase", "Anaphase", "Telophase"], "4.2 Prophase (p. 66)", "Chromatin also condenses into visible chromosomes."),
    ("In plant cells, the mitotic spindle is formed by:", "aggregation of spindle fibres present in the cytoplasm", ["centrosomes", "the Golgi apparatus", "the cell plate"], "4.2 Prophase (p. 66)", "Plant cells have no centrosome."),
    ("In metaphase, the chromosomes attached with spindle fibres arrange themselves along the equator to form the:", "metaphase plate", ["cell plate", "phragmoplast", "cleavage furrow"], "4.2 Metaphase (p. 66)", "Spindle fibres attach at the kinetochore of the centromere."),
    ("At the end of telophase, both sets of chromosomes:", "unfold back into chromatin", ["condense into thicker chromosomes", "separate into single chromatids", "line up at the equator"], "4.2 Telophase (p. 67)", "A new nuclear envelope forms and the nucleolus reforms."),
    ("During which phase do the sister chromatids separate and move towards the poles?", "Anaphase", ["Prophase", "Metaphase", "Telophase"], "4.2 Anaphase (p. 67)", "Spindle fibres pull the sister chromatids apart."),
    ("In animal cells, cytokinesis occurs by a furrow containing a ring of:", "microfilaments", ["microtubules", "cell plate vesicles", "chromatids"], "4.2 Cytokinesis (p. 67)", "The ring contracts and pinches the parent cell into two."),
    ("In plant cells, Golgi vesicles fuse in the middle to form a plate called:", "phragmoplast", ["cleavage furrow", "metaphase plate", "mitotic spindle"], "4.2 Cytokinesis (p. 67)", "The plate grows outward and fuses with the cell membrane."),
    ("Hydra reproduces asexually by:", "budding", ["binary fission", "meiosis", "spore formation"], "4.2 Significance (p. 68)", "Mitosis forms a mass of cells called a bud."),
    ("The spreading of cancer cells to other tissues is called:", "metastasis", ["regeneration", "non-disjunction", "synapsis"], "4.2 Errors in Mitosis (pp. 68-69)", "Malignant tumours migrate and invade other tissues."),
    # 4.3 Meiosis
    ("In meiosis, a diploid parent cell divides to produce:", "four haploid daughter cells", ["two diploid daughter cells", "two haploid daughter cells", "four diploid daughter cells"], "4.3 (p. 69)", "Each daughter cell receives half the number of chromosomes."),
    ("Meiosis was discovered in 1876 by the German biologist:", "Oscar Hertwig", ["Walther Flemming", "Carl Woese", "Robert Brown"], "4.3 (p. 69)", "Meiosis has two divisions: meiosis-I and meiosis-II."),
    ("Each pair of homologous chromosomes during synapsis is called a:", "tetrad", ["chiasma", "centromere", "chromatin"], "4.3 Prophase-I (p. 69)", "A tetrad consists of four chromatids."),
    ("The X-shaped structures formed where non-sister chromatids are zipped together are called:", "chiasmata", ["tetrads", "kinetochores", "centrosomes"], "4.3 Prophase-I (p. 69)", "Each chiasma is the site of crossing over."),
    ("In flowering plants, the daughter cells produced by meiosis are called:", "spores", ["gametes", "zygotes", "buds"], "4.3 Significance (p. 72)", "Spores grow into a generation that produces gametes by mitosis."),
    ("The failure of chromosomes or sister chromatids to separate properly in meiosis is called:", "non-disjunction", ["crossing over", "synapsis", "binary fission"], "4.3 Errors in Meiosis (p. 73)", "Gametes then receive more or fewer chromosomes than normal."),
]
