---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 18.1
Date: 2026-09-05
Time: 23:43
video link:
---
# Irreversible Cell Injury

## Definition and Pathophysiology

When a cell is exposed to a continuous, severe, or progressive injurious stimulus (such as prolonged ischemia or intense toxin exposure), it crosses a nebulous "point of no return" where it can no longer recover, even if the stimulus is removed. This state is termed **irreversible cell injury** and inevitably culminates in cell death, occurring via **necrosis** (accidental/unregulated death) or **apoptosis** (programmed cell death).

### The Two Cardinal Hallmarks of Irreversibility

Two critical phenomena consistently distinguish irreversible injury from reversible cell injury:

1. **Inability to reverse mitochondrial dysfunction**: The cell completely loses its ability to carry out oxidative phosphorylation and generate adenosine triphosphate ($\text{ATP}$), even upon reperfusion or reoxygenation.
2. **Profound disturbances in membrane function**: There is a catastrophic loss of selective membrane permeability, affecting the plasma membrane, lysosomal membranes, and mitochondrial membranes.

---

## Detailed Biochemical and Molecular Cascade

The transition from a reversibly injured state to irreversible cell death involves several tightly integrated biochemical events.

> [!Warning] Diagram alert: 
> Flowchart depicting the biochemical cascade of irreversible cell injury beginning with calcium influx and culminating in cellular enzymatic digestion.
```mermaid
flowchart TD
    %% SUBGRAPH 1: ETIOLOGY
    subgraph Etiology ["Inducing / Etiological Factors (Acquired & Genetic)"]
        A1["Hypoxia & Ischemia<br/>(Arterial obstruction e.g. thrombosis/atherosclerosis, cardiorespiratory failure, CO poisoning, anemia)"]
        A2["Physical Agents<br/>(Trauma, Extremes of temp, Radiation, Electric shock, Atmospheric pressure changes)"]
        A3["Chemical Agents, Toxins & Drugs<br/>(Cyanide, Mercuric chloride, CCl4, Acetaminophen, Alcohol, Pollutants)"]
        A4["Infectious Agents<br/>(Bacteria, Viruses, Fungi, Rickettsiae, Parasites)"]
        A5["Immunologic Reactions<br/>(Autoimmunity, Hypersensitivity Reactions)"]
        A6["Genetic Derangements<br/>(Gene defects, Enzyme deficiencies e.g. Galactose-1-phosphate uridyltransferase)"]
        A7["Nutritional Imbalances<br/>(Protein-calorie malnutrition, Vitamin deficiencies, Cholesterol excess)"]
        A8["Cellular Aging<br/>(Senescence, Telomere shortening, Free radical accumulation)"]
    end

    %% CONNECTION TO INITIAL DAMAGE (REVERSIBLE PHASE)
    A1 & A2 & A3 & A4 & A5 & A6 & A7 & A8 --> B1

    %% SUBGRAPH 2: REVERSIBLE PHASE NODE
    subgraph Reversible_Phase ["Reversible Cell Injury (Baseline Response)"]
        B1["Initial Biochemical Targets & Sublethal Damage<br/>- Decreased aerobic oxidative respiration & ATP depletion<br/>- Failure of Na+-K+ ATPase pump<br/>- Swelling of cell (Hydropic change) & organelles (Mitochondria/ER)<br/>- Anaerobic glycolysis, glycogen depletion & intracellular lactic acidosis (low pH)<br/>- Detachment of ribosomes & decreased protein synthesis<br/>- Cell membrane blebbing & myelin figures formation"]
    end

    %% TRANSITION PAST THE "POINT OF NO RETURN"
    B1 -->|"Persistent, Severe, or Progressive Stress"| C1

    %% SUBGRAPH 3: THE POINT OF NO RETURN
    subgraph Point_of_No_Return ["The Point of No Return (Irreversibility)"]
        C1["Hallmarks of Irreversibility<br/>1. Inability to reverse mitochondrial dysfunction (loss of ATP generation)<br/>2. Profound disturbances in membrane function (loss of selective permeability)<br/>3. DNA and nuclear chromatin destruction"]
    end

    %% BRANCHING OF INTERCONNECTED BIOCHEMICAL CASCADES
    C1 --> D_Ca
    C1 --> D_ROS
    C1 --> D_Mito
    C1 --> D_Lyso
    C1 --> D_Nuc

    %% SUBGRAPH 4: INTRACELLULAR CASCADES
    subgraph Intracellular_Cascades ["Biochemical Cascades of Irreversible Cell Injury"]

        subgraph Calcium_Path ["Calcium Homeostasis Loss & Enzyme Activation"]
            D_Ca["Profound Intracellular Ca2+ Influx<br/>(Extracellular influx & release from mitochondrial/ER stores)"]
            D_Ca --> D_Ca1["Activation of Ca2+-Dependent Enzymes"]
            D_Ca1 --> E_Phos["Phospholipases<br/>(Degrades membrane phospholipids -> loss of lipid bilayer)"]
            D_Ca1 --> E_Prot["Proteases<br/>(Degrades cytoskeletal anchoring proteins e.g. desmin, cytokeratin, vimentin, neurofilaments)"]
            D_Ca1 --> E_Endo["Endonucleases & DNases<br/>(Cleaves nuclear DNA and nucleoproteins)"]
            D_Ca1 --> E_ATP["ATPases<br/>(Accelerates terminal ATP depletion)"]
        end

        subgraph Free_Radical_Path ["Oxidative Stress & Membrane Lipid Peroxidation"]
            D_ROS["Generation of Reactive Oxygen Species (ROS)<br/>(Superoxide O2-, Hydrogen peroxide H2O2, Peroxynitrite ONOO-)"]
            D_ROS --> D_ROS1["Fenton Reaction<br/>Fe2+ + H2O2 -> Fe3+ + .OH + OH-"]
            D_ROS1 --> D_ROS2["Hydroxyl Radical (.OH)<br/>(Most reactive and potent free radical)"]
            D_ROS2 --> E_Lipid["Lipid Peroxidation of Membranes<br/>(Autocatalytic propagation -> extensive membrane damage)"]

            E_Phos & E_Lipid --> F_MemDam["Overt Membrane Damage & Loss of Phospholipids"]

            F_MemDam --> F_Det["Accumulation of Lipid Breakdown Products<br/>(Unesterified free fatty acids, acyl carnitine, lysophospholipids)<br/>- Exerts a highly damaging detergent effect on membranes"]

            F_MemDam --> F_Synth["Decreased Phospholipid Synthesis<br/>(Due to lack of ATP and mitochondrial injury)"]
        end

        subgraph Mitochondrial_Path ["Mitochondrial Membrane Damage & MPTP Opening"]
            D_Mito["Mitochondrial Membrane Damage"]
            D_Mito --> D_Mito1["Opening of high-conductance Mitochondrial Permeability Transition Pore (MPTP)"]
            D_Mito1 --> E_ProtGrad["Dissipation of proton gradient & loss of mitochondrial membrane potential"]
            E_ProtGrad --> E_ATPD["Failure of oxidative phosphorylation -> Terminal, progressive ATP depletion"]

            D_Mito1 --> E_Dens["Electron Microscopy Feature:<br/>Large, flocculent, amorphous densities in mitochondrial matrix<br/>(Precipitated calcium and proteins - key EM hallmark of irreversibility)"]

            D_Mito1 --> E_Leak["Leakage of Pro-apoptotic & Death-Inducing Proteins into Cytosol"]
            E_Leak --> E_Apop["Activation of Apoptosis pathway:<br/>- Cytochrome C binds Apaf-1 to form Apoptosome -> activates initiator Caspase-9<br/>- Smac/DIABLO neutralizes Inhibitors of Apoptosis Proteins (IAPs)<br/>- Pro-apoptotic BAX, BAK, and BID feed the cascade"]
        end

        subgraph Lysosomal_Path ["Lysosomal Membrane Damage & Autolysis"]
            D_Lyso["Lysosomal Membrane Damage"]
            D_Lyso --> D_Lyso1["Leakage of Lysosomal Hydrolytic Enzymes into Cytosol<br/>(RNases, DNases, proteases, acid phosphatases, glucosidases, lipases, cathepsins)"]
            D_Lyso1 --> E_Acid["Activation of acid hydrolases under acidic pH<br/>(Acidic pH driven by lactic acidosis from anaerobic glycolysis)"]
            E_Acid --> E_Dig["Enzymatic digestion of cellular components<br/>(Proteins, RNA, DNA, glycogen)"]
        end

        subgraph Nuclear_Path ["Nuclear Damage & Chromatin Destruction"]
            D_Nuc["Nuclear DNA & Nucleoprotein Damage<br/>(Driven by endonucleases, DNases, and ROS)"]
            D_Nuc --> D_Nuc1["Microscopic Nuclear Patterns (Light Microscopy)"]
            D_Nuc1 --> E_Pyk["Pyknosis:<br/>Nuclear shrinkage & condensation of chromatin (dark basophilic shrunken mass resembling an ink drop)"]
            D_Nuc1 --> E_Rhe["Karyorrhexis:<br/>Fragmentation of pyknotic nucleus into granular clumps"]
            D_Nuc1 --> E_Lys["Karyolysis:<br/>Progressive fading of basophilia & nuclear dissolution by DNase (leads to a ghost nucleus)"]
            E_Pyk & E_Rhe & E_Lys --> E_Dis["Complete disappearance of the nucleus in 1-2 days"]
        end
    end

    %% SUBGRAPH 5: ISCHEMIA-REPERFUSION INJURY
    subgraph Reperfusion ["Ischemia-Reperfusion Injury (Additional Aggravation)"]
        R1["Restoration of blood flow / reoxygenation to ischemic tissues"]
        R1 --> R2["1. Calcium Overload (Bathing cell in Ca2+ rich fluid while ATP is low)"]
        R1 --> R3["2. Massive ROS Generation (Mainly by infiltrating neutrophils)"]
        R1 --> R4["3. Influx of Inflammatory Cells (Leukocytes recruited via TNF, IL-1, selectins, integrins)"]
        R1 --> R5["4. Complement Activation (IgM deposition/alternative pathway -> MAC C5b-9 lysis)"]

        R2 --> R_CB["Myocyte Hypercontracture & Contraction Band Necrosis<br/>(Intense transverse eosinophilic bands of hypercontracted sarcomeres d/t Ca2+ influx - agonal tetanic state)"]
        R3 --> E_Lipid
        R4 & R5 --> E_Lipid
    end

    %% CONVERGENCE TO NECROSIS
    E_Dig & E_Dis & F_MemDam & E_ATPD --> G_Nec

    %% SUBGRAPH 6: CONSEQUENCES & MARKERS
    subgraph Consequences ["Consequences & Diagnostic Markers of Irreversible Cell Injury"]
        G_Nec["Irreversible Cell Death: Necrosis<br/>- Accidental, unregulated death of multiple cells<br/>- Accompanied by denaturation of proteins, autolysis/heterolysis, membrane rupture<br/>- Triggers Local Host Reaction (Acute Inflammation) to clear debris"]

        G_Nec --> G_MemRup["Overt Plasma Membrane Rupture"]

        G_MemRup --> G_Leak["Leakage of Tissue-Specific Intracellular Proteins/Enzymes into Circulation"]

        subgraph Serum_Markers ["Specific Diagnostic Serum Markers (NEET-PG/INICET Relevant)"]
            M_Heart["Myocardial Necrosis Markers:<br/>- Cardiac Troponin I (cTnI) & T (cTnT) (Gold standard; rise in 4-8h, peak 12-24h, elevated for 5-10 days)<br/>- CK-MB (Activity/Mass; rise 3-6h, peak 12-24h, returns to normal in 2-3 days, allows diagnosis of re-infarction)<br/>- LDH-1 (LDH-1:LDH-2 flip), AST/SGOT (Historical, low specificity)"]
            M_Liver["Hepatic Necrosis Markers:<br/>- ALT/SGPT (Highly liver-specific)<br/>- AST/SGOT (Mitochondrial and cytosolic)"]
            M_Pancreas["Pancreatic Necrosis Markers:<br/>- Lipase (Highly specific)<br/>- Amylase (Also salivary)"]
        end

        G_Leak --> M_Heart & M_Liver & M_Pancreas

        subgraph Necrosis_Patterns ["Morphological Patterns of Necrosis"]
            P_Coag["Coagulative Necrosis:<br/>- Cause: Ischemia/infarct in all solid organs except brain (e.g. heart, kidney, spleen)<br/>- Mechanism: Acidosis denatures structural & enzymatic proteins -> blocks proteolysis<br/>- Morphology: Outlines of cells ('tombstones') and tissue architecture preserved for days; increased eosinophilia"]
            P_Liq["Liquefactive Necrosis:<br/>- Cause: CNS/brain ischemia (microglial proteolytic enzymes) and suppurative infections (pus/abscess)<br/>- Mechanism: Enzymatic digestion/lysis of cells dominates over protein denaturation<br/>- Morphology: Outlines lost; tissue transformed into liquid viscous mass; cysts/cavities formed"]
            P_Cas["Caseous Necrosis:<br/>- Cause: Tuberculosis infection (delayed hypersensitivity reaction to mycobacterial antigens)<br/>- Mechanism: Combination of coagulative and liquefactive necrosis<br/>- Morphology: Cheesy white appearance; amorphous, granular eosinophilic debris; surrounded by granulomatous reaction (Langhans giant cells, epithelioid cells, lymphocytes)"]
            P_Fat["Fat Necrosis:<br/>- Cause: Enzymatic (acute pancreatitis around pancreas/omentum) vs Traumatic (breast trauma)<br/>- Mechanism: Activated pancreatic lipases hydrolyze triglycerides to fatty acids; combine with calcium (Saponification)<br/>- Morphology: Chalky white deposits; cloudy necrotic fat cells surrounded by inflammatory reaction"]
            P_Fib["Fibrinoid Necrosis:<br/>- Cause: Immune-mediated vascular injury (Type III HSN e.g. polyarteritis nodosa, SLE, malignant HTN, Aschoff bodies)<br/>- Mechanism: Deposition of antigen-antibody complexes and fibrin-like proteinaceous material in vessel walls<br/>- Morphology: Bright pink, homogeneous, glassy staining of vessel walls; surrounded by neutrophil debris (leukocytoclasis)"]
            P_Gang["Gangrenous Necrosis:<br/>- Cause: Limb ischemia (arterial occlusion)<br/>- Dry Gangrene: Predominantly coagulative necrosis; dry, shrunken, black (iron sulfide)<br/>- Wet Gangrene: Superadded bacterial infection; liquefactive necrosis dominates; soft, swollen, putrid; high risk of septicemia"]
        end

        G_Nec --> P_Coag & P_Liq & P_Cas & P_Fat & P_Fib & P_Gang
    end

    R_CB --> P_Coag

    %% SUBGRAPH 7: SPECIAL STAINS
    subgraph Stains ["Special Pathological Stains & Diagnostic Tools"]
        S_TTC["TTC & NBT Stains:<br/>- Viable tissue stains brick-red (TTC) or blue (NBT) due to active dehydrogenases<br/>- Necrotic infarcted areas remain unstained (pale/white) due to enzyme leakage"]
        S_Calc["Calcium/Saponification Stains:<br/>- Von Kossa (stains calcium black)<br/>- Alizarin Red S (stains calcium red)"]
        S_Lipid["Lipid Stains:<br/>- Oil Red O, Sudan Black, Sudan III & IV (stain lipid vacuoles red/black in frozen section)"]
        S_Iron["Iron/Hemosiderin Stains:<br/>- Perl's Prussian Blue (stains ferric iron blue in hemosiderosis/hemochromatosis)"]
        S_Mela["Melanin Stains:<br/>- Masson-Fontana (stains melanin black)<br/>- DOPA reaction"]
    end

    P_Coag --> S_TTC
    P_Fat --> S_Calc
    P_Fat --> S_Lipid
    M_Heart --> S_TTC
```
### 1. Calcium Influx and Loss of Calcium Homeostasis
Normally, intracellular free cytosolic calcium ($\text{Ca}^{2+}$) is maintained at extremely low levels ($\sim 0.1 \ \mu\text{mol}$) compared to extracellular levels ($\sim 1.3 \ \text{mmol}$), sequestered mainly inside the endoplasmic reticulum ($\text{ER}$) and mitochondria.
- Severe ischemia and membrane damage cause a massive influx of extracellular $\text{Ca}^{2+}$ across the plasma membrane, alongside its release from intracellular stores.
- This profound rise in cytosolic $\text{Ca}^{2+}$ acts as a master-switch that activates multiple damaging, calcium-dependent cellular enzymes.

