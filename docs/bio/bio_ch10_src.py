TITLE = 'Reproduction in Plants'
S = [
    # Exercise MCQs 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15 (MCQs 4 and 10 are deleted in the ALP)
    ("Which of the following organisms commonly reproduce by binary fission?", "Bacteria", ["Yeast", "Rhizopus", "Plants"], "Exercise MCQ 1", "Binary fission is the usual method of reproduction in bacteria."),
    ("What is the primary method of reproduction in yeast?", "Budding", ["Binary fission", "Spore formation", "Fragmentation"], "Exercise MCQ 2", "A part of the parent grows out as a bud."),
    ("Which of the following statements is true about spore formation in fungi?", "Spores are produced to withstand harsh conditions", ["They produce spores during sexual reproduction", "They produce two kinds of spores", "Spores can only grow into new fungi in dry environments"], "Exercise MCQ 3", "Thick-walled spores tolerate unfavourable conditions."),
    ("Which of the following is an example of vegetative propagation through runners?", "Strawberry", ["Potato", "Onion", "Ginger"], "Exercise MCQ 5", "Strawberry reproduces by using its stolon."),
    ("Which plant propagates through tubers?", "Potato", ["Onion", "Ginger", "Garlic"], "Exercise MCQ 6", "Potatoes reproduce by tubers."),
    ("The horizontal aboveground stem, which produces leaves and roots at its nodes, is:", "stolon", ["bulb", "rhizome", "corm"], "Exercise MCQ 7", "A stolon is also called a runner."),
    ("Which of these does NOT help a plant for vegetative propagation?", "Flower", ["Rhizome", "Corm", "Runner"], "Exercise MCQ 8", "Rhizome, corm and runner are vegetative parts."),
    ("Which part of the flower is responsible for producing pollen?", "Anther", ["Stigma", "Ovary", "Petal"], "Exercise MCQ 9", "The anther contains pollen sacs."),
    ("Which structure forms the female gametophyte in flowering plants?", "Ovule", ["Pollen grain", "Anther", "Sepal"], "Exercise MCQ 11", "The embryo sac develops inside the ovule."),
    ("The male gametophyte in flowering plants is known as:", "pollen grain", ["embryo sac", "ovary", "carpel"], "Exercise MCQ 12", "A pollen grain develops from a microspore."),
    ("In the life cycle of flowering plants, which structure is triploid (3n)?", "Endosperm nucleus", ["Egg", "Fusion nucleus", "Sperm"], "Exercise MCQ 13", "A sperm fuses with the diploid fusion nucleus."),
    ("Embryo sac is formed inside:", "ovule", ["filament", "anther", "style"], "Exercise MCQ 14", "The ovule acts as megasporangium."),
    ("Double fertilization involves:", "fertilization of the egg and the fusion nucleus by two sperms", ["fertilization of the egg by two male gametes", "fertilization of two eggs in the same embryo sac by two sperms", "fertilization of the egg and the tube cell by two sperms"], "Exercise MCQ 15", "One sperm fuses with the egg, the other with the fusion nucleus."),
    # 10.1 Types of asexual reproduction
    ("The offspring produced by asexual reproduction are:", "genetically identical to the parent", ["different from each other", "produced by fusion of gametes", "always haploid"], "10.1 (p. 151)", "Asexual reproduction does not involve the fusion of gametes."),
    ("In binary fission of Amoeba, the nucleus of the parent divides and this is followed by the division of the:", "cytoplasm", ["cell wall", "cell membrane only", "bud"], "10.1 Binary Fission (p. 152)", "Two daughter amoebae are formed."),
    ("Most fungi such as Rhizopus produce spores in special sac-like structures called:", "sporangia", ["endospores", "buds", "tubers"], "10.1 Spore Formation (p. 153)", "The sporangium bursts and spores are released."),
    ("Endospores are spores produced:", "inside the bacterial cell", ["inside the sporangium", "on the outside of the cell wall", "by fusion of two cells"], "10.1 Spore Formation (p. 153)", "They form in unfavourable environmental conditions."),
    ("The new plant formed through a stolon develops at the:", "node", ["eye", "sucker", "corm"], "10.1 Vegetative Propagation (p. 154)", "Leaves grow upwards and roots grow down at the node."),
    ("The \"eyes\" of a potato tuber are actually its:", "buds", ["roots", "nodes of a rhizome", "flowers"], "10.1 Vegetative Propagation (p. 154)", "Eyes can grow into new plants."),
    ("Which of the following reproduces by bulbs?", "Tulip", ["Potato", "Ginger", "Garlic"], "10.1 Vegetative Propagation (p. 155)", "Tulips, onions and lilies reproduce by bulbs."),
    ("Which plant reproduces through suckers?", "Banana", ["Strawberry", "Onion", "Potato"], "10.1 Suckers (p. 155)", "Banana and raspberry plants form suckers."),
    ("In Bryophyllum, the buds that grow into new plants are present at the:", "margins of leaves", ["tip of roots", "base of the stem", "nodes of the runner"], "10.1 Modified Leaves (p. 156)", "When the leaf falls on the ground, the buds grow into new plants."),
    # 10.2 Artificial propagation
    ("Roses and grapevines are grown from:", "stem cuttings", ["root cuttings", "grafting of roots only", "bulbs"], "10.2 Cutting (p. 156)", "Sweet potato, on the other hand, is grown from root cuttings."),
    ("The joining of a bud or small stem of one plant to the roots or stem of a second plant is called:", "grafting", ["cutting", "budding", "layering"], "10.2 Grafting (p. 157)", "It combines the beneficial characteristics of two plants."),
    ("A disadvantage of vegetative propagation is that all the offspring:", "are equally sensitive to the same diseases", ["are genetically different", "take a long time to grow", "have no parent characters"], "10.2 Disadvantages (p. 158)", "There are no genetic differences among the offspring."),
    # 10.3 Sexual reproduction
    ("The sporophyte generation of a plant is:", "diploid and produces spores by meiosis", ["haploid and produces spores by mitosis", "diploid and produces gametes by mitosis", "haploid and produces gametes by meiosis"], "10.3 (p. 158)", "Gametophyte generation is haploid and produces gametes by mitosis."),
    ("The outermost whorl of a flower, made of green leaf-like sepals, is the:", "calyx", ["corolla", "androecium", "gynoecium"], "10.3 Parts of a Flower (p. 159)", "Sepals protect the inner parts of a developing flower."),
    ("The transfer of pollen grains from an anther to a stigma is called:", "pollination", ["fertilization", "germination", "double fertilization"], "10.3 Pollination (p. 161)", "Then the sperms can fertilize the egg."),
    ("In a pollen grain, the cell that forms the pollen tube is the:", "tube cell", ["generative cell", "microspore mother cell", "egg cell"], "10.3 Development of Male Gametophyte (p. 161)", "The generative cell forms two sperms."),
    ("After fertilization in a flowering plant, the ovule matures and is called a seed, while the ovary changes into a:", "fruit", ["embryo", "endosperm", "zygote"], "10.3 Seed and Fruit Formation (p. 162)", "The zygote develops into the embryo."),
]
