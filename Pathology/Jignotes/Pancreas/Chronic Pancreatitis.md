---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 666
---

# Chronic Pancreatitis

### Definition
Chronic pancreatitis is a progressive, irreversible inflammatory condition of the pancreas. It is characterized by chronic inflammation, extensive [[fibrosis]], and the gradual destruction of the [[exocrine pancreas]] (acini), eventually followed by the loss of the [[endocrine pancreas]] (islets) in the late stages.

### Etiology and Pathogenesis
The transition from a normal pancreas to a fibrotic state involves several trigger factors that lead to the persistent activation of inflammatory pathways.

*   **Chronic alcoholism:** The most common cause in Western countries. Often coupled with a high-protein diet, alcohol consumption increases the protein concentration in the [[pancreatic juice]]. This highly viscous secretion forms protein plugs that obstruct the pancreatic ducts, leading to upstream acinar damage, inflammation, and subsequent fibrosis.
*   **Recurrent [[acute pancreatitis]]:** While acute hemorrhagic pancreatitis typically resolves or forms pancreatic pseudocysts, repeated and persistent episodes of mild-to-severe acute inflammation can progressively lead to chronic structural damage and chronic pancreatitis.
*   **Tropical chronic pancreatitis:** A non-alcoholic variant observed predominantly in tropical countries. It is strongly associated with severe protein-calorie malnutrition during childhood.
*   **Genetic factors:** Inherited mutations in genes encoding pancreatic enzymes or their inhibitors (e.g., CFTR, PRSS1, SPINK1) can predispose an individual to recurrent injury and chronic fibrosis.

| Etiological Factor | Primary Pathogenetic Mechanism |
| :--- | :--- |
| **Alcohol Abuse** | Increased protein in pancreatic juice → Intraductal protein plugs → Duct obstruction & acinar injury |
| **Recurrent Acute Attacks** | Persistent inflammation → Activation of fibrogenic pathways → Irreversible parenchymal scarring |
| **Tropical / Malnutrition** | Protein-calorie malnutrition → Oxidative stress & altered enzyme synthesis → Acinar necrosis |
| **Genetic Mutations** | Dysfunctional pancreatic enzymes or inhibitors → Inappropriate intracellular enzyme activation → Chronic autodigestion |

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of chronic pancreatitis from repetitive acinar injury and protein plug formation to chronic inflammation and extensive fibrosis

### Morphology

#### Gross Features
*   The pancreas is notably reduced in size (shrunken) and firm to hard in consistency due to diffuse scarring.
*   The surface may be nodular, and cross-sectioning often reveals widespread calcification.
*   The main pancreatic duct and its branches are frequently dilated and may contain hard, chalky intraductal concretions (calcified protein plugs).

#### Microscopic Features
The histopathological diagnosis rests on a triad of classical findings:
1.  **Fibrosis:** Extensive replacement of the delicate pancreatic parenchyma by dense fibrous tissue and [[Alveolar-Capillary Membrane|collagen]].
2.  **Acinar Atrophy:** Marked loss, shrinkage, and atrophy of the [[pancreatic acini]] (the exocrine component).
3.  **Ductal Changes:** Cystic dilatation of the pancreatic ducts located distal to the areas of fibrous narrowing. The ducts often contain inspissated eosinophilic intraductal concretions.
4.  **Islet Preservation (Initially):** There is relative preservation of the [[islets of Langerhans]] and the ducts in the early-to-intermediate stages, although the islets may eventually become engulfed by fibrosis and destroyed in end-stage disease.
5.  **Inflammation:** A scattered, patchy chronic inflammatory infiltrate (lymphocytes and plasma cells) is typically present around the ducts and within the fibrotic stroma.

> [!warning] Diagram Alert
> microscopic slide drawing highlighting the triad of dense fibrosis atrophic acini and relatively preserved islets of langerhans with dilated ducts containing concretions

### Clinical Features and Complications
Patients often present with recurrent attacks of severe abdominal pain or a chronic, dull, radiating pain. As the parenchymal destruction progresses, the clinical picture is dominated by functional loss:

*   **Pancreatic insufficiency:** Loss of exocrine function leads to impaired digestion, resulting in [[malabsorption syndrome]], weight loss, and [[Bile Salts|steatorrhea]] (bulky, frothy, foul-smelling, fat-rich stools).
*   **[[Diabetes mellitus]]:** A late complication arising when the progressive fibrosis finally destroys the endocrine pancreas (islets of Langerhans), halting [[insulin]] production.
*   **Pancreatic pseudocyst:** Fluid-filled sacs lined by granulation tissue (not true epithelium) can form as a sequela of recurrent inflammatory bouts.
*   **Calcification:** Readily visible on plain abdominal X-rays or CT scans, serving as a strong diagnostic radiological hallmark.

---

### Mnemonics for Exam Recall

**"MAD P"** – To remember the core **Complications of Chronic Pancreatitis**:
*   **M** - **Malabsorption** (leading to steatorrhea and weight loss)
*   **A** - **Abdominal pain** (chronic, debilitating)
*   **D** - **Diabetes mellitus** (due to late-stage islet destruction)
*   **P** - **Pancreatic pseudocyst** (fluid collections walled off by fibrosis)

**"ABCD"** – To remember the **Causes of Chronic Pancreatitis**:
*   **A** - **Alcoholism** (chronic, most common in West)
*   **B** - **Bouts** of acute pancreatitis (recurrent)
*   **C** - **Calories** (malnutrition-related / tropical chronic pancreatitis)
*   **D** - **Defective genes** (CFTR, PRSS1 mutations)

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
