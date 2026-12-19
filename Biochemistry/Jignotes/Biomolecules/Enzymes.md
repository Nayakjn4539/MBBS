---
status: pending
tags: []
subject: Biochemistry
topic: Biomolecules
up: 6
---
# Enzymes

### General Principles and Structure
[[Enzyme|Enzymes]] are specialized biological catalysts composed primarily of [[Protein|proteins]] that accelerate the rate of chemical reactions without undergoing any permanent change themselves. 

*   **Exceptions**: [[Ribozymes]] are RNA molecules with catalytic activity. Examples include Peptidyl transferase (28S rRNA), Spliceosome (snRNA), and Ribonuclease P.

**Composition of Enzymes**
*   **Simple Enzymes**: Composed entirely of [[amino acids]] (e.g., Digestive enzymes).
*   **Complex Enzymes** (or **Holoenzymes**): Require a non-protein part to function. 
    *   **Apoenzyme**: The protein component (inactive on its own).
    *   **[[Co-factors|Cofactor]]**: The non-protein component.
        *   **Coenzymes**: Heat-stable, low molecular weight organic molecules (often derived from [[Vitamins (Water Soluble - B Complex, C)|B-complex vitamins]]). Loosely bound to the enzyme.
        *   **[[Prosthetic groups]]**: Organic or inorganic molecules tightly (covalently) integrated into the apoenzyme structure (e.g., [[Heme]] in [[Cytochromes]]).
        *   **Metalloenzymes**: Contain tightly bound metal ions as integral parts of the active site (e.g., $Zn^{2+}$ in Carbonic anhydrase).
        *   **Metal-activated enzymes**: Require loosely bound metal ions for activity (e.g., $Ca^{2+}$ in [[Lipase]], $Mg^{2+}$ in Kinases).

**Important Coenzymes and their Vitamin Precursors**
| Vitamin | Coenzyme Form | Function/Reaction Type |
| :--- | :--- | :--- |
| [[Vitamin B1\|Thiamine]] (B1) | Thiamine pyrophosphate (TPP) | Oxidative decarboxylation, Transketolase |
| [[Vitamin B2\|Riboflavin]] (B2) | Flavin adenine dinucleotide (FAD), FMN | Oxidation-reduction (e.g., Succinate dehydrogenase) |
| [[Vitamin B3\|Niacin]] (B3) | Nicotinamide adenine dinucleotide ($NAD^+$, $NADP^+$) | Oxidation-reduction (Dehydrogenases) |
| [[Pantothenic acid]] (B5) | Coenzyme A (CoA) | Acyl group transfer |
| [[Vitamin B6\|Pyridoxine]] (B6) | Pyridoxal phosphate (PLP) | Transamination, Decarboxylation |
| [[Vitamin B7\|Biotin]] (B7) | Biocytin | Carboxylation (ATP-dependent) |
| [[Folic Acid\|Folic acid]] (B9) | Tetrahydrofolate (THF) | One-carbon transfer |
| [[Vitamin B12\|Cobalamin]] (B12) | Methylcobalamin, Deoxyadenosylcobalamin | Methylation, Isomerization |

---

### Nomenclature and Classification (IUBMB System)
The International Union of Biochemistry and Molecular Biology (IUBMB) assigns a 4-digit **EC number** (Enzyme Commission number) to each enzyme. 
*Mnemonic to remember the 7 major classes:* **O**peration **T**heatre **H**as **L**ow **I**ntensity **L**ight **T**oday.

1.  **[[Oxidoreductases]] (EC 1)**: Catalyze oxidation-reduction reactions (transfer of H, O, or electrons).
    *   *Examples*: [[Lactate dehydrogenase]], Cytochrome oxidase, Glutathione peroxidase.
2.  **Transferases (EC 2)**: Transfer functional groups (e.g., phosphate, methyl, amino) between molecules.
    *   *Examples*: [[Hexokinase]], [[Alanine transaminase]] (ALT).
3.  **Hydrolases (EC 3)**: Cleave covalent bonds (C-C, C-N, C-O) by adding $H_2O$.
    *   *Examples*: All Digestive enzymes (e.g., [[Trypsin]], [[Pancreatic amylase|Amylase]]), Phosphatases.
4.  **Lyases (EC 4)**: Cleave bonds without adding $H_2O$, often generating double bonds or adding groups to double bonds.
    *   *Examples*: Aldolase, Enolase, Fumarase.
5.  **Isomerases (EC 5)**: Interconvert isomeric forms (optical, geometric, or positional isomers).
    *   *Examples*: Phosphohexose isomerase, Mutases, Racemases.
6.  **Ligases (EC 6)**: Join two molecules utilizing energy from the breakdown of [[Adenosine Triphosphate|ATP]].
    *   *Examples*: Pyruvate carboxylase, Glutamine synthetase, DNA ligase.
7.  **Translocases (EC 7)**: Catalyze the movement of ions or molecules across membranes.
    *   *Examples*: Na+/K+ ATPase, [[ATP synthase]].

