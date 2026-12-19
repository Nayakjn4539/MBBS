---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 546
---

# Klebsiella Pneumonia

### Overview of *Klebsiella pneumoniae*
Klebsiella pneumoniae is a medically important Gram-negative bacillus belonging to the family Enterobacteriaceae. It is an opportunistic pathogen that is widely distributed in nature (soil and water) and also occurs as a commensal in the human intestinal tract. In the respiratory system, it is notorious for causing severe, destructive lung infections, particularly in individuals with weakened immune systems.

### Morphology and General Characteristics
*   **Gram Stain:** [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] (rods) that are short and plump (1–2 µm × 0.5–0.8 µm).
*   **Motility:** Non-motile.
*   **Spore Formation:** Non-sporing.
*   **Capsule:** Possesses a luxuriant, thick polysaccharide capsule which acts as a primary virulence factor by preventing [[Phagocytosis|phagocytosis]].
*   **Oxygen Requirement:** Facultative anaerobe.

### Risk Factors and Epidemiology
*Klebsiella pneumoniae* typically affects compromised hosts. It is a major cause of [[nosocomial infections]] (hospital-acquired infections), particularly in patients who are on ventilators, have indwelling catheters, or are receiving broad-spectrum antibiotics. 

**Mnemonic to remember high-risk groups for Klebsiella: A-B-C-D**
*   **A**lcoholism
*   **B**loodstream infections (often secondary to hospital interventions)
*   **C**hronic obstructive pulmonary disease (COPD)
*   **D**iabetes mellitus

### Pathogenesis and Clinical Manifestations
Once the organism gains access to the lower respiratory tract, the prominent polysaccharide capsule allows it to evade host immune defenses, leading to rapid bacterial multiplication and severe tissue damage.

*   **Necrotizing Lobar Pneumonia:** *K. pneumoniae* causes an acute, severe form of lobar pneumonia characterized by rapid necrosis (destruction) of the lung parenchyma. 
*   **Currant Jelly Sputum:** Patients typically present with a thick, mucoid, and bloody expectorant. The admixture of blood, necrosis, and copious sticky capsular material gives the sputum a characteristic currant jelly sputum or brick-red appearance.
*   **Abscess Formation:** The destructive nature of the infection frequently leads to pulmonary cavities and lung abscesses.
*   **Extrapulmonary Infections:** Aside from pneumonia, it is a significant cause of [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTI), [[Sepsis|septicemia]], neonatal meningitis, and surgical wound infections. 

### Laboratory Diagnosis

#### 1. Specimen Collection
Depending on the clinical presentation, appropriate specimens include sputum, tracheal aspirate, [[blood]], or [[cerebrospinal fluid]].

#### 2. Direct Microscopy
Gram staining of the sputum sample reveals numerous polymorphonuclear leukocytes (pus cells) alongside short, plump, Gram-negative bacilli surrounded by a clear halo, representing the unstained capsule.

> [!warning] Diagram Alert
> macroscopic view of pink mucoid colonies on macconkey agar and microscopic view of plump gram-negative rods with clear capsular halos

#### 3. Culture Characteristics
*Klebsiella pneumoniae* is non-fastidious and grows readily on standard and differential media at 37°C in 18–24 hours.
*   **MacConkey agar:** Produces large, dome-shaped, highly mucoid, and sticky pink colonies. The pink color indicates lactose fermentation, and the mucoid texture is due to the abundant capsular material.
*   **Blood agar:** Forms large, grayish-white, mucoid colonies.

#### 4. Biochemical Identification
*Klebsiella pneumoniae* is characterized by a specific pattern of biochemical reactions, critical for distinguishing it from other enteric Gram-negative rods like *E. coli*.

| Biochemical Test | Reaction / Result |
| :--- | :--- |
| **[[Biochemical Tests for bacterial Identification#Catalase Test\|Catalase test]]** | Positive |
| **[[Biochemical Tests for bacterial Identification#Oxidase Test\|Oxidase test]]** | Negative |
| **Lactose fermentation** | Positive (Lac+) |
| **[[Biochemical Tests for bacterial Identification#Indole Test\|Indole test]]** | Negative |
| **Methyl Red test** (MR) | Negative |
| **Voges-Proskauer test** (VP) | Positive |
| **[[Biochemical Tests for bacterial Identification#Citrate Utilization Test\|Citrate utilization test]]** | Positive |
| **[[Biochemical Tests for bacterial Identification#Urease Test\|Urease test]]** | Positive (urea is hydrolyzed) |
| **TSI agar test** | Acid slant / Acid butt (A/A), Gas positive, H2S negative |

*Note: The IMViC test pattern for K. pneumoniae is – – + +.*

### Treatment and Drug Resistance
Treatment of *Klebsiella* infections requires formal antimicrobial susceptibility testing because resistance is highly prevalent.

*   **Intrinsic Resistance:** Clinical isolates are naturally resistant to [[ampicillin]], [[amoxicillin]], and [[carbenicillin]] due to plasmid-mediated beta-lactamase production.
*   **Acquired Resistance:** Hospital strains frequently acquire resistance to multiple drug classes. Many strains are producers of extended-spectrum beta-lactamases (ESBL) and metallo-beta-lactamases (MBL), making them resistant to most beta-lactam antibiotics.
*   **Standard Therapy:** Depending on sensitivity reports, severe infections are often treated with third-generation cephalosporins (e.g., cefotaxime, ceftriaxone), [[Fluroquinolones|fluoroquinolones]] (e.g., [[ciprofloxacin]]), [[aminoglycosides]] (e.g., [[gentamicin]]), or carbapenems for ESBL-producing strains.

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
