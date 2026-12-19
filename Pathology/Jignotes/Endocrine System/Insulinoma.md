---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 890
---

# Insulinoma

### Definition
An insulinoma is a type of pancreatic endocrine neoplasm or islet cell tumour. It specifically arises from the [[beta cells]] (also known as [[B cells]]) of the [[islets of Langerhans]] within the [[endocrine pancreas]] and autonomously secretes excess [[insulin]]. 

### Etiopathogenesis and Associations
*   **Frequency:** They account for < 5% of all pancreatic neoplasms. 
*   **Tumour Behavior:** While most other pancreatic endocrine tumours are low-grade malignancies, an insulinoma is usually a [[benign tumour]]. They can be single or multiple.
*   **Genetic Syndromes:** They are frequently a component of [[Multiple Endocrine Neoplasia Type 1]] (MEN 1 syndrome). 

*Mnemonic for MEN 1 Syndrome:*
Remember the **3 P's** to recall the neoplasms associated with MEN 1 syndrome:
1.  **P**ituitary adenomas
2.  **P**arathyroid hyperplasia
3.  **P**ancreatic endocrine tumours (such as insulinomas)

### Clinical Features
The clinical presentation of an insulinoma is directly related to the unregulated hypersecretion of insulin, which drives blood sugar down:
*   Presents with episodic hypoglycemia.
*   Patients suffer from mental status changes (e.g., confusion, lethargy, or coma).
*   Symptoms are characteristically relieved by the administration of [[glucose]].

### Laboratory Diagnosis
Diagnosis is established biochemically during a fasting state or hypoglycemic episode by demonstrating inappropriate insulin levels despite low blood sugar.

| Laboratory Parameter | Expected Finding in Insulinoma |
| :--- | :--- |
| **Serum glucose** | Decreased (usually < 50 mg/dL) |
| **Serum insulin** | Increased |
| **[[C-peptide]]** | Increased |

*(Note: Elevated C-peptide is highly diagnostically significant because endogenous [[proinsulin]] is cleaved into equimolar amounts of insulin and C-peptide, helping to differentiate an insulinoma from exogenous/surreptitious insulin administration).*

### Morphology and Histopathology
> [!warning] Diagram Alert
> microscopic view of an insulinoma showing cords and nests of uniform beta cells with mild endocrine atypia

**Gross Appearance:**
*   Islet cell tumours are generally small masses.

**Microscopic Features:**
*   **Architecture:** The tumour is generally composed of cords and nests of uniform cells.
*   **Cytology:** The individual tumour cells exhibit round nuclei and a moderate amount of cytoplasm.
*   **Endocrine atypia:** Benign insulinomas may occasionally display 'endocrine atypia', which is characterized by nuclear pleomorphism. 

| Feature | Interpretation in Islet Cell Tumours |
| :--- | :--- |
| **Endocrine atypia** | Cannot be used to distinguish benign from malignant tumours on the basis of histology alone. |
| **[[Metastasis]]** | This is the *only* definitive sign that the tumour is malignant. |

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
