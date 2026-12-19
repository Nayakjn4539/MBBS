---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 514
---

# H. Pylori ulcer

### [[Helicobacter pylori]] and [[Peptic Ulcer Disease]]

Helicobacter pylori is a major bacterial pathogen responsible for causing acute and chronic infections of the gastric mucosa, most notably [[duodenal ulcers]], gastric ulcers, and gastric malignancies. 

#### Morphology and General Characteristics
*   **Gram-Stain:** Gram-negative, curved, spiral, or seagull-shaped bacillus.
*   **Motility:** Highly motile with a rapid, corkscrew motion facilitated by multiple unipolar [[flagella]].
*   **Oxygen Requirement:** Microaerophilic (requires 5% to 10% O₂, and 85% nitrogen).
*   **Biochemical Profile:** Catalase-positive, oxidase-positive, and strongly urease-positive.

> [!warning] Diagram Alert
> diagram showing the structure of helicobacter pylori including its curved shape and unipolar flagella

#### Pathogenesis and Virulence Factors
Helicobacter pylori is generally noninvasive but causes chronic inflammation by recruiting and activating inflammatory cells in the gastric epithelium. The organism survives the hostile, acidic environment of the stomach using specific adaptations:

*   **Urease Enzyme:** Produces abundant urease that catalyzes the hydrolysis of urea into ammonia and carbon dioxide. The ammonia buffers the gastric acid in the immediate vicinity of the bacterium, creating a neutral protective cloud. 
*   **Motility:** Allows the bacteria to swim rapidly through the viscous gastric mucus layer to reach the underlying epithelium.
*   **Adhesins:** Surface proteins (e.g., blood group antigen-binding adhesin) bind to host cell receptors such as the Lewis blood group antigen, anchoring the bacteria to the gastric mucosa.
*   **Vacuolating Cytotoxin (VacA):** Secreted toxin that induces the formation of large vacuoles in the cytoplasm of [[Simple diffusion|epithelial cells]], leading to cellular damage.
*   **Cytotoxin-associated Gene A (CagA):** A pathogenicity island encoding a type IV secretion system that acts like a molecular syringe. It injects effector molecules into the host cell, modulating the host's metabolism and cytoskeleton, and significantly increasing the risk of peptic ulcer and [[gastric cancer]].

#### Clinical Manifestations
Transmission is believed to occur via the fecal-oral or oral-oral route (person-to-person). Untreated infections can be lifelong.

1.  **[[Acute Gastritis]]:** Initial infection causes superficial inflammation of the stomach lining (most commonly the gastric antrum), sometimes presenting with transient diarrhea.
2.  **Peptic Ulcer Disease:** *H. pylori* is associated with >95% of duodenal ulcers and ~60-80% of gastric ulcers.
    *   *[[Duodenal Ulcer]]:* Induced inflammation inhibits somatostatin-producing D cells, leading to increased [[gastrin]] release and meal-stimulated acid secretion. Pain typically occurs *after* a meal.
    *   *Gastric Ulcer:* Paradoxically associated with hypochlorhydria despite increased gastrin. Pain typically occurs on an *empty stomach*.
3.  **Malignancies:** Chronic infection acts as a major risk factor for [[gastric adenocarcinoma]] and non-Hodgkin's gastric lymphoma (specifically Mucosa-Associated Lymphoid Tissue lymphoma or MALToma).

| Feature | Duodenal Ulcer | Gastric Ulcer |
| :--- | :--- | :--- |
| **Pathogenesis** | Hypersecretion of acid due to elevated gastrin | Hyposecretion of acid, direct mucosal damage |
| **Pain Timing** | Classically occurs *following a meal* | Classically occurs *on an empty stomach* |
| **H. pylori association** | > 95% of cases | 60% - 80% of cases |

*(Note: *H. pylori* colonization has an inverse relationship with [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) and [[Barrett's esophagus]]).*

#### Laboratory Diagnosis
Diagnostic modalities are broadly divided into invasive (requiring endoscopy) and noninvasive tests.

**Noninvasive Tests**
*   **Urea Breath Test:** The patient ingests radioactively labeled ¹³C or ¹⁴C-urea. If *H. pylori* is present, its urease splits the urea, and the labeled CO₂ is exhaled and measured. It is the most consistent, accurate test and is highly useful for confirming eradication after treatment.
*   **Stool Antigen Assay (Coproantigen):** Detects bacterial antigens in feces. Excellent for initial screening and monitoring treatment response.
*   **Serology (ELISA):** Detects IgG antibodies. Useful for seroepidemiological studies and screening, but *cannot* differentiate between a past (cured) infection and an active infection.

**Invasive Tests (Endoscopy-Guided Biopsy)**
*   **Biopsy Urease Test (Rapid Urease Test):** A biopsy sample is placed in a broth containing urea and a pH indicator. Ammonia production raises the pH, causing a rapid color change. Highly sensitive and quick.
*   **Histopathology:** Tissue sections are stained to visualize the bacteria directly. The Warthin-Starry silver stain or Giemsa stain are often used to view the black/dark curved rods on the mucosa.
*   **Culture:** Difficult and lacks sensitivity but is 100% specific. Uses enriched media like Skirrow's media or Chocolate agar incubated under microaerophilic conditions. Essential for antimicrobial susceptibility testing if second-line therapy fails.

> [!warning] Diagram Alert
> flowchart showing the sequence of diagnostic testing starting from noninvasive tests, followed by endoscopy and biopsy if required

#### Treatment and Management
Treatment aims to eradicate the organism, heal the ulcer, and prevent the progression to gastric carcinoma. Monotherapy leads to rapid resistance, so a multi-drug regimen is mandatory. 

> **Mnemonic for First-Line Triple Therapy: "CAP"**
> *   **C**larithromycin
> *   **A**moxicillin (or Metronidazole if allergic)
> *   **P**roton Pump Inhibitor (PPI)

**1. First-Line Triple Drug Therapy (7-14 days):**
*   Proton pump inhibitor (e.g., [[Omeprazole]]) + [[Clarithromycin]] + [[Amoxicillin]] (or [[Metronidazole]]).
*   A Urea breath test is performed after a 1-month gap to confirm eradication.

> **Mnemonic for Second-Line Quadruple Therapy: "Please Make Tummy Better"**
> *   **P**PI
> *   **M**etronidazole
> *   **T**etracycline
> *   **B**ismuth subsalicylate

**2. Second-Line Quadruple Therapy (14 days):**
*   Utilized if first-line therapy fails (confirmed by a positive urea breath test).
*   Proton pump inhibitor + [[Bismuth subsalicylate]] + Metronidazole + [[Antibacterials that Cause misreading of m-RNA|Tetracycline]].
*   If quadruple therapy also fails, an endoscopy-guided biopsy culture is taken to determine antimicrobial susceptibility and tailor treatment.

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