### 2. Enzymatic Activation and Targeted Destruction
The elevated cytosolic $\text{Ca}^{2+}$ activates four major classes of destructive enzymes:

|Activated Enzyme|Target of Action|Pathological Consequence|
|:--|:--|:--|
|**Phospholipases**|Membrane phospholipids|Accelerated degradation of the lipid bilayer, causing severe membrane damage.|
|**Proteases**|Cytoskeletal proteins|Cleavage and disruption of the structural anchoring network of the cell membrane.|
|**Endonucleases & DNases**|Nuclear chromatin & DNA|Genomic DNA fragmentation and chromatin damage.|
|**ATPases**|Remaining cellular $\text{ATP}$|Accelerated depletion of the cell's energy reserves.|

### 3. Progressive Membrane Damage
Catastrophic membrane damage is driven by three main mechanisms:
- **Increased Phospholipid Breakdown**: Activated $\text{Ca}^{2+}$-dependent phospholipases rapidly degrade membrane phospholipids. This yields toxic lipid breakdown products (unesterified free fatty acids and lysophospholipids) which exert a destructive detergent-like effect on membranes.
- **Decreased Phospholipid Synthesis**: Depletion of cellular $\text{ATP}$ compromises the energy-dependent pathways required for phospholipid synthesis, hindering membrane repair.
- **Cytoskeletal Damage**: Activated intracellular proteases degrade cytoskeletal filaments (microfilaments, microtubules, intermediate filaments). Combined with cell swelling, this detaches the cell membrane from its protective inner scaffold, making it susceptible to stretching and rupture.

