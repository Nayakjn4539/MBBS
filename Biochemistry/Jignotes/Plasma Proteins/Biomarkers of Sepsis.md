---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 618
---

# Biomarkers of Sepsis

In the clinical evaluation of systemic infections and sepsis, several plasma proteins act as crucial biomarkers to detect the severity of disease, differentiate between bacterial and viral etiologies, and monitor the patient's response to therapy. 

#### 1. Procalcitonin (PCT)
Procalcitonin is currently one of the most vital markers for diagnosing and managing sepsis in the intensive care unit. 
*   **Structure:** It is a 116-amino-acid protein that functions as the precursor to the hormone [[calcitonin]]. 
*   **Normal Levels:** In healthy individuals, the plasma level of PCT is extremely low, usually below 0.1 ng/mL. 
*   **Clinical Significance:** 
    *   PCT levels rise significantly in correlation with the severity of sepsis. 
    *   It is markedly elevated during acute bacterial infections but does **not** rise significantly during viral infections. This makes it an excellent diagnostic tool for differentiating bacterial sepsis from viral illnesses.

#### 2. C-Reactive Protein (CRP)
[[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] is a classic acute phase protein that serves as a highly sensitive, though less specific, indicator of [[inflammation]] and tissue injury.
*   **Origin and Structure:** It is a beta-globulin with a molecular weight of 115–140 kD, synthesized primarily in the liver. It was named because it reacts with the C-polysaccharide of the capsule of Streptococcus Pneumoniae.
*   **Normal Levels:** The normal concentration in the blood is typically < 1 mg/dL. 
*   **Clinical Significance:**
    *   During an acute phase reaction driven by [[Cytokines|cytokines]] (such as Interleukin 1), CRP levels can increase by 50 to 1000-fold. 
    *   It functions biologically by stimulating complement activity and enhancing macrophage phagocytosis. 
    *   While it rises rapidly in sepsis, it also elevates in non-infectious inflammatory states, collagen disorders, and malignancy.

#### 3. High Mobility Group Box Protein 1 (HMGB1)
High Mobility Group Box Protein (HMGB1), originally known as amphoterin, is an emerging marker involved in the late phases of sepsis.
*   **Function:** It is a chromatin-associated nuclear protein consisting of 219 amino acids that plays a role in [[transcription]] and [[DNA recombination]]. 
*   **Clinical Significance:** Once released into the extracellular space, it binds to receptors for advanced glycation end products (R-AGE). It acts as a potent pro-inflammatory mediator and plays a critical role in the pathogenesis of sepsis, as well as [[cardiovascular diseases]].

#### 4. Serum Amyloid A (SAA)
Serum Amyloid A proteins are another group of major acute-phase proteins.
*   **Function:** They are a family of [[apolipoproteins]] that associate with [[High Density Lipoprotein|high-density lipoprotein]] (HDL) in the plasma. 
*   **Clinical Significance:** Secreted heavily during the acute phase of inflammation, SAA recruits immune cells to the site of infection or injury and induces enzymes that degrade the [[Pathogenesis of Atherosclerosis|extracellular matrix]]. 

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of biomarker elevation during the onset of bacterial sepsis, highlighting the rapid early rise of Procalcitonin followed by C-Reactive Protein and the late-phase release of HMGB1

### Comparison of Primary Sepsis Biomarkers

| Feature | Procalcitonin (PCT) | C-Reactive Protein (CRP) |
| :--- | :--- | :--- |
| **Primary Source** | Ubiquitous (neuroendocrine cells, lungs, intestine during sepsis) | Liver |
| **Normal Serum Level** | < 0.1 ng/mL | < 1 mg/dL |
| **Response to Infection** | Highly specific to acute bacterial infections | Rises in bacterial, viral, fungal infections, and non-infectious inflammation |
| **Main Biological Role** | Precursor to calcitonin | Stimulates complement activity and [[Phagocytosis\|phagocytosis]] |

### Mnemonic
To easily remember the major plasma biomarkers associated with Sepsis:
**"C-P-R Saves Humans"**
*   **C** = C-Reactive Protein (CRP)
*   **P** = Procalcitonin (PCT)
*   **R** = **R**eactants (Acute-phase like Serum Amyloid A)
*   **S** = Serum Amyloid A (SAA)
*   **H** = High Mobility Group Box Protein (HMGB1)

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
