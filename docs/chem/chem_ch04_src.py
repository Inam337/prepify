TITLE = 'Stoichiometry'
S = [
    # Exercise MCQs ii-vii (MCQ i has no correct option as printed; viii, ix, x are deleted in the ALP)
    ("Which is the correct formula of calcium phosphide?", "Ca3P2", ["CaP", "CaP2", "Ca2P3"], "Exercise MCQ ii (p. 64)", "Crisscross of Ca2+ and P3- gives Ca3P2."),
    ("How many atomic mass units (amu) are there in one gram?", "6.022 x 10^23 amu", ["1 amu", "10^23 amu", "6.022 x 10^22 amu"], "Exercise MCQ iii (p. 64)", "The book states 1.00 g = 6.022 x 10^23 amu."),
    ("The structural formula of 2-hexene is CH3-CH=CH-(CH2)2-CH3. What is its empirical formula?", "CH2", ["C2H2", "CH", "C6H12"], "Exercise MCQ iv (p. 64)", "Its molecular formula is C6H12 and the simplest ratio of C to H is 1:2."),
    ("How many moles are there in 25 g of H2SO4 (molar mass 98 g/mol)?", "0.255 moles", ["0.765 moles", "0.51 moles", "0.4 moles"], "Exercise MCQ v (p. 65)", "Moles = 25 / 98 = 0.255."),
    ("A necklace has 6 g of diamonds in it. What is the number of carbon atoms in it?", "3.01 x 10^23", ["6.02 x 10^23", "12.04 x 10^23", "1.003 x 10^23"], "Exercise MCQ vi (p. 65)", "6 g of carbon is 0.5 mole, which is 0.5 x 6.022 x 10^23 atoms."),
    ("What is the mass of Al in 204 g of aluminium oxide, Al2O3 (Al = 27, O = 16)?", "108 g", ["26 g", "54 g", "27 g"], "Exercise MCQ vii (p. 65)", "204 g is 2 moles of Al2O3, which contains 4 moles (108 g) of Al."),
    # 4.1 Chemical formula
    ("Sodium chloride is represented by the formula unit NaCl because:", "the ratio between its ions is 1:1", ["it exists as discrete NaCl molecules", "it is a covalent compound", "it has two ions of each type"], "4.1 (p. 53)", "Sodium chloride exists as a crystal of ions in the ratio 1:1."),
    ("In ozone, three atoms of oxygen are bonded to each other, so its chemical formula is:", "O3", ["3O", "O2", "O6"], "4.1 (p. 53)", "Elements like O2, N2, H2 and O3 exist as discrete molecules."),
    # 4.2 Empirical formula
    ("The molecular formula of hydrogen peroxide is H2O2. Its empirical formula is:", "HO", ["H2O", "H2O2", "HO2"], "4.2 (p. 54)", "The simplest whole number ratio of H to O is 1:1."),
    # 4.3 Binary ionic compounds
    ("What is the formula of magnesium nitride, obtained by the crisscross method from Mg2+ and N3-?", "Mg3N2", ["MgN", "Mg2N3", "Mg3N"], "4.3 (p. 54)", "The numerical value of each charge becomes the subscript of the other ion."),
    # 4.4 Chemical formulas of compounds
    ("The molecular formula of a compound is calculated from its empirical formula by the relationship n = :", "molar mass / empirical formula mass", ["empirical formula mass / molar mass", "molar mass x empirical formula mass", "molar mass - empirical formula mass"], "4.4 (p. 55)", "Molecular formula = n (empirical formula)."),
    ("The empirical formula of a compound is CH and its molar mass is 78 g/mol. Its molecular formula is:", "C6H6", ["CH", "C2H2", "C6H12"], "4.4 Sample Problem (p. 56)", "n = 78 / 13 = 6, so the formula is (CH)6."),
    # 4.5 Molecular formula from structural formula
    ("Acetic acid has 2 C, 4 H and 2 O atoms in its structural formula. Its molecular formula is:", "C2H4O2", ["C2H2O4", "CH3COOH2", "C4H2O2"], "4.5 (p. 57)", "The total number of atoms of each kind is written as a subscript."),
    # 4.6 Avogadro's number
    ("The number 6.022 x 10^23 is called Avogadro's number after the name of an Italian chemist:", "Amedeo Avogadro", ["Antoine Lavoisier", "John Dalton", "Dmitri Mendeleev"], "4.6 (p. 58)", "Avogadro's number is the number of units in one mole of a substance."),
    # 4.7 Mole and molar mass
    ("The mass of one mole of sodium chloride (NaCl) is:", "58.5 g", ["23 g", "35.5 g", "6.022 g"], "4.7 (p. 59)", "A mole of NaCl has 6.022 x 10^23 formula units and its mass is 58.5 g."),
    ("What is the molar mass of glucose, C6H12O6 (C = 12, H = 1, O = 16)?", "180 g/mol", ["174 g/mol", "90 g/mol", "342 g/mol"], "4.7 Sample Problems (p. 59)", "6(12) + 12(1) + 6(16) = 180 g/mol."),
    # 4.8 Chemical equations
    ("Reactions in which the products react to give the reactants back again are called:", "reversible reactions", ["precipitation reactions", "combustion reactions", "ionic reactions"], "4.8 (p. 61)", "They are indicated by a double arrow sign."),
    ("When aqueous solutions of AgNO3 and NaCl are mixed, which substance comes out as a precipitate?", "AgCl", ["NaNO3", "Na+", "AgNO3"], "4.8 (p. 61)", "AgCl is insoluble in water."),
    # 4.9 Calculations based on chemical equation
    ("In the reaction CaCO3 + 2HCl -> CaCl2 + H2O + CO2, what mass of CaCl2 is produced from 25 grams of CaCO3 with excess HCl, taking molar masses CaCO3 = 100 and CaCl2 = 111?", "27.75 g", ["25 g", "111 g", "2.775 g"], "4.9 Example 1 (p. 62)", "100 g of CaCO3 gives 111 g of CaCl2, so 25 g gives 111/100 x 25."),
    ("How many grams of oxygen are needed to react completely with 0.3 mole of aluminium in 4Al + 3O2 -> 2Al2O3?", "7.2 g", ["9.6 g", "0.225 g", "3.6 g"], "4.9 Example 3 (p. 63)", "0.3 x 3/4 = 0.225 mole of O2, and 0.225 x 32 = 7.2 g."),
]
