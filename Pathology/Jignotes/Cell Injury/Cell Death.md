---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 19
---
# Cell Death

### Cell Death Overview
Cell death is the ultimate consequence of irreversible cell injury. It occurs when cells are damaged beyond repair or when they have fulfilled their physiological functions. The two principal and most well-defined mechanisms of cell death are [[Tissue Necrosis|necrosis]] and [[apoptosis]]. Other specialized or hybrid pathways include [[necroptosis]], [[pyroptosis]], ferroptosis, and autolysis.

> [!warning] Diagram Alert
> flowchart showing the progression from reversible cell injury to irreversible cell injury culminating in the various pathways of cell death #pgpath 
```mermaid
graph TD
    classDef injury style fill:#f9f,stroke:#333,stroke-width:2px;
    classDef reversible style fill:#bbf,stroke:#333,stroke-width:1px;
    classDef point style fill:#ff9,stroke:#333,stroke-width:2.5px;
    classDef irreversible style fill:#fbc,stroke:#333,stroke-width:1.5px;
    classDef death style fill:#faa,stroke:#333,stroke-width:2px;

    Start["Injurious Stimulus<br>(Ischemia, Hypoxia, Toxins, Radiation, Trauma)"] --> Reversible["REVERSIBLE CELL INJURY"]:::reversible

    %% Reversible Injury Pathway
    Reversible --> MitoDys["Mitochondrial Dysfunction"]
    MitoDys --> ATPDec["Decreased Oxidative Phosphorylation<br>(ATP Depletion)"]

    ATPDec --> PumpFail["Failure of Na+-K+ ATPase Pump"]
    PumpFail --> Influx["Influx of Na+, Ca2+, and H2O<br>Efflux of K+"]
    Influx --> Swelling["CELLULAR SWELLING<br>(Hydropic Change / Vacuolar Degeneration)<br>Events: Loss of microvilli, membrane blebs, ER dilation"]

    ATPDec --> Glycolysis["Increased Anaerobic Glycolysis"]
    Glycolysis --> Acidosis["Lactic Acid Accumulation<br>(Intracellular Lactic Acidosis)"]
    Acidosis --> pHDrop["Decreased Intracellular pH"]
    pHDrop --> Chromatin["Clumping of Nuclear Chromatin"]

    ATPDec --> RibosomeDet["Detachment of Ribosomes from RER"]
    RibosomeDet --> ProtDec["Decreased Protein Synthesis"]

    Swelling --> Recovery["If Stimulus Removed: Recovery"]
    Chromatin --> Recovery
    ProtDec --> Recovery
    Recovery --> Homeostasis["Normal Cell Homeostasis"]

    %% Point of No Return
    Swelling -. "Persistent / Severe Stress" .-> Point["POINT OF NO RETURN"]:::point
    Chromatin -. "Persistent / Severe Stress" .-> Point
    ProtDec -. "Persistent / Severe Stress" .-> Point

    %% Irreversible Injury Pathway
    Point --> Irreversible["IRREVERSIBLE CELL INJURY"]:::irreversible

    Irreversible --> MitoSevere["Severe Mitochondrial Damage"]
    MitoSevere --> MitoDensities["Marker: Large, flocculent amorphous densities<br>(Inability to restore ATP generation)"]

    Irreversible --> MembDamage["Profound Membrane Damage<br>(Loss of Selective Permeability)"]
    MembDamage --> CaInflux["Massive Cytosolic Calcium Influx"]
    MitoDensities --> CaInflux

    CaInflux --> EnzymeAct["Activation of Intracellular Enzymes"]

    EnzymeAct --> Phospholipases["Phospholipases<br>(Event: Membrane phospholipid breakdown)"]
    EnzymeAct --> Proteases["Proteases<br>(Event: Cytoskeletal degradation and loss of tethers)"]
    EnzymeAct --> Endonucleases["Endonucleases / DNAses<br>(Event: Nuclear DNA enzymatic degradation)"]
    EnzymeAct --> ATPases["ATPases<br>(Event: Accelerated ATP depletion)"]

    Phospholipases --> Leakage["Leakage of Intracellular Enzymes into Serum<br>(Necrosis Markers: Troponin I/T, CK-MB, LDH, AST, ALT)"]
    Proteases --> StructuralLoss["Loss of membrane integrity and cytoskeletal collapse"]
    Endonucleases --> NuclearChanges["Nuclear Damage Patterns:<br>Pyknosis (Shrinkage) -> Karyorrhexis (Fragmentation) -> Karyolysis (Dissolution)"]

    %% Pathways of Cell Death
    StructuralLoss --> CellDeath["CELL DEATH PATHWAYS"]:::death
    NuclearChanges --> CellDeath
    Leakage --> CellDeath

    %% 1. Necrosis
    CellDeath --> Necrosis["1. NECROSIS<br>(Accidental, unregulated cell death with local inflammation)"]:::death
    Necrosis --> NecMorph["Morphological Patterns:<br>- Coagulative (Ischemic infarcts of solid organs)<br>- Liquefactive (Brain infarcts, abscesses)<br>- Caseous (Tuberculosis granulomas)<br>- Fat (Pancreatitis, trauma)<br>- Fibrinoid (Immune vasculitis, malignant HTN)<br>- Gangrenous (Limb ischemia, wet/dry gangrene)"]

    %% 2. Apoptosis
    CellDeath --> Apoptosis["2. APOPTOSIS<br>(Active, energy-dependent, programmed suicide of single cells)<br>Markers: Active Caspase-3, CD95 (Fas) Expression"]:::death

    Apoptosis --> Intrinsic["Intrinsic (Mitochondrial) Pathway<br>(Triggered by DNA damage, ER stress, loss of survival signals)"]
    Intrinsic --> BH3["Sensors: BH3-only proteins<br>(BIM, BAD, BID, PUMA, NOXA)"]
    BH3 --> BaxBak["Activation of BAX and BAK Effector Proteins"]
    BaxBak --> MOMP["Mitochondrial Outer Membrane Permeabilization (MOMP)<br>(Neutralizes anti-apoptotic BCL2, BCL-XL, MCL1)"]
    MOMP --> CytoC["Release of Cytochrome c into Cytosol"]
    CytoC --> Apoptosome["Cyto c binds APAF-1 to form the Apoptosome"]
    Apoptosome --> Casp9["Activation of Initiator Caspase-9"]
    Casp9 --> CaspExec["Activation of Executioner Caspases (Caspase-3, 6, 7)"]

    Apoptosis --> Extrinsic["Extrinsic (Death Receptor) Pathway<br>(Triggered by ligand engagement)"]
    Extrinsic --> ReceptorLigand["Ligation of Fas (CD95) by FasL or TNFR1 by TNF"]
    ReceptorLigand --> FADD["FADD Adapter Protein Recruitment"]
    FADD --> Casp8["Activation of Initiator Caspase-8 / 10"]
    Casp8 --> CaspExec

    Apoptosis --> CTLPath["Cytotoxic T-Lymphocyte (CTL) Pathway"]
    CTLPath --> Perforin["Perforin (pore formation) and Granzyme secretion"]
    Granzyme --> CaspExec

    CaspExec --> ApoEvents["Apoptotic Execution Events:<br>- Cytoskeletal breakdown (cell shrinkage, blebbing)<br>- Endonuclease activation (Ladder Pattern on gel electrophoresis)"]
    ApoEvents --> Phagocytosis["Efferocytosis / Phagocytosis by Macrophages<br>Markers: Phosphatidylserine flip to outer membrane, Annexin V binding"]

    %% 3. Necroptosis
    CellDeath --> Necroptosis["3. NECROPTOSIS<br>(Caspase-independent programmed necrosis)"]:::death
    Necroptosis --> NecLigation["TNFR1 Ligation by TNF"]
    NecLigation --> RIPK["RIPK1 & RIPK3 Complex Assembly"]
    RIPK --> MLKL["Phosphorylation of MLKL"]
    MLKL --> NecPores["MLKL forms pores in the plasma membrane -> Lysis & Inflammation"]

    %% 4. Pyroptosis
    CellDeath --> Pyroptosis["4. PYROPTOSIS<br>(Fever-inducing programmed cell death)"]:::death
    Pyroptosis --> NLR["Engagement of Cytoplasmic Innate Immune Receptors (NLRs/NOD)"]
    NLR --> Inflammasome["NLRP3 Inflammasome Activation"]
    Inflammasome --> Casp1["Activation of Caspase-1"]
    Casp1 --> PyroLysis["Cleavage of precursor IL-1 to active IL-1β<br>Event: Cell lysis and release of inflammatory cytokines"]

    %% 5. Ferroptosis
    CellDeath --> Ferroptosis["5. FERROPTOSIS<br>(Iron-dependent cell death)"]:::death
    Ferroptosis --> IronAccum["Excessive Intracellular Iron (Fe2+) and ROS"]
    IronAccum --> Peroxidation["Unchecked membrane lipid peroxidation<br>(Overwhelms glutathione-dependent defenses)"]
    Peroxidation --> PermLoss["Loss of plasma membrane permeability & function"]

    %% 6. Autophagy
    CellDeath --> Autophagy["6. AUTOPHAGY<br>(Self-eating survival/death mechanism)"]:::death
    Autophagy --> NutrientDep["Nutrient Deprivation / Cell Stress"]
    NutrientDep --> Phagophore["Phagophore / Isolation Membrane Formation"]
    Phagophore --> Autophagosome["Autophagosome Sequestration<br>Marker: LC3 protein coating"]
    Autophagosome --> AutoLysosome["Fusion with Lysosome -> Lysosomal Hydrolase Degradation"]
```
### Necrosis
Necrosis is an "accidental" and unregulated form of cell death involving a large group of cells. It is always indicative of a pathologic process and is characteristically followed by [[acute inflammation]] to clear the cellular debris.

