TITLE = 'The Cell'
S = [
    # Exercise MCQs 1-3, 5-10, 12, 13 (MCQs 4, 11, 14 are deleted in the ALP)
    ("The process of cellular respiration occurs in:", "Mitochondria", ["Nucleus", "Ribosomes", "Golgi apparatus"], "Exercise MCQ 1", "Mitochondria perform the reactions of aerobic respiration."),
    ("The smooth endoplasmic reticulum (SER) is primarily involved in the synthesis of:", "Lipids", ["Proteins", "Carbohydrates", "Nucleic acids"], "Exercise MCQ 2", "SER lacks ribosomes and is involved in lipid metabolism."),
    ("Ribosomes are composed of:", "RNA and protein", ["DNA and protein", "Carbohydrates and lipids", "RNA and carbohydrates"], "Exercise MCQ 3", "Ribosomes are made of ribosomal RNA (rRNA) and proteins."),
    ("Which cell organelle is involved in packaging and modifying proteins?", "Golgi apparatus", ["Nucleus", "Mitochondria", "Endoplasmic reticulum"], "Exercise MCQ 5", "The Golgi apparatus modifies proteins from rough ER and packs them in vesicles."),
    ("Which cell organelle is responsible for breaking down waste materials?", "Lysosome", ["Golgi apparatus", "Nucleus", "Mitochondria"], "Exercise MCQ 6", "Lysosomes contain digestive enzymes."),
    ("Which of the following cell structures is involved in maintaining cell shape?", "Cytoskeleton", ["Centrioles", "Nucleus", "Lysosome"], "Exercise MCQ 7", "The cytoskeleton is a network of thin tubes and filaments that maintains shape."),
    ("Which specialized region of the nucleus is responsible for ribosome assembly?", "Nucleolus", ["Nucleoplasm", "Chromatin", "Nuclear envelope"], "Exercise MCQ 8", "Ribosomes are assembled in the nucleolus."),
    ("What is the main function of the nuclear pores?", "Control of transport of molecules", ["Regulation of cell division", "Control of pH of the cell", "Protein synthesis"], "Exercise MCQ 9", "Nuclear pores let molecules pass between nucleus and cytoplasm."),
    ("Which of the following cellular structures is found in animal cells and helps in cell division?", "Centriole", ["Cell membrane", "Plasmodesma", "Vacuole"], "Exercise MCQ 10", "Centrioles form spindle fibres that separate chromosomes."),
    ("In a multicellular plant, which cell type is responsible for the production of glucose?", "Mesophyll", ["Xylem", "Phloem", "Epidermal"], "Exercise MCQ 12", "Mesophyll cells contain many chloroplasts for photosynthesis."),
    ("Which organelle can double its number by itself?", "Mitochondria", ["Ribosomes", "Lysosomes", "Golgi apparatus"], "Exercise MCQ 13", "Mitochondria contain their own DNA and ribosomes."),
    # 3.1 Cell
    ("The basic unit of life is the:", "cell", ["tissue", "organ", "nucleus"], "3.1 (p. 42)", "Every living thing is made of cells."),
    # 3.2 Structure of cell
    ("Robert Hooke in 1665 examined a thin slice of cork and discovered tiny box-like structures that he called:", "cells", ["nuclei", "organelles", "tissues"], "3.2 (p. 42)", "He used a simple microscope."),
    ("In 1831 the Scottish scientist Robert Brown observed the:", "nucleus", ["mitochondrion", "ribosome", "cell wall"], "3.2 (p. 42)", "He was studying plant cells under a microscope."),
    ("The middle lamella of plant cell wall holds together the primary walls of adjacent cells and contains:", "magnesium, calcium and pectin", ["cellulose and lignin", "chitin and protein", "peptidoglycan only"], "3.2 Cell Wall (p. 44)", "The middle lamella contains magnesium, calcium and pectin."),
    ("The primary wall of a plant cell is mainly composed of cellulose, hemicellulose and:", "pectin", ["lignin", "chitin", "peptidoglycan"], "3.2 Cell Wall (p. 44)", "Cellulose forms fibres that crisscross to make a strong primary wall."),
    ("The secondary wall of some plant cells is mainly made of cellulose and:", "lignin", ["pectin", "chitin", "peptidoglycan"], "3.2 Cell Wall (p. 44)", "Xylem cells make a secondary wall on the inner side of the primary wall."),
    ("The structure of the cell membrane is described by the:", "fluid-mosaic model", ["cell theory", "lock and key model", "binary model"], "3.2 Cell Membrane (p. 44)", "Lipids form a bilayer in which protein molecules are submerged."),
    ("Channels in cell walls that allow exchange of molecules between adjacent plant cells are called:", "plasmodesmata", ["nuclear pores", "cristae", "thylakoids"], "3.2 Cell Wall (p. 44)", "Singular: plasmodesma."),
    ("Which process is carried out in the cytoplasm as one of its metabolic reactions?", "Glycolysis", ["Photosynthesis", "Protein folding", "Cell division"], "3.2 Cytoplasm (p. 45)", "Glycolysis is the breakdown of glucose in the cytoplasm."),
    ("When a cell starts dividing, the chromatin condenses and takes the shape of thick:", "chromosomes", ["nucleoli", "ribosomes", "centrioles"], "3.2 Nucleus (p. 45)", "Chromatin is made of DNA and proteins."),
    ("Microtubules are hollow tubes made up of a protein called:", "tubulin", ["actin", "keratin", "vimentin"], "3.2 Cytoskeleton (p. 46)", "Microfilaments are made of actin."),
    ("Who discovered the Golgi apparatus in 1898?", "Camillo Golgi", ["Robert Hooke", "Christian de Duve", "Robert Brown"], "3.2 Golgi Apparatus (p. 48)", "He was an Italian physician."),
    ("The folds of the inner membrane of mitochondria are called:", "cristae", ["grana", "thylakoids", "cisternae"], "3.2 Mitochondria (p. 49)", "Cristae increase the surface area for respiration."),
    ("The stacks of thylakoids in a chloroplast are called:", "grana", ["cristae", "stroma", "cisternae"], "3.2 Plastids (p. 50)", "The fluid surrounding the thylakoids is the stroma."),
    ("The membrane of a plant vacuole is called:", "tonoplast", ["cell sap", "plasmalemma", "nuclear envelope"], "3.2 Vacuoles (p. 51)", "The sap inside is called cell sap."),
    # 3.4 Cell specialization
    ("Guard cells in the lower epidermis of leaves regulate the opening and closing of:", "stomata", ["root hairs", "xylem vessels", "nuclear pores"], "3.4 Epidermal Cells (p. 54)", "Epidermis of roots contains root hair cells instead."),
    ("Mature red blood cells of mammals do not contain a:", "nucleus", ["haemoglobin", "cell membrane", "cytoplasm"], "3.4 Red Blood Cell (pp. 55-56)", "This accommodates more haemoglobin."),
    ("In a neuron, the longer cytoplasmic extension that carries nerve impulses away from the cell body is the:", "axon", ["dendrite", "nucleus", "cilium"], "3.4 Neurons (p. 55)", "Dendrites are shorter and receive impulses."),
    # 3.5 Stem cells
    ("An unspecialized cell that has the ability to make a variety of specialized cell types is called a:", "stem cell", ["guard cell", "mesophyll cell", "hepatocyte"], "3.5 (p. 57)", "The zygote is an example of an unspecialized cell."),
]