### 4. Lysosomal Membrane Damage and Autolysis
Rupture of the lysosomal membranes causes highly destructive, acidic hydrolytic enzymes (such as ribonucleases, deoxyribonucleases, proteases, lipases, and phosphatases) to leak out into the cytoplasm.
- These enzymes, which are highly active in the acidic intracellular pH induced by lactic acidosis, rapidly digest all major cellular components, leading to cell death and **autolysis**.

---

## Morphological Manifestations

### Light Microscopic Nuclear Changes
The destruction of DNA and chromatin produces three classic, sequential nuclear patterns under light microscopy:
1. **Pyknosis**: Characterized by nuclear shrinkage and increased basophilia. The chromatin condenses into a dense, shrunken, solid basophilic mass.
2. **Karyorrhexis**: The pyknotic nucleus undergoes fragmentation into multiple small, dispersed basophilic granules.
3. **Karyolysis**: The basophilia of the chromatin progressively fades due to enzymatic digestion of DNA by activated deoxyribonuclease ($\text{DNase}$). This leaves behind a faint "ghost nucleus" which completely disappears in 1 to 2 days.

_Note: These nuclear alterations represent the most important light microscopic marker of cell death._

### Cytoplasmic and Ultrastructural (EM) Changes
- **Increased Eosinophilia**: The necrotic cell cytoplasm appears intensely bright pink when stained with Hematoxylin and Eosin ($\text{H\&E}$). This is due to the loss of cytoplasmic $\text{RNA}$ (which normally binds the blue dye hematoxylin) and the accumulation of denatured cytoplasmic proteins (which bind strongly to the red dye eosin).
- **Glassy, Moth-Eaten Appearance**: The cytoplasm assumes a homogeneous, glassy texture due to the loss of glycogen particles. Once enzymes digest the organelles, vacuoles form, giving it a "moth-eaten" look.
- **Mitochondrial Megadilation**: Mitochondria undergo marked swelling, containing **large, flocculent, amorphous densities** (representing precipitated calcium salts and denatured proteins). _This is the pathognomonic ultrastructural (EM) hallmark of irreversibility._
- **Myelin Figures**: Large, whorled phospholipid precipitates derived from damaged plasma and organellar membranes accumulate in the cytosol. These may either be phagocytosed by macrophages or undergo calcification to form calcium soaps.