**Pathogenesis:**
*   Severe damage to the [[plasma membrane]] leads to the loss of ion homeostasis and leakage of cellular contents.
*   [[Lysosomes#Lysosomal Enzymes|Lysosomal enzymes]] enter the cytoplasm and digest the cell via enzymatic degradation.
*   Intracellular proteins undergo rapid denaturation.
*   Leaked cellular contents, such as damage-associated molecular patterns (DAMPs) including [[adenosine triphosphate]] and [[Uric Acid Synthesis Inhibitors|uric acid]], trigger a surrounding inflammatory response.

**Morphology of Necrosis:**
*   **Cytoplasmic Changes:** Cells become intensely eosinophilic (pink) due to the loss of basophilic [[Transcription|ribosomal RNA]] and the increased binding of eosin to denatured intracellular proteins. The cytoplasm may appear glassy due to glycogen loss or moth-eaten due to organelle digestion.
*   **Nuclear Changes:** The morphologic hallmark of cell death is the loss of the nucleus, progressing through three stages:
    1.  **Pyknosis:** Nuclear shrinkage and increased basophilia (chromatin clumping).
    2.  **Karyorrhexis:** Fragmentation of the pyknotic nucleus.
    3.  **Karyolysis:** Dissolution of the nucleus due to endonucleases.

#### Types of Necrosis
| Type of Necrosis          | Characteristics & Pathogenesis                                                                                                                                                                                                                                                                                | Clinical Examples                                                                                                                          |
| :------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :----------------------------------------------------------------------------------------------------------------------------------------- |
| **Coagulative necrosis**  | Cellular architecture is preserved for several days; cells become anucleate, eosinophilic "ghosts". Results from the denaturation of structural proteins and enzymes, which blocks proteolysis.                                                                                                               | Ischemia/[[infarction]] in all solid organs **except** the brain (e.g., [[Myocardial Infarction)\|myocardial infarction]], renal infarct). |
| **Liquefactive necrosis** | Tissue is completely digested by hydrolytic enzymes into a liquid, viscous mass. Loss of cell outlines.                                                                                                                                                                                                       | Brain infarction (due to microglial enzymes), bacterial [[abscesses]] (neutrophil enzymes), fungal infections.                             |
| **Caseous necrosis**      | Friable, cheese-like appearance. Combination of coagulative and liquefactive necrosis. Microscopically shows structureless granular debris enclosed within a granulomatous inflammatory border.                                                                                                               | [[Tuberculosis]] (mycobacterial infection), systemic fungal infections like [[histoplasmosis]] and blastomycosis.                          |
| **Fat necrosis**          | Focal fat destruction by lipases. Released fatty acids combine with calcium to form chalky-white deposits ([[saponification]]).                                                                                                                                                                               | [[Acute pancreatitis]] (enzymatic), trauma to the breast (traumatic).                                                                      |
| **Fibrinoid necrosis**    | Deposition of immune complexes and fibrin in arterial walls. Appears brightly eosinophilic and hyaline-like.                                                                                                                                                                                                  | [[Polyarteritis nodosa]] (PAN), malignant hypertension, [[rheumatic fever]] (Aschoff bodies), Type III hypersensitivity reactions.         |
| **Gangrenous necrosis**   | Not a specific pattern of cell death but a clinical term. Involves coagulative necrosis of multiple tissue layers due to ischemia (Dry gangrene). If superimposed bacterial infection occurs, it becomes liquefactive (Wet gangrene). Also had one variant called gas gangrene by [[Clostridium Perfringens]] | Ischemia of the lower limbs or [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]].                               |

