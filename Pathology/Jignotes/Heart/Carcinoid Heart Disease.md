---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 424
---
# Carcinoid Heart Disease

**Definition and Overview**
Carcinoid heart disease refers to the specific cardiac manifestations occurring in approximately one-half of patients who develop [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]]. It is characterized by plaque-like fibrous thickenings predominantly affecting the endocardium and valves of the right side of the heart. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of carcinoid heart disease starting from a gastrointestinal carcinoid tumor to hepatic metastasis, release of serotonin into the systemic circulation, and subsequent right heart valve damage

**Etiology and Pathogenesis**
The pathogenesis revolves around the release of bioactive compounds by [[Neuroendocrine Neoplasms#Carcinoid Tumors|carcinoid tumors]] into the systemic circulation. 

*   **Key Mediators:** The carcinoid tumors elaborate multiple vasoactive and fibrogenic substances, most notably:
    *   [[Serotonin]] (5-hydroxytryptamine)
    *   [[Bradykinin]]
    *   [[Histamine]]
    *   Kallikrein
    *   [[Prostaglandins]]
    *   Tachykinins

*   **The Role of Hepatic Metastasis:** In normal physiology, the liver catabolizes these circulating mediators. Therefore, cardiac lesions typically do not manifest until there is a massive hepatic metastatic burden. Once [[metastasis]] to the liver occurs, serotonin and other mediators are released directly into the hepatic vein, bypassing liver metabolism and entering the systemic circulation via hepato-systemic shunts.

*   **Right Heart Predominance:** The endocardium and cardiac valves of the right heart are preferentially affected because they are the very first cardiac tissues bathed by the high concentration of mediators arriving from the gastrointestinal carcinoid tumors and liver. 

*   **Left Heart Sparing:** The left side of the heart is afforded natural protection because the pulmonary vascular bed (the [[Anantomical development of lungs|lungs]]) degrades and inactivates serotonin and other mediators before they can reach the left-sided chambers. 

*   **Exceptions for Left Heart Involvement:** Left heart carcinoid lesions can occasionally occur under specific conditions:
    *   The presence of a right-to-left shunt, such as an atrial septal defect (ASD) or [[patent foramen ovale]] (PFO), which allows blood to bypass the lungs.
    *   The presence of a primary pulmonary carcinoid tumor, which releases mediators directly into the left heart.

**Clinical Features**
Patients typically present with the classic features of carcinoid syndrome alongside signs of right-sided heart dysfunction. The systemic syndrome includes:
*   Flushing
*   [[Acute Diarrhoeal Diseases|Diarrhea]]
*   Dermatitis
*   Bronchoconstriction

**Morphologic Features**
*   **Gross & Microscopic:** The hallmark lesions are characteristically located on the valves and endocardium of the right side of the heart. 
*   They present as firm, plaque-like thickenings that can lead to significant valvular dysfunction, typically resulting in tricuspid regurgitation and pulmonary stenosis (though exact functional sequelae depend on the extent of fibrotic deposition).

---
**Mnemonics**

To remember the key features and pathophysiology of Carcinoid Heart Disease, use the mnemonic **"RIGHT"**:
*   **R**ight-sided heart valves are predominantly affected
*   **I**ntestinal origin (most common site of the primary carcinoid tumor)
*   **G**oes to Liver (Requires hepatic metastases to bypass hepatic degradation)
*   **H**ydroxytryptamine (5-HT / Serotonin) is the primary mediator
*   **T**hickening of the endocardium 

To remember the systemic features of Carcinoid Syndrome, use the mnemonic **"FDR"**:
*   **F**lushing
*   **D**iarrhea / **D**ermatitis
*   **R**espiratory wheezing (bronchoconstriction) / **R**ight-sided heart lesions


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
