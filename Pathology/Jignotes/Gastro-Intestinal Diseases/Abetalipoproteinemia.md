---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 595
---

# Abetalipoproteinemia

#### Classification and Pathogenesis
*   Abetalipoproteinemia is a rare disorder that primarily manifests in the gastrointestinal system as a cause of **secondary malabsorption**.
*   In the classification of malabsorption syndromes, it is specifically categorized under **impaired transport** mechanisms. 
*   Due to this impaired transport, the body is unable to properly assemble and transport lipid-laden lipoproteins from the intestinal mucosa into the lymphatic and systemic circulation, leading to severe nutritional deficiencies.

#### Hematological Manifestations
A hallmark diagnostic clue for abetalipoproteinemia is found during a [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]] examination, which provides a classic morphological finding:
*   **Acanthocytes (also known as Spur cells)**: The blood smear reveals abnormally shaped red blood cells characterized by irregular, **sharp, pointed projections**.
*   *Differential Diagnosis note:* While striking in abetalipoproteinemia, acanthocytes can also be classically seen in patients with severe [[Chronic Liver Disease|liver disease]].

> [!warning] Diagram Alert
> peripheral blood smear illustrating the sharp, pointed projections of acanthocytes (spur cells) juxtaposed against normal biconcave red blood cells

#### High-Yield Summary Table

| Clinical Feature | Pathological Description |
| :--- | :--- |
| **Disease Category** | Secondary malabsorption syndrome |
| **Core Defect** | Impaired transport of nutrients from the gut |
| **Key Peripheral Smear Finding** | Acanthocytes / Spur cells |
| **Red Cell Morphology** | Red blood cells exhibiting sharp, pointed surface projections |

#### Mnemonic
To easily recall the core exam-tested features of this disease, use the **A-A-T** mnemonic:
*   **A** – **Abetalipoproteinemia**
*   **A** – **Acanthocytes** (Spur cells with pointed projections)
*   **T** – **Transport** defect (leading to secondary malabsorption)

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