---

### Mechanism of Enzyme Action
Enzymes accelerate reaction rates by lowering the **Activation Energy** required to reach the **Transition state**. They do NOT alter the reaction equilibrium or the overall Thermodynamics ($\Delta G$).

**Models of Substrate Binding:**
1.  **Fischer's Lock and Key Model**: The [[Active site]] has a rigid, pre-formed shape complementary to the substrate.
2.  **Koshland's Induced Fit Model**: The active site is flexible. Binding of the substrate induces a conformational change in the enzyme, perfectly aligning the catalytic groups.

> [!warning] Diagram Alert
> Lock and Key vs Induced Fit models of enzyme action showing rigid active site vs flexible active site wrapping around the substrate

---

### Enzyme Kinetics
**[[Michaelis-Menten theory|Michaelis-Menten Equation]]**
Defines the relationship between initial velocity ($V$) and substrate concentration ($[S]$):
$V = \frac{V_{max}[S]}{K_m + [S]}$

*   **Vmax**: Maximum velocity achieved when all enzyme active sites are saturated with substrate.
*   **Km (Michaelis Constant)**: The substrate concentration at which the reaction velocity is half of $V_{max}$ ($\frac{1}{2} V_{max}$).
    *   $K_m$ is **inversely proportional** to the affinity of the enzyme for its substrate. (Low $K_m$ = High affinity).

**Lineweaver-Burk Plot (Double Reciprocal Plot)**
Takes the reciprocal of the Michaelis-Menten equation to create a straight line, making it easier to calculate $V_{max}$ and $K_m$.
*   Y-intercept = $\frac{1}{V_{max}}$
*   X-intercept = $-\frac{1}{K_m}$

---

### Factors Affecting Enzyme Activity
1.  **Temperature**: Activity increases with temperature up to an Optimum temperature (usually 37Â°C in humans). Further increases cause **Protein denaturation**, rapidly dropping activity to zero.
2.  **pH**: Enzymes have an Optimum pH where catalytic groups are correctly ionized (e.g., [[Pepsin]] at pH 1.5-2.0, Trypsin at pH 7.8). Plots of activity vs. pH are bell-shaped.
3.  **Substrate Concentration**: Follows a rectangular hyperbola curve until saturation ($V_{max}$) is reached.

---

### Enzyme Inhibition
| Feature | [[Competitive Inhibition]] | [[Non-competitive Inhibition]] | [[Uncompetitive Inhibition]] |
| :--- | :--- | :--- | :--- |
| **Binding Site** | Active site | Allosteric site / Other site | Binds only to Enzyme-Substrate complex |
| **Substrate Analogue?**| Yes | No | No |
| **Reversibility** | Overcome by increasing $[S]$ | Cannot be overcome by $[S]$ | Cannot be overcome |
| **Effect on $K_m$** | **Increases** (Apparent $K_m$ $\uparrow$) | Unchanged | **Decreases** |
| **Effect on $V_{max}$** | Unchanged | **Decreases** | **Decreases** |
| **Lineweaver-Burk Plot**| Lines intersect at Y-axis | Lines intersect at X-axis | Lines are parallel |
| **Clinical Examples** | [[Methotrexate]] inhibits Dihydrofolate reductase; [[HMG-CoA Reductase Inhibitors\|Statins]] inhibit [[HMG-CoA reductase]]; [[Effects of Alcohol\|Ethanol]] for [[Alcohol - Acute and Chronic\|Methanol poisoning]] | [[Cyanide Poisoning\|Cyanide]] on Cytochrome c oxidase; [[Fluoride]] on Enolase | Rare; typically seen in multi-substrate reactions |

