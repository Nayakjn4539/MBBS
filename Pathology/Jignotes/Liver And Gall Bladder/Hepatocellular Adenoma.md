---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 654
---

# Hepatocellular Adenoma

Hepatocellular adenoma (also known as liver cell adenoma) is a rare, benign tumor of the liver. While generally considered a true benign neoplasm, some authorities debate whether these lesions represent a hamartoma rather than a true neoplasm.

### Epidemiology and Etiology
*   **Demographics:** It occurs most frequently in women of child-bearing age.
*   **Etiology:** The development of this tumor is strongly related to the use of [[oral contraceptives]].

> [!warning] Diagram Alert
> Gross and microscopic features of Hepatocellular Adenoma showing a well-circumscribed mass and sheets of hepatocytes lacking portal tracts

### Gross Morphology
The macroscopic appearance of a hepatocellular adenoma is distinct and typically presents with the following features:
*   **Number:** Usually occurs as a solitary mass, though multiple tumors are seen in about 10% of cases.
*   **Capsule:** The tumor is partly or completely encapsulated.
*   **Color:** It is generally slightly lighter in color compared to the adjacent normal liver parenchyma, or it may be bile-stained.
*   **Size:** Highly variable, ranging from a few centimeters up to a massive 30 cm in diameter.
*   **Cut Section:** Frequently exhibits varying degrees of [[infarction]] and [[haemorrhage]].

### Microscopic Features
Histological examination is crucial for differentiating this benign lesion from normal liver tissue and malignant tumors like [[hepatocellular carcinoma]]. 
*   **Cellular Arrangement:** The tumor is composed of sheets and cords of [[Bilirubin Metabolism|hepatocytes]].
*   **Cytology:** The hepatocytes may look essentially normal or show slight variations in size and shape. *Crucially, there are no mitoses present*.
*   **Cytoplasm:** Tumor cells typically contain a greater amount of [[glycogen]] than surrounding normal liver cells and may sometimes exhibit fatty change.
*   **Missing Structures (Key Diagnostic Clue):** The tumor mass completely lacks normal portal tracts and bile ducts.
*   **Biliary Features:** Bile canaliculi containing bile-plugs may be present.
*   **Vascularity:** The stroma contains numerous [[blood vessels]].

### Complications
Despite being a benign tumor, a hepatocellular adenoma can present as a medical emergency. 
*   **Thrombosis and Infarction:** The numerous blood vessels within the tumor are prone to [[thrombosis]], which leads to localized infarction of the tumor tissue.
*   **Rupture:** Infarction and necrosis can lead to tumor rupture, resulting in a sudden, life-threatening intraperitoneal haemorrhage.

### Summary Table

| Feature | Characteristics |
| :--- | :--- |
| **Epidemiology** | Women of child-bearing age |
| **Key Risk Factor** | Oral contraceptives |
| **Gross Appearance** | Solitary (90%), encapsulated, pale/bile-stained, prone to hemorrhage |
| **Microscopy** | Sheets of hepatocytes, abundant glycogen, *no mitoses*, *lacks* portal tracts and bile ducts |
| **Major Complication** | Tumor rupture causing intraperitoneal haemorrhage |

### Mnemonic for Hepatocellular Adenoma
To easily remember the key features for exams, use the mnemonic **ADENOMA**:
*   **A**bsent portal tracts and bile ducts
*   **D**rugs (strongly associated with oral contraceptives)
*   **E**ncapsulated (partially or completely)
*   **N**o mitoses
*   **O**ozing/Rupture (high risk of intraperitoneal haemorrhage)
*   **M**ultiple in 10% of cases
*   **A**bundant glycogen and blood vessels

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