> **Mnemonic:** To remember the types of necrosis: **C**ats **L**ike **C**heese, **F**at, **F**ish, and **G**rass. 
> (**C**oagulative, **L**iquefactive, **C**aseous, **F**at, **F**ibrinoid, **G**angrenous)

### Apoptosis
Apoptosis is a tightly regulated, energy-dependent pathway of programmed cell death ("cell suicide") designed to eliminate single, unwanted, or irreparably damaged host cells. Unlike necrosis, it does not elicit an inflammatory response because the cell membrane remains intact. Note: The nematode *Caenorhabditis elegans* is the most common organism used to study apoptotic pathways.

**Causes of Apoptosis:**
*   **Physiological:** Embryogenesis (e.g., formation of digits), endometrial shedding during the [[menstrual cycle]], involution of hormone-dependent tissues upon hormone withdrawal, deletion of autoreactive [[T cells]].
*   **Pathological:** Irreparable DNA damage (e.g., from radiation), accumulation of misfolded proteins (endoplasmic reticulum stress), viral infections (e.g., [[adenovirus]], [[HIV  AIDS|HIV]]).

**Morphology of Apoptosis:**
*   Cell shrinkage with dense, intensely eosinophilic cytoplasm.
*   Chromatin condensation and nuclear fragmentation.
*   Intact plasma membrane with cytoplasmic blebbing.
*   Formation of membrane-bound apoptotic bodies containing organelles.
*   Rapid phagocytosis by [[macrophages]] (efferocytosis) without surrounding inflammation.

