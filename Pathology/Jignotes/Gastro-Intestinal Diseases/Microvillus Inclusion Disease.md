---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 594
---

# Microvillus Inclusion Disease

**Microvillus inclusion disease** (also known as **Davidson disease**) is a rare, severe congenital disorder of the intestinal epithelium that primarily affects neonates and infants. It is characterized by an intrinsic defect in the [[Absorption of Carbohydrates|enterocytes]], leading to profound malabsorption and severe, life-threatening diarrhea.

#### Genetics and Pathogenesis
The disease is driven by genetic mutations that disrupt the normal cellular machinery responsible for transporting proteins and nutrients to the cell surface.

*   **Inheritance Pattern:** Autosomal recessive inheritance
*   **Genetic Mutation:** Mutation in the **MYO5B gene**
*   **Molecular Defect:** The MYO5B gene encodes a protein essential for normal **vesicular transport**. A defect in this protein halts the proper trafficking of vesicles to the apical membrane of the enterocytes.
*   **Functional Consequence:** The failure of vesicular transport directly impairs **ion absorption** and **water absorption** across the [[intestinal mucosa]].

#### Clinical Presentation
Because of the profound transport defect at the luminal surface of the gut, the patient typically presents very early in life.
*   **Classic Symptom:** Severe, intractable, watery **[[Epidemiology & control of acute diarrheal disease|diarrhea]]** presenting shortly after birth.
*   **Consequences:** Rapid onset of severe dehydration, metabolic acidosis, and failure to thrive.

#### Histopathology and Diagnostic Markers
Diagnosis relies heavily on highly specific microscopic findings and immunohistochemical markers that highlight the abnormal apical surface of the intestinal lining.

**Immunohistochemical Markers**
To identify the abnormal brush border and inclusions, specific stains are utilized:
*   **Villin** (highlights the misplaced microvilli)
*   **CD10**

**Microscopic Features**
| Microscopy Type | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy** | May show varying degrees of villous atrophy. Apical cytoplasm of the enterocytes reveals tiny **eosinophilic inclusions**. |
| **Electron microscopy** | The definitive diagnostic modality. Demonstrates an intracytoplasmic **inclusion with microvilli** located at the apex of the [[Absorption of Carbohydrates\|enterocyte]]. The normal surface microvilli are usually sparse or completely absent. |

> [!warning] Diagram Alert
> electron microscopy of an enterocyte showing apical intracytoplasmic vacuoles lined by microvilli alongside a depleted apical brush border

#### Mnemonic for Microvillus Inclusion Disease
To remember the key features, use the mnemonic **DAVID**:

*   **D** – **Diarrhea** (Severe, watery, neonatal onset)
*   **A** – **Autosomal recessive inheritance**
*   **V** – **Vesicular transport** defect / **Villin** marker positive
*   **I** – **Inclusion with microvilli** (apical eosinophilic inclusions)
*   **D** – **Davidson disease** (Alternate name)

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
