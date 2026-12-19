---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 889
---


# Pancreatic Neuroendocrine Tumours (Islet Cell Tumours)

### Overview
Pancreatic neuroendocrine tumours (PanNETs), formerly known as islet cell tumours, are a rare group of neoplasms arising from the [[endocrine pancreas]] (the [[islets of Langerhans]]). 
* They account for **< 5%** of all pancreatic neoplasms.
* They can be functionally active (secreting hormones and producing distinct clinical syndromes) or non-functional.
* While most are sporadic, they are frequently a component of **[[Multiple Endocrine Neoplasia type 1]] (MEN 1 syndrome)**.

---

### General Pathological Features
The diagnosis of pancreatic neuroendocrine tumours relies heavily on microscopic evaluation and specific immunohistochemical markers, as functional differentiation cannot be reliably determined by morphology alone.

#### Gross Morphology
* Usually present as well-circumscribed, solid, pale to yellow-brown masses.
* Can be single or multiple (multiple tumors strongly suggest MEN 1).
* Most commonly located in the body of pancreas or tail of pancreas, but gastrinoma is most frequently found in the pancreatic head or [[Parts of GI System|duodenum]] (the "gastrinoma triangle").

#### Microscopic Features
* Tumour cells are remarkably uniform with round to oval nuclei and a moderate amount of finely granular, eosinophilic to amphophilic cytoplasm.
* Arranged in characteristic **cords, nests, trabeculae, or solid sheets** separated by a rich vascular network.
* Nuclei show the classic **"salt and pepper" chromatin** characteristic of neuroendocrine tumours.
* **Endocrine atypia**: Benign tumours may display significant cellular pleomorphism and nuclear atypia. Therefore, atypia does not necessarily indicate malignancy.
* **Criteria for Malignancy**: Benign and malignant variants cannot be reliably distinguished based solely on histology. **[[Metastasis]]** (to regional [[lymph nodes]] or liver) and gross invasion into surrounding structures are the only definitive criteria for malignancy. 
* Most PanNETs are considered low-grade malignancies, *except* [[insulinoma]], which is usually benign.

> [!warning] Diagram Alert
> Microscopic features of Pancreatic Neuroendocrine Tumours showing solid nests and cords of uniform cells with stippled 'salt and pepper' chromatin separated by delicate fibrovascular septa

#### Immunohistochemistry (IHC) Markers
These tumours universally express generic neuroendocrine markers:
* **Synaptophysin**
* **Chromogranin** 
* **Neuron-specific enolase** (NSE)
* Specific hormone markers (e.g., [[insulin]], [[gastrin]], [[glucagon]]) can be used to pinpoint the exact cell of origin.

---

### Specific Types of Pancreatic Neuroendocrine Tumours

#### 1. Insulinoma (Beta-Cell Tumour)
The most common type of pancreatic endocrine neoplasm. Arises from the [[beta cells]] of the islets of Langerhans.
* **Biological Behavior**: The vast majority (~90%) are benign.
* **Clinical Presentation**: Presents with episodic [[Hypoglycemia in neonate|hypoglycemia]] leading to neurological manifestations (confusion, stupor, loss of consciousness), which are precipitously relieved by glucose administration.
* **Diagnosis**:
  * ↓ Serum glucose levels (usually < 50 mg/dL)
  * ↑ Serum insulin
  * ↑ **[[C-peptide]]** (differentiates endogenous hyperinsulinemia from exogenous insulin administration/factitious disorder, as exogenous insulin lacks C-peptide).

#### 2. Gastrinoma (G-Cell Tumour)
Arises from gastrin-secreting cells (G-cells), often found in the duodenum or peripancreatic soft tissues.
* **Biological Behavior**: Usually malignant (>60%).
* **Clinical Presentation**: Produces **[[Zollinger-Ellison syndrome]]** (ZES).
* **Diagnostic Triad of ZES**:
  1. Fulminant [[peptic ulcer disease]] (ulcers are often multiple, severe, treatment-resistant, and extend into unusual sites like the jejunum).
  2. Massive gastric acid hypersecretion.
  3. Presence of a non-β pancreatic islet cell tumour.

#### 3. Glucagonoma (Alpha-Cell Tumour)
Arises from [[alpha cells]] and secretes excess glucagon.
* **Clinical Presentation**: Produces a syndrome characterized by mild [[diabetes mellitus]], anaemia, and a highly characteristic skin rash known as **necrolytic migratory erythema**.
* **Biological Behavior**: Extremely rare; majority are malignant.

#### 4. Somatostatinoma (Delta-Cell Tumour)
Arises from [[delta cells]] and secretes [[somatostatin]], which broadly inhibits the secretion of insulin, glucagon, gastrin, and pancreatic enzymes.
* **Clinical Presentation**: Presents with diabetes mellitus, achlorhydria (due to inhibition of gastrin), [[cholelithiasis]] (gallstones), and [[Bile Salts|steatorrhea]].

#### 5. VIPoma (D1-Cell Tumour)
Arises from D1 cells and secretes [[vasoactive intestinal peptide]] (VIP).
* **Clinical Presentation**: Produces the **WDHA syndrome** (also known as Verner-Morrison syndrome or pancreatic cholera).

> **Mnemonic for VIPoma Presentation:**
> **W**atery **D**iarrhea
> **H**ypokalemia
> **A**chlorhydria

---

### Associations with Genetic Syndromes

Pancreatic neuroendocrine tumours are classic components of **Multiple Endocrine Neoplasia type 1 (MEN 1)**, also known as Wermer syndrome. This syndrome is inherited in an autosomal dominant fashion due to mutations in the *MEN1* tumour suppressor gene.

> **Mnemonic for MEN 1 (The 3 P's):**
> * **P**ituitary adenomas (e.g., prolactinoma)
> * **P**arathyroid hyperplasia/adenomas
> * **P**ancreatic endocrine tumours (frequently gastrinoma or insulinoma)

---

### Summary of Pancreatic Neuroendocrine Tumours

| Tumour Type | Cell of Origin | Secretory Product | Key Clinical Syndrome / Features | Malignant Potential |
| :--- | :--- | :--- | :--- | :--- |
| **Insulinoma** | Beta cells | Insulin | Episodic hypoglycemia, elevated C-peptide | Usually Benign (~90%) |
| **Gastrinoma** | G-cells | Gastrin | Zollinger-Ellison syndrome (Refractory [[peptic ulcers]]) | Often Malignant (>60%) |
| **Glucagonoma** | Alpha cells | Glucagon | Diabetes mellitus, necrolytic migratory erythema | Usually Malignant |
| **[[Neuroendocrine Neoplasms#Somatostatinoma\|Somatostatinoma]]** | Delta cells | Somatostatin | Achlorhydria, cholelithiasis, steatorrhea | Usually Malignant |
| **VIPoma** | D1 cells | Vasoactive intestinal peptide | Watery diarrhea, hypokalemia, achlorhydria (WDHA) | Usually Malignant |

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
