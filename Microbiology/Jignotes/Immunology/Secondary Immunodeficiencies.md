---
status: pending
tags: []
  [SecondaryImmunodeficiency, HIV, AIDS, Immunology, OpportunisticInfections]
subject: Microbiology
topic: Immunology
up: 398
---

# Secondary Immunodeficiencies

**Definition and Overview**
`Secondary immunodeficiencies` (also known as acquired immunodeficiencies) are states of immune impairment that arise as a consequence of other diseases, environmental factors, or medical interventions. These external factors disrupt the normal functioning of a mature `immune system.

_Note:_ As a broad clinical group, `secondary immunodeficiencies` are significantly more common than congenital primary immunodeficiency disorders.

### **Etiology and Pathogenesis**

The mechanisms leading to secondary immune impairment are diverse. They generally involve the depletion, destruction, or functional suppression of [[lymphocytes]] or the loss of crucial immune proteins.

- **Infections:** [[Human immunodeficiency virus]] ([[HIV  AIDS|HIV]]) is the most widespread and clinically significant cause globally. The virus directly infects and destroys CD4+ T cells, [[monocytes]], and [[macrophages]], ultimately leading to [[Acquired immunodeficiency syndrome]] ([[AIDS]]).
- **Underlying Malignancies:** Cancers originating in the `bone marrow or lymphatic system—such as [[leukemia]], [[lymphoma]], and [[multiple myeloma]]—can crowd out normal [[Functions of Blood|leukocytes]] or produce abnormal, non-functional immune proteins.
- **Iatrogenic (Physician-Induced) Factors:** The administration of `immunosuppressive medications (e.g., corticosteroids or drugs used to prevent [[Keratoplasty#Graft Rejection|graft rejection]]), [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]], and [[radiation therapy]] for malignancy profoundly suppress the division and maturation of immune cells.
- **Nutritional Deficiencies:** Protein-calorie malnutrition deprives the body of the necessary metabolic building blocks, severely suppressing both [[humoral immunity]] and [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]].
- **Protein Loss:** Conditions such as proteinuric renal diseases (e.g., [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]) cause massive urinary excretion of [[immunoglobulins]], leading to a state of acquired `hypogammaglobulinemia.
- **Systemic Diseases:** Chronic inflammatory or metabolic disorders, such as [[sarcoidosis]] or [[diabetes mellitus]], can globally impair `macrophage and `lymphocyte function.

> [!warning] Diagram Alert
> flowchart showing the various environmental, infectious, and iatrogenic causes converging into immune system impairment, leading to the development of opportunistic infections

### **Mnemonic for Causes of Secondary Immunodeficiencies**

To easily recall the major causes, remember the acronym **M A G I C**:

- **M**alignancies (e.g., `leukemia`, `lymphoma`)
- **A**IDS / Viral Infections (`HIV`)
- **G**enitourinary / Gastrointestinal protein loss (`proteinuric renal diseases`, enteropathies)
- **I**atrogenic factors (`chemotherapy`, `radiation therapy`, `immunosuppressive medications`)
- **C**alorie and protein [[Immunization during illness#Malnutrition|malnutrition]]

### **Clinical Manifestations**

The clinical presentation of a patient with a secondary immunodeficiency directly corresponds to the specific arm of the `immune system` that has been compromised:

1.  **Defects in [[Cell Mediated Immunity]] (`T cell defects):**
    - Predisposes patients to obligate intracellular organisms.
    - **Bacterial:** [[Mycobacterium tuberculosis]], [[Listeria monocytogenes]].
    - **Viral:** [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]], [[Herpes simplex virus]], [[Varicella-zoster virus]].
    - **Fungal/Parasitic:** `Pneumocystis jirovecii pneumonia, [[Toxoplasma gondii]], [[Candida albicans]].
2.  **Defects in Humoral Immunity (`B cell defects / Antibody loss):**
    - Predisposes patients to encapsulated bacteria due to impaired `opsonization and [[Phagocytosis|phagocytosis]].
    - Common pathogens include `Streptococcus pneumoniae, [[Haemophilus influenzae]], and [[Neisseria meningitidis]].
3.  **Defective Immunological Surveillance:**
    - Loss of immune monitoring leads to an increased incidence of specific virus-driven cancers, such as [[Vascular Anomalies|Kaposi's sarcoma]] (linked to `Human herpesvirus-8) and [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]] (linked to [[Epstein-Barr virus]]).

### **Comparison: Primary vs. Secondary Immunodeficiencies**

| Feature              | [[Primary Immunodeficiencies]]                                                                                                                                           | Secondary Immunodeficiencies                                         |
| :------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------- |
| **Onset**            | Usually congenital, manifesting in infancy or early childhood                                                                                                            | Acquired later in life                                               |
| **Etiology**         | Genetic mutations or developmental defects                                                                                                                               | Environmental, infectious, iatrogenic, or metabolic factors          |
| **Prevalence**       | Rare                                                                                                                                                                     | Highly common                                                        |
| **Classic Examples** | [[DiGeorge syndrome]], Bruton's disease                                                                                                                              | `Acquired immunodeficiency syndrome` (`AIDS`)                        |
| **Reversibility**    | Generally irreversible (often requires [[Bone Marrow Examination and Biopsy\|bone marrow transplantation]] or [[Recombinant DNA technology#Gene Therapy\|gene therapy]]) | Potentially reversible if the underlying cause is removed or treated |

### **Laboratory Diagnosis and Markers**

Investigations should be tailored to identify the underlying cause of the immune defect:

- **HIV Screening:** Detection of `p24 antigen and anti-HIV [[antibodies]] via [[enzyme-linked immunosorbent assay]] ([[Enzyme-Linked Immunosorbent Assay\|ELISA]]), followed by `Western blot or [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] ([[PCR]]) confirmation.
- **Cell Counts:** Decreased `CD4+ T cell count and an altered CD4:CD8 T cell ratio (normally 2:1, inverted in AIDS).
- **Serum Protein Electrophoresis:** May reveal `hypogammaglobulinemia` (due to renal loss or malnutrition) or an abnormal monoclonal spike (in `multiple myeloma`).
- **Complete Blood Count (CBC):** Reveals generalized [[leukopenia]] or [[lymphopenia]] in patients undergoing `chemotherapy`.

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
