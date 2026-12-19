---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 667
---

# Pseudocyst of Pancreas

**Definition and Pathophysiology**
A pancreatic pseudocyst is a common tumour-like mass of the [[exocrine pancreas]]. The term "pseudo" distinguishes it from true cysts because it completely lacks a true epithelial lining. Instead, the cyst wall is formed by fibrous tissue that encapsulates a localized collection of liquefactive necrosis, inflammatory exudate, and extravasated pancreatic enzymes. 

> [!warning] Diagram Alert
> anatomy of pancreas showing a pseudocyst formed by a fibrous tissue wall lacking an epithelial lining and filled with necrotic debris and pancreatic enzymes

**Etiology**
The formation of a pancreatic pseudocyst is primarily driven by inflammatory and destructive processes within the pancreatic parenchyma:
*   **[[Acute pancreatitis]]:** It frequently arises as a consequence of severe acute inflammation, where the autodigestion of the pancreas leads to focal areas of necrosis that eventually become walled off by fibrous tissue.
*   **[[Chronic pancreatitis]]:** It often develops as a late-stage complication of chronic inflammation and fibrosis, presenting alongside other late manifestations like pancreatic insufficiency, [[Bile Salts|steatorrhea]], and [[diabetes mellitus]].

**Clinical Features and Diagnosis**
A pancreatic pseudocyst should be highly suspected in a patient with a recent or chronic history of pancreatitis presenting with the following:
*   **Abdominal mass:** It commonly presents as a palpable mass in the abdomen due to the expanding fluid collection.
*   **Serum amylase:** The patient will characteristically exhibit a *persistently elevated* level of serum amylase, which acts as a major biochemical indicator that pancreatic fluids are actively leaking into the encapsulated space.

**Complications**
If the internal pressure becomes too great or if the cyst wall is compromised, severe and potentially fatal sequelae can occur:
*   **Rupture:** The fibrous tissue wall can burst, leading to the massive release of destructive pancreatic enzymes directly into the [[Peritoneal Fluid|abdominal cavity]].
*   **Hemorrhage:** The process of rupture is often associated with the erosion of nearby vessels, resulting in severe internal bleeding.

**Summary of Key Features**

| Feature | Characteristic Description |
| :--- | :--- |
| **Nature of Lesion** | Tumour-like mass; inherently lacks an epithelial lining |
| **Wall Composition** | Fibrous tissue encapsulating the fluid space |
| **Cyst Contents** | Products of liquefactive necrosis and pancreatic enzymes |
| **Preceding Conditions** | Acute pancreatitis, late-stage chronic pancreatitis |
| **Major Clinical Sign** | Palpable abdominal mass |
| **Major Lab Finding** | Persistently elevated serum amylase |
| **Most Feared Complication** | Cyst rupture causing massive hemorrhage and peritoneal enzyme release |

**Mnemonic**
To easily recall the core concepts of a Pancreatic Pseudocyst, remember the word **PEARL**:
*   **P** – Pancreatic enzymes inside
*   **E** – Elevated serum amylase (persistently)
*   **A** – Abdominal mass / Acute pancreatitis and chronic pancreatitis association
*   **R** – Rupture risk (leading to hemorrhage)
*   **L** – Lacks epithelial lining (walled off by fibrous tissue) / Liquefactive necrosis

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
