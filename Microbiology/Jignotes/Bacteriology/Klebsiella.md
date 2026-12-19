---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 149
---

# Klebsiella

### Classification and Taxonomy
*   **Family**: Enterobacteriaceae
*   **Tribe**: Klebsielleae
*   **Species of Medical Importance**:
    *   *Klebsiella pneumoniae* (contains three subspecies: *pneumoniae*, *ozaenae*, and *rhinoscleromatis*).
    *   *Klebsiella oxytoca*.
    *   *[[Granuloma Inguinale|Klebsiella granulomatis]]* (previously named *Calymmatobacterium granulomatis*).

### Morphology
*   **Appearance**: Short, plump, and pleomorphic [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] (rods).
*   **Motility**: **Non-motile**.
*   **Spore Formation**: **Non-sporing**.
*   **Capsule**: Possess a luxurious, prominent polysaccharide capsule which acts as a major virulence factor. 

### Cultural Characteristics
*   **Oxygen Requirement**: Aerobic and facultative anaerobes.
*   **Temperature**: Grow well on ordinary media at an optimum temperature of 37°C.
*   **On MacConkey's agar**: Produce large, mucoid, pink-to-red colonies.
    *   *Pink Color*: Indicates the organism is a **lactose fermenter**.
    *   *Mucoid Nature*: Caused by the abundant capsular material secreted by the bacteria.

> [!warning] Diagram Alert
> Flowchart detailing the laboratory identification of Klebsiella species from clinical specimens, emphasizing the differentiation from other Enterobacteriaceae based on MacConkey agar colony morphology, motility, and IMViC test results.

### Biochemical Reactions
*   **Sugar Fermentation**: Ferments multiple sugars (glucose, lactose, sucrose, mannitol) producing both acid and gas.
*   **[[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]]**: Positive.
*   **[[Biochemical Tests for bacterial Identification#Oxidase Test|Oxidase test]]**: Negative.
*   **Nitrate reduction test**: Positive (reduces nitrates to nitrites).
*   **[[Biochemical Tests for bacterial Identification#Urease Test|Urease test]]**: Positive.
*   **IMViC test** profile:
    *   *Klebsiella pneumoniae* is **Indole negative**, **MR negative**, **VP positive**, and **Citrate positive**.
    *   *Note*: *Klebsiella oxytoca* differs by being **Indole positive**.

> **Mnemonic for IMViC of *K. pneumoniae*:**
> **I**s **M**R **V**ery **C**lear? **( - - + + )**
> (Indole **-**, MR **-**, VP **+**, Citrate **+**)

### Pathogenesis and Clinical Syndromes
*Klebsiella* species are widely distributed in nature. They occur as commensals in the human and animal intestines and as saprophytes in soil. *K. pneumoniae* is the second most populous member of the aerobic bacterial flora in the human intestine (next to *[[Escherichia coli]]*).

**1. Respiratory Tract Infections**
*   *Klebsiella pneumoniae* causes severe **necrotizing lobar pneumonia**.
*   It typically targets individuals with compromised immunity, specifically those with alcoholism, [[diabetes mellitus]], or chronic obstructive pulmonary disease (COPD).
*   The pneumonia is highly destructive and characteristically presents with thick, mucoid, **currant jelly-like sputum** or **brick red sputum**.
*   *Klebsiella ozaenae* causes **ozaena** (a form of atrophic rhinitis).
*   *Klebsiella rhinoscleromatis* causes **rhinoscleroma**.

**2. Nosocomial (Hospital-Acquired) Infections**
*   *K. pneumoniae* frequently colonizes the oropharynx of hospitalized patients.
*   It is a major opportunistic pathogen causing **[[nosocomial infections]]** of the lower respiratory tract, **[[Treatment of Urinary Tract Infections|urinary tract infections]]** (UTI), **wound infections**, and **[[Sepsis|septicemia]]**.

**3. Other Systemic & Intestinal Infections**
*   Causes **neonatal meningitis**.
*   Some strains isolated from diarrheal cases produce an **[[Clostridium Perfringens#Enterotoxin|enterotoxin]]** that is functionally similar to the heat-stable toxin (ST) of *E. coli*.

**4. Donovanosis (Granuloma Inguinale)**
*   Caused by *Klebsiella granulomatis*.
*   A **sexually transmitted disease** endemic in regions like Africa, India, South America, and Australia.
*   After a prolonged incubation period, it presents as subcutaneous nodules that break down into painless **granulomatous lesions**.
*   Diagnosis is marked by the presence of **Donovan bodies**, which are cyst-like macrophages filled with deeply stained, capsulated bacilli having a safety-pin (bipolar) appearance.

### Laboratory Diagnosis
*   **Specimen Collection**: Depends on the clinical presentation (e.g., sputum for pneumonia, mid-stream urine for UTI, pus for wound infections, blood for bacteremia).
*   **Direct Microscopy**: Gram staining reveals non-motile, capsulated Gram-negative bacilli. For Donovanosis, smears from lesion borders are examined for intracellular Donovan bodies.
*   **Culture Identification**: Characteristic large, pink, mucoid colonies on MacConkey's agar combined with a positive Urease test and a `- - + +` IMViC test profile confirms *K. pneumoniae*.
*   **Epidemiological Typing Methods**:
    *   **Bacteriocin typing** (utilizing klebocins/pneumocins produced by the strains).
    *   **Capsular serotyping**.
    *   **[[Klebsiella|Phage typing]]**.
    *   **Biotyping** and **Resistotyping**.

### Treatment and Antimicrobial Resistance
*   **Intrinsic Resistance**: Clinical isolates are frequently resistant to a wide range of beta-lactam antibiotics, including ampicillin, amoxicillin, and carbenicillin. This resistance is generally mediated by an **R plasmid**.
*   **Acquired Resistance**: Hospital strains frequently exhibit plasmid-mediated resistance to [[gentamicin]] and multiple cephalosporins.
*   **Therapeutic Options**: They are usually sensitive to third-generation cephalosporins, [[trimethoprim]], [[nitrofurantoin]], co-amoxiclav, and [[Fluroquinolones|fluoroquinolones]] (like ciprofloxacin). However, due to the high prevalence of multidrug resistance, **antimicrobial susceptibility testing** is always essential to guide appropriate therapy.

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
