---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 668
---

# Congenital Cysts of Pancreas

Congenital cystic disease of the pancreas represents a group of rare, non-neoplastic, developmental anomalies. These present as tumour-like masses of the [[exocrine pancreas]] and must be carefully distinguished from acquired pancreatic pseudocysts and true pancreatic tumours (such as serous cystadenoma and cystadenocarcinoma).

#### 1. Pathogenesis and Associations
Congenital cysts are primarily anomalous developmental defects of the pancreatic ducts. They rarely occur in isolation and are most frequently seen as part of systemic congenital or genetic disorders. 

*   **Systemic Congenital Cystic Disease:** These cysts are often accompanied by widespread cystic disease involving the liver and [[kidney]] (e.g., [[polycystic kidney disease]]). 
*   **Von Hippel-Lindau (VHL) Disease:** The pancreas is frequently involved in von Hippel-Lindau disease. Along with true epithelial cysts, patients also develop cavernous hemangiomas and vascular lesions in the pancreas, [[cerebellum]], brain stem, [[retina]], and liver.
*   *(Note: The explicit classification of isolated simple developmental cysts is from general pathology knowledge outside the provided sources; please independently verify if needed for your specific curriculum).*

> [!warning] Diagram Alert
> Flowchart depicting the embryological maldevelopment of pancreatic ducts leading to fluid accumulation and subsequent congenital cyst formation

#### 2. Cystic Fibrosis (Mucoviscidosis)
The most common and clinically significant cause of prominent cystic changes in the paediatric pancreas is [[cystic fibrosis]]. The pancreas is almost invariably involved in this genetic disorder.

**Pathophysiology:**
The primary defect leads to the secretion of abnormally viscid mucus. This thick mucus obstructs the acinar ducts, leading to downstream cystic dilation, glandular atrophy, and fibrotic replacement.

**Gross Morphology:**
*   **Shape:** The pancreatic lobules appear ovoid rather than their normal rhomboid shape.
*   **Parenchyma:** Extensive fatty replacement of the pancreatic tissue.
*   **Cysts:** Grossly visible cysts are scattered throughout the remaining parenchyma.

**Microscopic Features:**
*   **Architecture:** The basic lobular architecture of the pancreatic parenchyma is maintained.
*   **Stroma:** Marked increase in interlobular fibrosis.
*   **Acini:** The [[pancreatic acini]] are markedly atrophic.
*   **Ducts:** Many of the acinar ducts are cystically dilated and contain characteristic laminated, eosinophilic concretions.
*   **Islets:** The islet tissue ([[endocrine pancreas]]) is spared and generally remains intact.

**Clinical Consequences of CF-Related Pancreatic Cysts:**
*   Atrophy of the exocrine pancreas causes a severe lack of digestive enzymes.
*   Results in impaired fat absorption and [[Bile Salts|steatorrhea]].
*   Can lead to [[Intestinal Obstruction in neonate|intestinal obstruction]] (e.g., meconium ileus in neonates).
*   Results in deficiency of fat-soluble vitamins, notably avitaminosis A.

> **Mnemonic for Pancreatic Findings in Cystic Fibrosis: FACTS**
> *   **F**atty replacement of parenchyma
> *   **A**trophic acini
> *   **C**oncretions (eosinophilic & laminated) in ducts
> *   **T**hick viscid mucus
> *   **S**teatorrhea (due to exocrine insufficiency)

#### 3. Differential Diagnosis of Pancreatic Cysts
It is crucial to differentiate congenital/developmental cysts from other cystic lesions of the pancreas, especially pancreatic pseudocysts, which are the most common cystic lesions.

| Feature | Congenital Cysts | Pancreatic Pseudocyst | Cystic Neoplasms (e.g., Cystadenoma) |
| :--- | :--- | :--- | :--- |
| **Etiology** | Developmental anomaly or genetic mutation | Secondary to [[acute pancreatitis]] or trauma | True neoplastic proliferation |
| **Epithelial Lining** | Present (true cyst) | **Absent** (lined by fibrous tissue/granulation tissue) | Present (neoplastic epithelium) |
| **Contents** | Clear, serous fluid or viscid mucus | Liquefactive necrosis debris and pancreatic enzymes | Mucin or serous fluid |
| **Associated Pathology** | Cysts in liver/kidney, cystic fibrosis | Fat necrosis, [[haemorrhage]], acute inflammation | May be associated with carcinoma |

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