---

## Reversible vs. Irreversible Cell Injury

The structural and functional differences between these two stages of cell injury are summarized below:

|Feature|Reversible Cell Injury|Irreversible Cell Injury|
|:--|:--|:--|
|**Definition**|Cell can return to structural and functional normalcy if the stimulus is removed.|Cell cannot return to normal and progresses inevitably to cell death.|
|**Cellular Swelling**|Earliest manifestation; results from $\text{Na}^+/\text{K}^+$-pump failure.|Swelling is extreme, leading to membrane discontinuities and cellular rupture.|
|**Plasma Membrane**|Intact; shows blebbing, blunting, and loss of microvilli.|Disrupted with frank fragmentation and loss of selective permeability.|
|**Mitochondria**|Swelling and appearance of _small_ amorphous densities.|Marked dilation containing _large, flocculent, amorphous densities_.|
|**Endoplasmic Reticulum**|Dilated with detachment of ribosomes.|Swelling, fragmentation, and complete lysis of the organelle.|
|**Lysosomes**|Intact; autophagy of organelles may be present.|Rupture with leakage and activation of acid hydrolases into the cytosol.|
|**Nucleus**|Chromatin clumping (basophilia may be slightly altered).|Pyknosis, Karyorrhexis, and Karyolysis.|
|**Calcification**|Absent.|Dystrophic calcification of dead tissue may occur.|

