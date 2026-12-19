---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 881
---

# Endocrine Pancreas

### Normal Structure and Anatomy of the Endocrine Pancreas

The endocrine pancreas consists of microscopic clusters of cells known as the [[islets of Langerhans]], which are scattered throughout the pancreatic lobules among the exocrine acini. 

*   **Weight and Mass:** The total weight of the endocrine pancreas in an adult is merely 1 to 1.5 grams, comprising roughly 1-2% of the total pancreatic mass (which weighs 60-100 grams).
*   **Distribution:** The islet cell tissue is significantly more concentrated in the pancreatic tail compared to the head or body of the pancreas.
*   **Ductal System:** Unlike the exocrine pancreas, the islets of Langerhans completely lack a ductal system; they secrete their polypeptide hormones directly into the bloodstream.

### Histology and Cell Types of Islets of Langerhans

Ultrastructural and immunohistochemical analyses distinguish four major and two minor cell types within the islets, each serving distinct secretory functions.

| Cell Type | Proportion | Secretory Product | Principal Function/Effect |
| :--- | :--- | :--- | :--- |
| **[[Beta cells]] (β or B cells)** | ~70% | [[Insulin]] | Regulates glucose transport and lipogenesis; failure causes [[diabetes mellitus]]. |
| **[[Alpha cells]] (α or A cells)** | ~20% | [[Glucagon]] | Induces hepatic glycogenolysis and hyperglycemia. |
| **[[Delta cells]] (δ or D cells)** | 5-10% | [[Somatostatin]] | Suppresses the release of both insulin and glucagon. |
| **Pancreatic polypeptide cells (PP or F cells)** | 1-2% | [[Pancreatic polypeptide]] | Stimulates gastric secretion and inhibits intestinal motility. |
| **D1 cells** (Minor) | Rare | [[Vasoactive intestinal peptide]] (VIP) | Induces glycogenolysis, hyperglycemia, and secretory diarrhea. |
| **Enterochromaffin cells** (Minor) | Rare | [[Serotonin]] | Can induce [[Neuroendocrine Neoplasms#Carcinoid Syndrome\|carcinoid syndrome]] in the setting of pancreatic tumors. |

> **Mnemonic for Major Islet Cells and their Hormones:**
> **B**ig **I**nsulin **A**lways **G**oes **D**own **S**lowly
> *   **B**eta = **I**nsulin
> *   **A**lpha = **G**lucagon
> *   **D**elta = **S**omatostatin

### Normal Insulin Metabolism

The major physiological stimulus for both the synthesis and release of insulin is [[glucose]]. The biochemical steps of insulin production within the Beta cells are as follows:

1.  **Synthesis:** Initially translated on the rough endoplasmic reticulum as pre-proinsulin, a single-chain 86-amino acid precursor polypeptide.
2.  **Proteolysis:** The amino-terminal signal peptide is cleaved off, forming [[proinsulin]].
3.  **Cleavage:** proinsulin is further cleaved to generate the active **A chain** (21 amino acids) and **B chain** (30 amino acids) of insulin, which remain linked together by a connecting segment known as the [[C-peptide]].
4.  **Storage and Release:** Both insulin and C-peptide are stored in secretory granules in the Beta cells and released into the circulation. 
5.  *Clinical Marker:* Because C-peptide is less susceptible to degradation in the liver than the active insulin chains, its serum levels are used as a reliable clinical marker to distinguish endogenous insulin synthesis from exogenously administered insulin.

> [!warning] Diagram Alert
> Flowchart of insulin biosynthesis from pre-proinsulin to active insulin and C-peptide cleavage

### Pathology of the Endocrine Pancreas

#### 1. Diabetes Mellitus (DM)
DM is a heterogeneous metabolic disorder characterized by chronic hyperglycemia resulting from a disturbance in carbohydrate, fat, and protein metabolism.
*   **Type 1 DM:** Caused by an absolute deficiency of insulin secondary to autoimmune destruction of Beta cells. Histologically characterized by insulitis—a prominent lymphocytic infiltrate (mostly CD8+ T cells and macrophages) in and around the pancreatic islets.
*   **Type 2 DM:** Characterized by [[Metabolic Syndrome|insulin resistance]] combined with a relative failure of Beta cells to secrete adequate insulin. Histologically, it can be associated with [[amyloidosis]] of the islet tissue, where normal cells are replaced by structureless eosinophilic material.

#### 2. Islet Cell Tumors (Pancreatic Endocrine Neoplasms)
These are rare neoplasms comprising less than 5% of all pancreatic tumors. They typically present as small masses composed of uniform cells arranged in cords and nests. While most exhibit "endocrine atypia", this does not definitively predict malignancy; distant metastasis is the only absolute diagnostic sign of a malignant tumor (except for insulinomas, which are almost universally benign). These tumors are frequently a component of **[[Multiple Endocrine Neoplasia type 1]]** (MEN I), alongside parathyroid hyperplasia and pituitary adenomas.

*   **[[Insulinoma]] (β-cell tumor):** The most common functioning islet cell tumor. It secretes excessive insulin leading to episodic [[Hypoglycemia in neonate|hypoglycemia]] (blood glucose < 50 mg/dL), altered mental status relieved by glucose administration, and elevated serum C-peptide levels. 
*   **Gastrinoma (G-cell tumor):** Elaborates excessive [[gastrin]] (hypergastrinemia). Causes **[[Zollinger-Ellison syndrome]]**, a clinical triad comprising:
    1.  Fulminant, treatment-resistant [[peptic ulcer disease]] (ulcers may be multiple and extend into the jejunum).
    2.  Gastric acid hypersecretion.
    3.  A non-β pancreatic islet cell tumor.
*   **Glucagonoma (A-cell tumor):** Arises from alpha cells and causes a syndrome of mild diabetes mellitus/hyperglycemia.
*   **[[Neuroendocrine Neoplasms#Somatostatinoma|Somatostatinoma]] (D-cell tumor):** Inhibits gastrin and cholecystokinin release, presenting clinically with achlorhydria, cholelithiasis, and steatorrhea.
*   **VIPoma (D1 cell tumor):** Secretes excessive vasoactive intestinal peptide resulting in the classic presentation of watery diarrhea, hypokalemia, and achlorhydria.
*   **Carcinoid tumor:** A rare endocrine pancreatic tumor that synthesizes serotonin and can induce carcinoid syndrome.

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
