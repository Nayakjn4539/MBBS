---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 661
---

# Gall Bladder Carcinoma

### Epidemology and Risk Factors

Gallbladder carcinoma is the most common malignancy of the biliary tract, frequently presenting late in its clinical course. 

*   **Age of Onset:** The average age of presentation is 65 years.
*   **Gallstones:** It is strongly associated with [[cholelithiasis]] (gallstones) in up to 90% of cases. 
*   **Porcelain Gallbladder:** The presence of a porcelain gallbladder (extensive mural calcification) is a well-known high-risk condition.
*   **Biliary Tract Surgery:** Patients who have undergone previous surgery on the biliary tract have a higher incidence of subsequent gallbladder cancer.
*   **Inflammatory Bowel Disease (IBD):** Patients suffering from [[ulcerative colitis]] and [[Crohn's disease]] have a higher incidence of developing this malignancy.

> **Mnemonic for Risk Factors of Gallbladder Carcinoma:**
> **"4 P's of Gallbladder Cancer"**
> *   **P**ebbles (Gallstones/Cholelithiasis)
> *   **P**orcelain gallbladder
> *   **P**revious biliary surgery
> *   **P**rolonged IBD (Ulcerative colitis & Crohn's disease)

---

### Pathological Features (Morphology)

The tumour most commonly originates in the fundus of the gallbladder, followed next in frequency by the neck.

> [!warning] Diagram Alert
> A gross anatomical drawing of the gallbladder highlighting the fundus and neck regions with exophytic and infiltrating tumor growth patterns

#### Gross Pathology
Macroscopically, gallbladder carcinoma presents in two main growth patterns:

| Growth Pattern | Gross Characteristics |
| :--- | :--- |
| **Infiltrating Type** | The most common type; it appears as an irregular area of diffuse thickening and induration of the gallbladder wall. It may exhibit deep ulceration causing direct invasion into the liver bed and surrounding tissues. Cut sections show a firm scirrhous growth. |
| **Fungating (Exophytic) Type** | Grows as an irregular, friable, papillary, or cauliflower-like growth projecting directly into the gallbladder lumen and invading the wall. |

#### Microscopic Pathology (Histology)
Histologically, the tumours are classified into the following patterns:
*   **[[Adenocarcinoma]] (90%):** Can be papillary or infiltrative, and ranges from well-differentiated to poorly-differentiated. Most of these are non-mucin secreting, though some present as colloid carcinomas characterized by prominent mucus pools.
*   **[[Squamous Cell Carcinoma]] (5-10%):** Arises from squamous metaplastic epithelium that develops secondary to [[chronic cholecystitis]] and cholelithiasis.
*   **Adenosquamous Carcinoma:** Displays a combination of both squamous and glandular malignant patterns.

---

### Clinical Features

Because the tumour is slow-growing, it remains largely asymptomatic until late in the disease course. 
*   **Incidental Finding:** It is frequently discovered incidentally when the gallbladder is surgically removed for presumed cholelithiasis.
*   **Late Symptoms:** When symptomatic, patients present with [[Chronic abdominal pain|abdominal pain]], [[jaundice]], anorexia, nausea, vomiting, and pronounced weight loss. 
*   **Physical Examination:** A noticeable palpable abdominal mass may be present.

### Diagnosis and Spread

*   **Imaging:** Preoperative diagnosis heavily relies on identifying abnormalities, such as focal or diffuse thickening in the gallbladder wall, via imaging studies.
*   **Direct Extension:** The neoplasm frequently causes direct invasion of the liver and other adjacent organs early in its progression.
*   **Metastasis:** It spreads to regional lymph nodes and can disseminate to distant sites including the [[Anantomical development of lungs|lungs]], peritoneum, and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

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