**[[Suicide Inhibition]] (Mechanism-Based Inactivation)**
A specialized form of irreversible inhibition where the inhibitor binds as a substrate, and the enzyme's own catalytic mechanism turns it into a highly reactive, irreversible poison.
*   *Examples*: Allopurinol on Xanthine oxidase; [[Aspirin#Aspirin|Aspirin]] on Cyclooxygenase (COX); [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] on bacterial Transpeptidase.

> [!warning] Diagram Alert
> Lineweaver-Burk plots demonstrating the shifts in X and Y intercepts for Competitive, Non-competitive, and Uncompetitive inhibition

---

### Regulation of Enzyme Activity
1.  **[[Allosteric Regulation]]**:
    *   Multi-subunit enzymes regulated by non-covalent binding of effector molecules at an **Allosteric site**.
    *   Do not follow Michaelis-Menten kinetics; display a **sigmoidal curve**.
    *   *Examples*: ATP and [[Citrate]] allosterically inhibit [[Phosphofructokinase\|Phosphofructokinase-1]]; Adenosine monophosphate activates it.
2.  **Covalent Modification**:
    *   Reversible addition/removal of functional groups (most commonly phosphorylation/dephosphorylation).
    *   *Fasting State* (Glucagon-driven): Enzymes are phosphorylated. (Active enzymes: [[Glycogen phosphorylase]], [[Hormone-sensitive lipase]]).
    *   *Fed State* (Insulin-driven): Enzymes are dephosphorylated. (Active enzymes: [[Glycogen synthase]], [[Acetyl-CoA carboxylase]]).
3.  **[[Serine Proteases#Zymogen Activation|Zymogen Activation]] (Proteolytic Cleavage)**:
    *   Irreversible activation of an inactive precursor (**Zymogen**) by cleaving specific peptide bonds.
    *   *Examples*: Pepsinogen $\rightarrow$ Pepsin; Trypsinogen $\rightarrow$ Trypsin; Clotting cascade factors.
4.  **Gene Induction and Repression**:
    *   Alters the total *quantity* of enzyme synthesized at the DNA/transcriptional level (Slowest regulatory mechanism).

---

### Isoenzymes (Isozymes)
Different physical or structural forms of an enzyme catalyzing the exact same reaction but differing in genetic origin, amino acid sequence, electrophoretic mobility, $K_m$, and tissue localization.

**1. Lactate Dehydrogenase (LDH)**
*   Tetramer formed by combinations of two subunits: Heart (H) and Muscle (M).
*   **LDH-1 (HHHH)**: Fastest electrophoretic mobility. Localized in [[Heart]] and RBCs.
*   **LDH-2 (HHHM)**: Localized in Heart and RBCs.
*   **LDH-3 (HHMM)**: Localized in Brain, kidney.
*   **LDH-4 (HMMM)**: Localized in Lungs, liver.
*   **LDH-5 (MMMM)**: Slowest mobility. Localized in Liver and [[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]].
*   *Clinical Significance*: Normally, LDH-2 > LDH-1. In a Myocardial Infarction (MI), LDH-1 leaks into the blood causing a **"Flipped Pattern"** (LDH-1 > LDH-2).

**2. [[Creatine Kinase]] (CK / CPK)**
*   Dimer formed by combinations of Brain (B) and Muscle (M) subunits.
*   **CK-1 (BB)**: Brain.
*   **CK-2 (MB)**: Heart (highly specific).
*   **CK-3 (MM)**: Skeletal muscle (predominant form).
*   *Clinical Significance*: Elevated **CK-MB** is a highly sensitive and early marker for Myocardial Infarction.

---

### Clinical Enzymology

**1. Diagnostic Enzymes (Biomarkers)**
Elevations of specific intracellular enzymes in the plasma indicate tissue-specific necrosis or damage.
*   **Myocardial Infarction**: Creatine Kinase-MB (early), [[Cardiac Troponins]] (most specific, though not enzymes), [[Aspartate transaminase\|AST]] (Aspartate transaminase), LDH-1.
*   **[[Chronic Liver Disease|Liver Diseases]] (Hepatocellular damage)**: Alanine transaminase (ALT) > AST (except in [[Alcoholic liver disease]] where AST > ALT ratio > 2:1).
*   **[[Post-Hepatic Jaundice|Obstructive Jaundice]] / Biliary tract disease**: Markedly elevated [[Alkaline phosphatase]] (ALP), [[Gamma-glutamyl transferase]] (GGT), 5'-Nucleotidase.
*   **[[Acute Pancreatitis]]**: Serum Amylase (rises early) and Serum Lipase (more specific, stays elevated longer).
*   **Bone Diseases** (e.g., [[Rickets]], [[Paget's Disease of Bone|Paget's disease]], [[Osteomalacia]]): Elevated Alkaline phosphatase (Bone isoenzyme).
*   **Prostate Cancer**: [[Acid phosphatase]] (Tartrate-labile) and Prostate-specific antigen (PSA).

**2. Therapeutic Enzymes**
*   **Streptokinase / [[Direct Thrombin Inhibitors|Urokinase]]**: Used as thrombolytics in Acute myocardial infarction and [[Deep vein thrombosis]] (activates plasminogen to dissolve clots).
*   **[[L-Asparaginase]]**: Treatment for [[Acute lymphoblastic leukemia]] (starves tumor cells of asparagine).
*   **Digestive enzyme replacements** (Pancrelipase): For [[Cystic fibrosis]] and [[Chronic pancreatitis]].
*   **Hyaluronidase**: Promotes diffusion of subcutaneously injected fluids.

**3. Analytical Enzymes (Laboratory Reagents)**
Used in clinical labs for highly specific biochemical estimations.
*   **Glucose oxidase / [[Hydroperoxidases|Peroxidase]]**: Specific estimation of Blood glucose.
*   **Urease**: Estimation of Blood urea.
*   **Cholesterol oxidase**: Estimation of [[Cholesterol|Serum cholesterol]].
*   **[[Enzyme-Linked Immunosorbent Assay]] (ELISA)** uses enzymes like Horseradish peroxidase or Alkaline phosphatase as tags for antigen/antibody detection.


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
