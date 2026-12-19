---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 102
---

# Marfan Syndrome

**Definition and Epidemiology**
Marfan syndrome is an autosomal dominant disorder of connective tissue that principally manifests with changes in the skeleton, eyes, and cardiovascular system. 
*   **Prevalence:** It is estimated to affect 1 in 5000 individuals.
*   **Inheritance:** Approximately 70% to 85% of cases are familial and transmitted via an autosomal dominant inheritance pattern. The remaining 15% to 30% are sporadic and arise from *de novo* mutations. 

**Molecular Pathogenesis**
The underlying molecular defect in Marfan syndrome involves mutations in the *FBN1 gene* located on chromosome 15. 
*   **Defective Protein:** This gene encodes for fibrillin-1, an extracellular glycoprotein that is essential for the structural integrity of connective tissues.
*   **Dual Mechanism of Disease:** The loss of functional fibrillin-1 leads to clinical manifestations via two fundamental mechanisms:
    1.  **Structural Weakness:** Loss of structural support in microfibril-rich connective tissue.
    2.  **Growth Factor Dysregulation:** Excessive activation of transforming growth factor-β ([[Cytokines|TGF-β]]) signaling.

> [!warning] Diagram Alert
> flowchart illustrating the mutation in the fbn1 gene on chromosome 15 leading to defective fibrillin-1, structural connective tissue weakness, and excess tgf-beta signaling, culminating in cardiovascular, skeletal, and ocular defects

**Clinical Features**
The clinical expression of Marfan syndrome is highly variable, both between different families and within members of the same family (interfamilial and intrafamilial variability). The manifestations predominantly involve three organ systems:

### 1. Skeletal System
*   **Body Habitus:** Patients classically exhibit a tall stature and a eunuchoid habitus.
*   **Extremities:** Unusually long legs, arms, and fingers, a condition clinically termed arachnodactyly.
*   **Skull and Facies:** A dolichocephalic head (elongated skull) and a high arched palate are frequently noted.
*   **Joints:** Hyperextensible joints are a prominent feature, with the thumbs being characteristically affected.

### 2. Ocular System
*   **Lens Abnormalities:** The hallmark ocular finding is bilateral subluxation or dislocation of the lens, medically termed [[ectopia lentis]].
*   **Direction of Dislocation:** The lens characteristically dislocates in a superotemporal direction.

### 3. Cardiovascular System
*   **Valvular Defects:** [[Mitral valve prolapse]] is the most common cardiovascular defect in these patients.
*   **Aortic Disease:** Patients are highly prone to developing an [[Blood Vessels|aortic aneurysm]] and [[aortic dissection]].
*   **Cause of Mortality:** Aortic dissection stands as the most common cause of death in individuals with Marfan syndrome.
*   **Histopathology:** The aortic media undergoes cystic medial degeneration, characterized by marked elastin fragmentation and the formation of cyst-like areas devoid of elastin that are instead filled with increased amounts of [[Mucopolysaccharides#Proteoglycans|proteoglycans]].

| Organ System | Major Clinical Manifestations |
| :--- | :--- |
| **Skeletal** | Tall stature, arachnodactyly, dolichocephalic head, high arched palate, hyperextensible joints. |
| **Ocular** | Ectopia lentis (superotemporal lens dislocation). |
| **Cardiovascular** | Mitral valve prolapse, aortic aneurysm, aortic dissection. |

**Diagnosis**
Due to the vast variability in clinical presentation, the diagnosis of Marfan syndrome relies on the revised Ghent criteria. These criteria evaluate:
1.  Family history.
2.  Cardinal clinical signs (in the absence of family history).
3.  The presence or absence of a confirmed fibrillin mutation. 
Major involvement of two out of the four main organ systems (skeletal, cardiovascular, ocular, and skin) alongside minor involvement of another organ is generally required for a definitive clinical diagnosis.

---
**Mnemonics for Quick Recall**

To remember the features of Marfan syndrome, use the mnemonic **MARFAN'S**:
*   **M**itral valve prolapse
*   **A**ortic aneurysm / **A**ortic dissection
*   **R**etinal detachment / lens dislocation (Ectopia lentis)
*   **F**ibrillin-1 mutation / **F**BN1 gene,
*   **A**rachnodactyly
*   **N**ew mutations account for 15-30% of cases
*   **S**uperotemporal lens dislocation / **S**keletal anomalies

To remember the inheritance pattern of common genetic disorders including Marfan syndrome, use the mnemonic **He Has A Very DOMINANT Father** (for [[Autosomal Dominant]]):
*   **H**untington's disease
*   **H**ereditary spherocytosis
*   **A**chondroplasia
*   **V**on Willebrand disease
*   **D**ystrophia myotonica
*   **O**steogenesis Imperfecta
*   **M**arfan's syndrome
*   **I**ntermittent porphyria
*   **N**eurofibromatosis-1 and 2
*   **A**dult Polycystic Kidney Disease
*   **T**uberous sclerosis
*   **F**amilial adenomatous polyposis / **F**amilial hypercholesterolemia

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
