---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 508
---


# Von Willebrand Disease (vWD)

Von Willebrand Disease is the most common inherited bleeding disorder, occurring in approximately 1% of the general population. It is characterized by a qualitative or quantitative defect in [[Platelets|von Willebrand factor]] (vWF), a crucial glycoprotein required for normal [[hemostasis]]. 

### Pathophysiology and Role of von Willebrand Factor
von Willebrand factor is synthesized in the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] and megakaryocytes, and the gene encoding it is located on chromosome 12. 

The primary functions of von Willebrand factor include:
1. **Primary Hemostasis:** It facilitates platelet adhesion to exposed subendothelial collagen following vascular injury by acting as a bridge between the collagen and the platelet receptor glycoprotein Ib-IX complex (GpIb-IX).
2. **Secondary Hemostasis:** It serves as a specific carrier protein for circulating [[Coagulation Cascade)|Factor VIII]] in the plasma. This binding protects Factor VIII from rapid clearance and proteolytic degradation, thus maintaining its stability.

> [!warning] Diagram Alert
> flowchart showing the interaction of von Willebrand factor with subendothelial collagen and platelet GpIb receptor, alongside its protective binding to Factor VIII

### Classification of Von Willebrand Disease
Von Willebrand Disease is highly variable with more than 20 recognized variants, broadly grouped into three major categories based on the type of deficiency:

*   **Type 1 (Partial Quantitative Deficiency):** 
    *   Most common form, accounting for about 75% of all cases.
    *   Inherited as an [[autosomal dominant]] trait.
    *   Characterized by a mild deficiency of all sizes of vWF multimers. Manifests with mild bleeding symptoms.
*   **Type 2 (Qualitative Defects):** 
    *   Characterized by structurally abnormal vWF. Subdivided into four variants:
        *   **Type 2A:** Deficiency of high-molecular-weight multimers (HMWM). Inherited as autosomal dominant. Causes moderate to severe bleeding.
        *   **Type 2B:** Increased affinity of vWF for the platelet receptor Gp1b. This leads to spontaneous platelet agglutination, clearance of these aggregates, and subsequent [[Drug Induced Thrombocytopenia|thrombocytopenia]]. Inherited as autosomal dominant.
        *   **Type 2M:** Defect in the Gp1b-binding domain of vWF, leading to decreased binding to platelets despite a normal multimer pattern. Inherited as autosomal dominant.
        *   **Type 2N (Normandy):** Defect in the binding site for Factor VIII, leading to rapid degradation of Factor VIII. Resembles [[Hemophilia A]] clinically. Inherited as [[autosomal recessive]].
*   **Type 3 (Complete Quantitative Deficiency):**
    *   Severe and complete absence of von Willebrand factor (and virtually no Factor VIII).
    *   Inherited as an autosomal recessive trait.
    *   Manifests with severe mucosal and joint bleeding.

> **Mnemonic for Type 2 Subtypes:**
> *   **A** = **A**bsent large multimers.
> *   **B** = **B**inds too well (hyperactive binding to platelets causing thrombocytopenia).
> *   **M** = **M**utant binding domain (decreased platelet adhesion).
> *   **N** = **N**o binding to Factor VIII.

### Clinical Features
Because vWD affects both platelet adhesion and Factor VIII stability, patients can present with dual manifestations, although superficial bleeding is far more prominent:
*   **Superficial / Mucosal Bleeding:** Hallmark of the disease. Includes [[Vitamin K|epistaxis]] (nosebleeds), bleeding from gums, easy bruising, and menorrhagia.
*   **Deep Tissue Bleeding:** Manifestations like hemarthrosis (bleeding into joints) and intramuscular hematomas are rare in Type 1 but can be seen in severe Type 3 disease (due to profoundly low Factor VIII mimicking hemophilia).

### Laboratory Diagnosis

#### 1. Screening Tests
*   **Bleeding time (BT):** Prolonged (due to impaired platelet adhesion).
*   **Platelet count:** Usually normal (Except in **Type 2B**, where mild thrombocytopenia is present).
*   **Prothrombin time (PT):** Normal (Extrinsic pathway is unaffected).
*   **Activated partial thromboplastin time (APTT):** Normal or Increased (Depends on the level of Factor VIII; prolonged if Factor VIII falls significantly).

#### 2. First-Line Specific Tests
*   **vWF antigen (vWF:Ag):** Decreased in Types 1 and 3; can be normal or decreased in Type 2. *(Note: Normal vWF antigen levels are physiologically 20–30% lower in individuals with blood group O)*.
*   **Ristocetin cofactor activity (vWF:RCo):** Decreased. This assay tests the ability of vWF to agglutinate platelets in the presence of the antibiotic Ristocetin.
*   **Factor VIII assay (F VIII:C):** Normal or decreased.

#### 3. Second-Line Specialized Tests
*   **Ristocetin-induced platelet aggregation (RIPA):** Delayed or absent in most types. *Exception:* In **Type 2B**, low-dose RIPA is abnormally increased/positive due to the mutated vWF's heightened affinity for platelets.
*   **vWF multimer analysis:** Used to classify the specific subtypes. Helps identify the absence of high-molecular-weight multimers (in Types 2A, 2B) or all multimers (in Type 3).

### Comparison of Inherited Bleeding Disorders

| Feature | Von Willebrand Disease | Hemophilia A | [[Hemophilia B]] |
| :--- | :--- | :--- | :--- |
| **Incidence** | 1:100 (Most common) | 1:10,000 | 1:60,000 |
| **Inheritance** | Mostly Autosomal Dominant | X-linked recessive | X-linked recessive |
| **Deficient Factor** | von Willebrand factor & Factor VIII | Factor VIII | [[Coagulation Cascade)\|Factor IX]] |
| **Nature of Bleeding** | Superficial (mucocutaneous bleeding) | Deep (hemarthrosis, muscles) | Deep (hemarthrosis, muscles) |
| **Bleeding time** | **Increased** | Normal | Normal |
| **Platelet count** | Normal (low in 2B) | Normal | Normal |
| **Prothrombin time** | Normal | Normal | Normal |
| **APTT** | Normal or Increased | **Increased** | **Increased** |
| **Specific Test** | vWF:Ag, Ristocetin-induced platelet aggregation | Factor VIII assay | Factor IX assay |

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
