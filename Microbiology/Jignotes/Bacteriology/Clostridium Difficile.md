---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 136
---
# Clostridium Difficile

#### General Characteristics and Morphology
*   **Morphology**: It is a long, slender, Gram-positive bacillus.
*   **Spores**: Forms oval and terminal spores, giving it a characteristic **"tennis racket" morphology**. 
*   **Oxygen Requirement**: Obligate anaerobe.
*   **Motility**: Motile.
*   **Staining**: Has a tendency to lose its Gram reaction over time, appearing Gram-variable or Gram-negative in older cultures.

> [!warning] Diagram Alert
> Schematic drawing of Clostridium difficile showing a slender bacillus with a distinct terminal, oval spore creating a "tennis racket" appearance

#### Pathogenesis and Virulence Factors
Clostridium difficile is a minor component of the normal colonic flora. Infection almost exclusively occurs when the normal flora is disrupted.

*   **Toxin A (TcdA)**: An [[Clostridium Perfringens#Enterotoxin|enterotoxin]] that causes excessive fluid secretion, stimulates an intense [[Termination of Acute Inflammatory Response|inflammatory response]], and produces a cytopathic effect.
*   **Toxin B (TcdB)**: A highly potent cytotoxin that disrupts protein synthesis and causes disorganization of the cellular [[cytoskeleton]].
*   **Mechanism of Action**: Both toxins act as glucosyltransferases. They glucosylate and inactivate Rho-family GTP-binding proteins (such as Rho, Rac, and Cdc42). This leads to the [[apoptosis]] of colonic epithelial cells and extensive mucosal damage.

#### Risk Factors
Prolonged use of broad-spectrum antibiotics suppresses the predominant indigenous flora, allowing Clostridium difficile to proliferate and secrete its toxins. 

*Mnemonic to remember the most common culprit antibiotics*: **ACC** 
*   **A**mpicillin / **A**moxicillin
*   **C**ephalosporins
*   **C**lindamycin

#### Clinical Manifestations
It is the leading cause of hospital-acquired diarrhea.
*   **[[Pseudomembranous colitis]]**: A unique colonic disease characterized by the formation of false membranes over the intestinal mucosa (also known as antibiotic-associated colitis).
*   **Antibiotic-associated diarrhea**: Can range from mild, self-limiting diarrhea to severe, debilitating disease.
*   **Complications**: Severe cases can progress to toxic megacolon and bowel perforation.

#### Laboratory Diagnosis
Definitive diagnosis requires confirming the presence of the organism and its toxigenic capability.

| Diagnostic Method | Test Details & Interpretation |
| :--- | :--- |
| **Stool Microscopy** | Direct microscopy is not definitive; routine stool cultures show the absence of other typical enteric pathogens. |
| **Tissue Culture Cytotoxin Assay** | The **gold standard** for detecting Toxin B in the stool, though time-consuming. |
| **Enzyme Immunoassay (EIA / ELISA)** | Rapid detection of Toxin A and Toxin B in stool. Lower sensitivity compared to tissue culture. |
| **[[Streptococcus pyogenes#Antigen Detection\|Antigen Detection]]** | Detects the common glutamate dehydrogenase (GDH) antigen in stool. Highly sensitive but less specific because it cannot differentiate between toxigenic and non-toxigenic strains. |
| **[[Newer Diagnostic Methods of Parasites#Molecular Methods\|Molecular Methods]] (PCR)** | Amplifies and detects the *C. difficile* toxin B gene (tcdB) in stool. Highly sensitive and specific; widely used as the diagnostic assay of choice. |
| **Bacterial Culture** | Plating on Cycloserine-cefoxitin-fructose agar (CCFA). It is a selective medium where *C. difficile* produces characteristic yellow colonies due to fructose fermentation. |
| **Toxigenic Culture** | Combines stool culture with subsequent toxin detection. Considered a definitive gold standard. |
| **Colonoscopy** | Direct visualization of colonic pseudomembranes provides a 100% specific diagnosis, though overall sensitivity is lower than molecular tests. |
| **Histopathology** | Hematoxylin and eosin stain of a colonic biopsy shows the characteristic pseudomembrane. |

#### Treatment and Management
The first step in management is the prompt discontinuation of the predisposing antibiotic and initiating fluid and electrolyte replacement.

*   **Initial / Mild-to-Moderate Episodes**: Oral [[metronidazole]] (e.g., 500 mg thrice a day for 10-14 days) or oral fidaxomicin is the drug of choice.
*   **Recurrent / Severe Episodes**: Oral [[vancomycin]] (e.g., 500 mg four times a day for 10-14 days) is preferred over metronidazole.
*   **Fulminant Cases**: A combination of oral vancomycin and intravenous metronidazole is indicated.
*   **Refractory Cases**: Reconstitution of the normal colonic flora via fecal microbiota transplantation or the use of [[probiotics]] aids in preventing relapse. Avoid anti-motility agents as they can worsen the disease by retaining toxins in the bowel.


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