**Mechanism of Apoptosis:**
Apoptosis is mediated by a cascade of proteolytic enzymes called caspases (cysteine proteases that cleave after aspartic acid residues).
1.  **Initiation Phase:**
    *   **Intrinsic (Mitochondrial) Pathway (90%):** Triggered by cellular stress, DNA damage, or loss of survival signals. Regulated by the ==BCL-2== family of proteins. Pro-apoptotic proteins (BAX, BAK) increase mitochondrial permeability, releasing [[cytochrome c]] into the cytosol. Anti-apoptotic proteins (BCL-2, BCL-XL) inhibit this release. ==Initiator: Caspase 9==.
    *   **Extrinsic (Death Receptor) Pathway (10%):** Triggered by ligand binding to surface death receptors (e.g., FAS receptor/CD95 binding to FAS ligand, or TNF receptor). Initiator: Caspase 8 (and 10).
2.  **Execution Phase:** Both pathways converge on the activation of executioner caspases (Caspase 3, 6, and 7). These activate endonucleases (which break down DNA) and proteases (which degrade the cytoskeleton).
3.  **Removal Phase:** The lipid [[phosphatidylserine]] flips from the inner leaflet to the outer leaflet of the plasma membrane, acting as an "eat me" signal. It is recognized by macrophages (using Annexin V as a marker in lab testing) leading to rapid phagocytosis.

