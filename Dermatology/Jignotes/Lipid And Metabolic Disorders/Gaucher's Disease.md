---
status: pending
tags: []
subject: Dermatology
topic: Lipid And Metabolic Disorders
up: 236
---

# Gaucher's Disease

### Etiology and Genetics
Gaucher's disease is recognized as the most common lysosomal storage disease. It is classified genetically as an autosomal recessive disorder. 

* **Primary Enzyme Defect**: The disease is primarily caused by an insufficient activity of the lysosomal enzyme acid β-glucosidase (also interchangeably referred to as glucocerebrosidase, GBA, or glucosylceramidase). 
* **Alternative Genetic Defect**: In rare instances, the disease results from mutations in the prosaposin gene. This gene encodes the saposin C activator protein, which is strictly necessary for the optimal activity of acid β-glucosidase.
* **Pathogenesis**: The lack of enzyme activity leads to the pathological lysosomal accumulation of glucosylceramide (the primary substrate of GBA) within tissue [[macrophages]]. This classifies the disorder fundamentally as a glycosphingolipidosis.

### Epidemiology
* **High-Risk Population**: The disease is disproportionately prevalent among Ashkenazi Jews.
* **Carrier Frequency**: Approximately 1 in 20 individuals of Ashkenazi Jewish descent carry the defective gene for Gaucher's disease.

### Clinical Manifestations and Associations
While Gaucher's disease is primarily a multisystemic metabolic disorder, it manifests with notable cutaneous and systemic associations.

* **Cutaneous Findings**: Patients may present with characteristic hyperpigmentation notably affecting the lower legs. 
* **Systemic Associations**: Important clinical associations to monitor in affected patients include:
  * Monoclonal gammopathy
  * [[Multiple myeloma]]
  * [[Hypercoagulability]]
  * Parkinsonism

> [!warning] Diagram Alert
> clinical photograph demonstrating the characteristic diffuse brown hyperpigmentation of the lower leg in a patient with gauchers disease

### Histopathology and Cytology
The histological hallmark of this condition is the presence of the Gaucher cell. 

**Key Characteristics of Gaucher Cells:**
* **Cell Type**: Enlarged macrophages.
* **Size**: Massive, ranging from 20 to 100 µm in diameter.
* **Nucleus**: Typically contain one single nucleus or a few small nuclei.
* **Cytoplasm**: Characterized by a pale cytoplasm that stains only faintly for fat content.
* **Staining**: The accumulated glucosylceramide substrate renders these cells strongly PAS positive (Periodic acid-Schiff).

> [!warning] Diagram Alert
> high-power microscopic view of a tissue biopsy showing large gaucher cells with pale crinkled tissue paper cytoplasm and pas positive staining

### Summary Table: Core Features of Gaucher's Disease

| Feature Category | Description |
| :--- | :--- |
| **Inheritance Pattern** | Autosomal recessive disorder |
| **Deficient Enzyme** | Acid β-glucosidase / Glucocerebrosidase |
| **Accumulated Substrate** | Glucosylceramide |
| **Target Cells Involved** | Macrophages (Gaucher cells) |
| **Microscopic Finding** | Large pale cells (20–100 µm) that are PAS positive |
| **Common Demographic** | Ashkenazi Jews |
| **Skin Manifestations** | Lower leg hyperpigmentation |
| **Notable Comorbidities** | Parkinsonism, monoclonal gammopathy, hypercoagulability |

### Mnemonic for Gaucher's Disease
To easily remember the core concepts of Gaucher's disease for exams, use the mnemonic **GAUCHER**:

* **G**lucocerebrosidase deficiency (enzyme defect)
* **A**utosomal recessive inheritance
* **U**sually in Ashkenazi Jews (high carrier rate)
* **C**ells are massive (20-100 µm macrophages)
* **H**yperpigmentation of the lower legs
* **E**rrors in the prosaposin gene (rare variant cause)
* **R**eacts to PAS (Gaucher cells are PAS-positive)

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
