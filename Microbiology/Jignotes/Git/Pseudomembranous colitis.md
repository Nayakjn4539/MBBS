---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 515
---

### Pseudomembranous Colitis

#### Etiology and Morphology
*   **Causative Agent:** [[Clostridium difficile]] (also known as C. difficile).
*   **Gram Stain Morphology:** Long, slender Gram-positive bacillus.
*   **Spores:** Possesses oval, terminal or subterminal endospores that are highly resistant to environmental stressors. 
*   **Oxygen Requirement:** Strict anaerobe.
*   **Habitat:** Frequently found as a commensal in the human intestine and widely distributed in the hospital environment.

#### Pathogenesis and Risk Factors
*   **Antibiotic-Associated Alteration:** Prolonged administration of broad-spectrum antibiotics suppresses the normal colonic flora. This depletion of harmless competitors allows the resistant Clostridium difficile to overgrow.
*   **Key Triggering Antibiotics:** [[Clindamycin]], Cephalosporins, [[Ampicillin]], and [[Fluroquinolones|Fluoroquinolones]].
*   **Toxin Production:** Once established, the bacteria transition into a pathogenic state and elaborate two distinct [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]]:
    1.  **Toxin A (Enterotoxin):** Primarily responsible for the clinical diarrhea. It disrupts mucosal barriers and causes massive fluid accumulation.
    2.  **Toxin B (Cytotoxin):** Highly potent toxin that causes distinct cytopathogenic effects in tissue cells, leading to severe cellular damage.
*   **Tissue Injury:** The combined action of these toxins leads to necrosis of the [[Simple diffusion|epithelial cells]]. The necrotic debris mixes with [[Coagulation Cascade)|fibrin]] and polymorphonuclear leukocytes (pus cells) to form a characteristic pseudomembrane on the colonic mucosa.

*Mnemonic for triggering antibiotics:*
**C**razy **A**ntibiotics **C**an **F**rustrate!
*   **C**lindamycin
*   **A**mpicillin
*   **C**ephalosporins
*   **F**luoroquinolones

> [!warning] Diagram Alert
> Flowchart showing the sequence from broad-spectrum antibiotic administration to normal flora depletion, C. difficile overgrowth, toxin release, and pseudomembrane formation in the colon

#### Clinical Features
*   **Incubation/Onset:** Typically occurs during or shortly after a course of antimicrobial therapy.
*   **Symptoms:**
    *   Watery, often explosive [[Epidemiology & control of acute diarrheal disease|diarrhea]] (classic antibiotic-associated diarrhea).
    *   Severe abdominal cramps and localized pain.
    *   [[Fever]] and leukocytosis.
*   **Complications:**
    *   Toxic megacolon
    *   Fulminant colitis
    *   Bowel perforation
    *   [[Paralytic ileus]]

#### Laboratory Diagnosis
The diagnosis of pseudomembranous colitis heavily relies on detecting the toxins or the toxigenic organism in the stool specimen, alongside direct visualization of the colon.

| Diagnostic Method | Target/Finding | Interpretation/Comments |
| :--- | :--- | :--- |
| **Tissue Culture Assay** | Cytotoxin (Toxin B) | Historically the **gold standard** for toxin detection; highly specific but time-consuming. |
| **[[Enzyme-Linked Immunosorbent Assay]] (ELISA)** | Toxin A and Toxin B | Rapid and highly useful; widely used to detect toxins directly in stool extracts. |
| **Antigen Detection (ELISA)** | Glutamate dehydrogenase (GDH) | Detects a common antigen found in all *C. difficile* strains; highly sensitive but less specific (must be confirmed with a toxin assay). |
| **Molecular Methods (PCR)** | Toxin B gene | Amplifies specific nucleic acid sequences; highly specific, sensitive, and rapidly replacing older assays. |
| **Bacterial Culture** | Isolation of Clostridium difficile | Uses selective media like **Cycloserine-cefoxitin-fructose agar (CCFA)**. Colonies appear yellow due to fructose fermentation. **Toxigenic culture** (culture + toxin assay) is the definitive gold standard for organism detection. |
| **[[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy\|Endoscopy]] / Colonoscopy** | Visualizing pseudomembranes | Highly specific; directly observes the raised, yellowish-white plaques forming the pseudomembrane on the mucosa. |
| **Histopathology** | Biopsied colonic mucosa | H&E stain shows the colonic pseudomembrane composed of necrotic cells, inflammatory exudates, and fibrin. |

> [!warning] Diagram Alert
> Endoscopic view of the large intestine showing yellowish-white, raised pseudomembranous plaques on the erythematous mucosa

#### Treatment and Management
Management prioritizes the immediate cessation of the offending agent and initiating specific antimicrobial therapy targeting the overgrowth. Anti-motility agents must be strictly avoided as they can retain the toxins in the bowel and precipitate toxic megacolon.

| Disease Severity / Clinical Scenario | Recommended Management |
| :--- | :--- |
| **General / Initial Step** | Discontinue the predisposing antibiotic; initiate aggressive fluid replacement and electrolyte replacement. |
| **Initial / Mild to Moderate Episodes** | Oral Fidaxomicin or Oral [[Metronidazole]]. |
| **Recurrent / Severe Episodes** | Oral [[Vancomycin]] or Oral Fidaxomicin. |
| **Fulminant Cases** | High-dose Oral Vancomycin combined with Intravenous Metronidazole. |

#### Prevention and Control
*   **Antibiotic Stewardship:** Restricting the prolonged or inappropriate use of broad-spectrum antibiotics, especially clindamycin and cephalosporins.
*   **Infection Control:** Strict isolation of infected patients and adherence to contact precautions.
*   **Hand Hygiene:** Washing hands rigorously with soap and water is mandatory; alcohol-based hand rubs are completely ineffective against clostridial endospores.
*   **Environmental Disinfection:** Utilizing specific sporicidal agents (e.g., 1% sodium hypochlorite) for cleaning hospital environments, as vegetative cells and spores readily contaminate fomites. (Note: No vaccine is currently available).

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