> [!warning] Diagram Alert
> Illustration comparing the intrinsic mitochondrial pathway and the extrinsic death receptor pathway converging on executioner caspases #pgpath 
```mermaid
graph TD
    %% Styling and configuration
    classDef intrinsic fill:#ffe6f2,stroke:#ff66b2,stroke-width:2px;
    classDef extrinsic fill:#e6f2ff,stroke:#3399ff,stroke-width:2px;
    classDef execution fill:#fff2cc,stroke:#ff9933,stroke-width:2px;
    classDef termination fill:#e6f9e6,stroke:#33cc33,stroke-width:2px;

    subgraph Intrinsic_Mitochondrial_Pathway ["Intrinsic (Mitochondrial) Pathway"]
        CellStress[Cell Injury / DNA Damage / Growth Factor Withdrawal / ER Stress] -->|Activates| BH3[BH3-only Sensors<br>BIM, BID, BAD, PUMA, NOXA]
        BH3 -->|Inhibits| AntiApoptotic[Anti-apoptotic Proteins<br>BCL2, BCL-XL, MCL1]
        BH3 -->|Activates| Effectors[Pro-apoptotic Effectors<br>BAX, BAK]
        AntiApoptotic -.->|Normally Blocks| Effectors
        Effectors -->|Oligomerization & Pore Formation| MOMP[MOMP<br>Mitochondrial Outer Membrane Permeabilization]
        MOMP -->|Releases| CytoC[Cytochrome c]
        MOMP -->|Releases| Smac[Smac / DIABLO]
        CytoC -->|Binds in Cytosol| Apaf1[APAF-1 + dATP]
        Apaf1 -->|Forms Multimeric Complex| Apoptosome[Apoptosome]
        Apoptosome -->|Recruits & Cleaves| ProCasp9[Pro-caspase-9]
        ProCasp9 -->|Activates| Caspase9[Active Caspase-9<br>Initiator Caspase]
        Smac -->|Inhibits| IAP[IAPs<br>Inhibitors of Apoptosis Proteins]
        IAP -.->|Normally Blocks| Caspase3
        IAP -.->|Normally Blocks| Caspase9
    end

    subgraph Extrinsic_Death_Receptor_Pathway ["Extrinsic (Death Receptor) Pathway"]
        FasL[FasL / CD95L] -->|Binds to| Fas[Fas / CD95 Receptor]
        TNFA[TNF-alpha] -->|Binds to| TNFR[TNFR1 Receptor]
        Fas -->|Trimerization of Death Domains| DISC[DISC Assembly]
        TNFR -->|Trimerization of Death Domains| DISC
        DISC -->|Recruits| FADD[FADD<br>Adapter Protein]
        FLIP[FLIP Protein] -.->|Inhibits| FADD
        FADD -->|Recruits & Cleaves| ProCasp8[Pro-caspase-8 / 10]
        ProCasp8 -->|Activates| Caspase8[Active Caspase-8 / 10<br>Initiator Caspase]
    end

    %% Crosstalk
    Caspase8 -->|Cleaves| BID[BID to tBID]
    BID -->|Translocates & Activates| Effectors

    %% Convergence
    Caspase9 -->|Cleaves & Activates| ProCasp3[Pro-caspase-3 / 6 / 7]
    Caspase8 -->|Cleaves & Activates| ProCasp3

    subgraph Execution_Phase ["Execution Phase"]
        ProCasp3 -->|Active| Caspase3[Executioner Caspases<br>Caspase-3, 6, 7]
        Caspase3 -->|Cleaves| Cytoskeleton[Cytoskeletal & Nuclear Matrix Proteins]
        Caspase3 -->|Inactivates ICAD| DNase[Activates CAD / Endonuclease]
        DNase -->|Cleaves DNA| DNAFrag[DNA Fragmentation<br>Step-ladder Pattern]
    end

    subgraph Termination_and_Phagocytosis ["Termination & Apoptosis"]
        Cytoskeleton & DNAFrag -->|Causes| Morph[Cell Shrinkage & Chromatin Condensation]
        Morph -->|Produces| Blebbing[Membrane Blebbing]
        Blebbing -->|Forms| ApoptoticBodies[Apoptotic Bodies]
        ApoptoticBodies -->|Expresses| Phosphatidylserine[Phosphatidylserine on Outer Leaflet<br>'Eat Me' Signal]
        ApoptoticBodies -->|Secretes| Thrombospondin[Thrombospondin & Soluble Factors]
        Phosphatidylserine & Thrombospondin -->|Recognized by| Macrophage[Macrophages / Phagocytes]
        Macrophage -->|Engulfment| Efferocytosis[Efferocytosis / Phagocytosis<br>No Inflammation]
    end

    %% Apply Classes for visual styling
    class CellStress,BH3,AntiApoptotic,Effectors,MOMP,CytoC,Smac,Apaf1,Apoptosome,ProCasp9,Caspase9,IAP intrinsic;
    class FasL,TNFA,Fas,TNFR,DISC,FADD,FLIP,ProCasp8,Caspase8 extrinsic;
    class ProCasp3,Caspase3,Cytoskeleton,DNase,DNAFrag execution;
    class Morph,Blebbing,ApoptoticBodies,Phosphatidylserine,Thrombospondin,Macrophage,Efferocytosis termination;
```
_DISC: Death inducing Signaling Complex; ICAD: Inhibitor of Caspase-Activated DNase_ 