---

## NEET-PG & INICET High-Yield Focus

- **Susceptibility Hierarchy**: Neurons are the most vulnerable cells to hypoxia; irreversible global brain damage occurs just **5 minutes** after global ischemia/hypoxia. Skeletal muscle cells and fibroblasts are highly resistant and can survive for several hours under similar hypoxic conditions.
- **Mitochondrial Landmark**: On electron microscopy, the appearance of **large, flocculent, amorphous densities (precipitated calcium)** within the mitochondria is the definitive indicator of irreversible cell injury and it is the first organelle to show signs of calcification. 
- **Mnemonic for Nuclear Changes**: To remember the nuclear changes in irreversible cell death: **P**lease **K**ill **K**enny:
    - **P**yknosis (Shrinkage)
    - **K**aryorrhexis (Fragmentation)
    - **K**aryolysis (Dissolution)

### Diagnostic Biomarkers of Tissue Necrosis
When a cell undergoes irreversible injury and membrane rupture, intracellular enzymes leak out into the circulation. These proteins serve as highly specific clinical biomarkers:

|Tissue Involved|Elevated Serum Biomarker|Clinical Utility|
|:--|:--|:--|
|**Myocardium**|**Cardiac Troponins (cTnT, cTnI)**|Most sensitive and specific markers for Myocardial Infarction; detectable in blood as early as 2 hours post-necrosis.|
||**CK-MB (Creatine Kinase-MB)**|Highly useful for detecting re-infarction.|
|**Hepatocytes**|**ALT (Alanine Aminotransferase)**|Highly sensitive and specific marker of acute hepatocellular injury (viral/toxic hepatitis).|
||**AST (Aspartate Aminotransferase)**|Present in both the cytosol and mitochondria; elevated in liver or cardiac necrosis.|
|**Pancreas**|**Lipase & Amylase**|Rises rapidly in acute pancreatitis; lipase is highly specific.|
|**Bile Duct Epithelium**|**Alkaline Phosphatase (ALP)**|Sensitive marker of biliary/cholestatic damage.|

---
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
