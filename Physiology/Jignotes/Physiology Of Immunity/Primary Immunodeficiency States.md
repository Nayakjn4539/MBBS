---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 516
---

# Primary Immunodeficiency States

Primary immunodeficiency states are congenital disorders characterized by a failure or blockade in the normal maturation, development, or function of the cells mediating [[innate immunity]] and [[acquired immunity]]. These monogenic or complex genetic defects leave the patient highly susceptible to severe, recurrent infections.

> [!warning] Diagram Alert
> Sites of congenital blockade of B and T lymphocyte maturation in various primary immunodeficiency states

#### Severe Combined Immune Deficiency (SCID)
Severe combined immune deficiency (SCID) represents a group of devastating congenital disorders that result in a near-total loss of functional [[T lymphocytes]] and [[B lymphocytes]]. 

*   **Pathophysiology:** A notable and highly tested form is **X-linked severe combined immune deficiency**. It is caused by genetic mutations in the gamma chain of the IL-2 receptor.
*   **Consequences:** Because the IL-2 receptor is crucial for the clonal expansion and survival of [[lymphocytes]], its dysfunction causes a profound congenital blockade of B cell and T cell maturation. 
*   **Clinical Presentation:** Patients present with a severe failure to mount cellular or humoral immune responses, leading to substantial morbidity and early mortality from opportunistic infections.

#### Congenital Disorders of Phagocytic Function
Defects in the ability of phagocytes (like [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]]) to kill internalized bacteria typically involve the failure of the **respiratory burst** mechanisms inside the phagolysosome.

1. **[[Chronic Granulomatous Disease]] (CGD)**
   *   **Defect:** Failure of the NADPH oxidase enzyme system.
   *   **Mechanism:** NADPH oxidase normally transfers electrons to $O_2$ to generate the highly reactive superoxide anion ($O_2^-$). In CGD, this does not occur.
   *   **Result:** Markedly reduced microbial killing power, leading to recurrent, life-threatening bacterial and fungal infections.
2. **Congenital [[Glucose-6-Phosphate Dehydrogenase Deficiency]] (Severe)**
   *   **Defect:** Complete or severe lack of the G6PD enzyme.
   *   **Mechanism:** Fails to generate the [[NADPH]] necessary as a substrate for $O_2^-$ production.
   *   **Result:** Mimics CGD with an inability to kill phagocytosed microbes.
3. **Congenital Myeloperoxidase Deficiency**
   *   **Defect:** Absence of myeloperoxidase within the azurophilic granules of neutrophils.
   *   **Mechanism:** Prevents the conversion of hydrogen peroxide ($H_2O_2$) and chloride ions into highly toxic hypochlorous acid.
   *   **Result:** Decreased microbial killing capacity.

*Mnemonic to remember congenital phagocytic defects:* **N**o **G**reat **M**icrobe-killing!
*   **N** = **N**ADPH oxidase deficiency (Chronic Granulomatous Disease)
*   **G** = **G**6PD deficiency 
*   **M** = **M**yeloperoxidase deficiency

#### Other Congenital Immunodeficiencies
*   **[[X-linked Agammaglobulinemia]]**: Characterized by a congenital block in B lymphocyte maturation, leading to the absence of circulating [[antibodies]] ([[immunoglobulins]]) and severe susceptibility to bacterial infections.

#### Summary of Primary Immunodeficiency Pathologies

| Disorder | Cellular/Molecular Defect | Immune Function Impaired |
| :--- | :--- | :--- |
| **[[X-linked SCID]]** | Mutation in the gamma chain of the IL-2 receptor | Complete failure of T cell and B cell maturation |
| **Chronic Granulomatous Disease** | Defective NADPH oxidase | Failure to generate superoxide anion ($O_2^-$) |
| **Glucose-6-Phosphate Dehydrogenase Deficiency** | Severe lack of G6PD enzyme | Failure to generate NADPH for the respiratory burst |
| **Myeloperoxidase Deficiency** | Absence of myeloperoxidase | Inability to form hypochlorous acid within phagolysosomes |
| **X-linked Agammaglobulinemia** | Blockade in B cell maturation | Absent or severely reduced immunoglobulins |

#### Therapeutic Interventions
Mild immunodeficiencies may require only supportive care, but severe primary immunodeficiencies demand aggressive, definitive treatments:

*   **Medical & Supportive Management:** 
    *   Scrupulous avoidance of infectious agents.
    *   Aggressive use of antibiotic prophylaxis and antifungal prophylaxis.
    *   Surgical intervention to excise or drain abscesses that form due to uncontrolled infections.
*   **Hematopoietic Stem Cell Transplantation (HSCT):** The transplant of allogeneic hematopoietic stem cells is the definitive cure for conditions like SCID and Chronic Granulomatous Disease, replacing the defective immune precursor cells with healthy ones.
*   **[[Gene therapy and application of genetics in medicine|Gene Therapy]]:** An increasingly successful approach targeting monogenic defects. It involves extracting the patient's own hematopoietic stem cells, transducing them with a retroviral or lentiviral vector carrying a wild-type copy of the affected gene (e.g., the IL-2 receptor gamma chain for X-linked SCID), and re-infusing them into the patient.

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