### Necrosis versus Apoptosis
| Feature                      | Necrosis                                            | Apoptosis                                               |
| :--------------------------- | :-------------------------------------------------- | :------------------------------------------------------ |
| **Stimulus**                 | Always pathological (ischemia, toxins).             | Physiological or pathological.                          |
| **Cellular Distribution**    | Involves adjacent groups of cells.                  | Affects a single cell or small clusters of cells.       |
| **Cell Size**                | Cellular swelling (increases).                      | Cellular shrinkage (decreases).                         |
| **Plasma Membrane**          | Disrupted/damaged.                                  | Intact; altered structure (phosphatidylserine flip).    |
| **Inflammation**             | Present (frequent adjacent inflammation).           | Absent.                                                 |
| **Process Type**             | Passive, enzymatic digestion.                       | Active, energy-dependent genetic program.               |
| **DNA Cleavage**             | Diffuse, random degradation (smear pattern on gel). | Internucleosomal cleavage (step-ladder pattern on gel). |
| **Lab Markers**              | None specific.                                      | Annexin V, CD95.                                        |
| **Electrophoresis** #pgpath  | Smearing                                            | Laddering                                               |

### Other Pathways of Cell Death
1.  **Necroptosis (Programmed Necrosis):** 
    A hybrid form of cell death that is genetically programmed (like apoptosis) but morphologically resembles necrosis (cell swelling, membrane rupture, loss of ATP). It is **caspase-independent** and is mediated by Receptor-interacting protein kinases (RIP1 and RIP3). Examples include cell death in the mammalian growth plate, acute steatohepatitis, and certain neurodegenerative disorders.
2.  **Pyroptosis:** 
    A highly inflammatory form of programmed cell death triggered by intracellular pathogens or fever. It involves the activation of the inflammasome, leading to the activation of Caspase 1, which cleaves the precursor forms of the pro-inflammatory cytokine Interleukin-1 (IL-1).
3.  **Ferroptosis:** 
    An iron-dependent form of cell death characterized by the accumulation of toxic lipid reactive oxygen species. It occurs when the cell's glutathione-dependent antioxidant defenses fail, leading to massive lipid peroxidation and loss of membrane permeability. It plays a role in cancers and neurodegenerative diseases.
4.  **Autolysis:** 
    Self-digestion or destruction of the cell by its own hydrolytic enzymes released from [[lysosomes]]. This term is generally reserved to describe postmortem changes in tissues (e.g., rapid autolysis in the pancreas or gastric mucosa).

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
