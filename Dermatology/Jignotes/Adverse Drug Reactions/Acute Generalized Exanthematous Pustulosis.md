---
status: pending
tags: []
subject: Dermatology
topic: Adverse Drug Reactions
up: 147
---

# Acute Generalized Exanthematous Pustulosis

### Acute Generalized Exanthematous Pustulosis (AGEP)

**Definition & Epidemiology**
Acute Generalized Exanthematous Pustulosis (AGEP), also known as toxic pustuloderma or pustular drug eruption, is a rare, severe, and typically acute cutaneous adverse drug reaction. 
*   **Incidence:** 1 to 5 cases per million individuals per year.
*   **Age:** Average onset is in the 50s (in Europe) and roughly a decade younger in regions like Israel and Taiwan. Children can also be affected. 
*   **Gender:** A strong female predominance has recently been recognized.

**Etiology and Triggers**
In over 90% of cases, medications are the inciting trigger. A trigger cannot be identified in approximately 5% of patients. 

| Trigger Category | Specific Agents / Examples |
| :--- | :--- |
| **Antibiotics** | [[Ampicillin]]/[[amoxicillin]], pristinamycin, quinolones, sulfonamide antibiotics, macrolides. |
| **Antifungals & Antimalarials** | [[Terbinafine]], hydroxychloroquine. |
| **Other Medications** | Corticosteroids, NSAIDs (especially oxicams), pseudoephedrine, terazosin, [[omeprazole]], sennoside, antiepileptics, [[imatinib]], diltiazem, and [[dapsone]]. |
| **Infections** | Bacterial and viral infections (causal association is debated). Associated with [[echinococcosis]] (hydatid disease). |
| **Environmental/Toxins** | Mercury exposure, contact sensitivity. |
| **Envenomation** | Loxosceles spider bite (brown recluse), though concomitant antibiotic use is a confounding factor. |

> **Mnemonic for common AGEP-inducing drugs:** **"PAST N' HAS"**
> **P**enicillins/Pristinamycin
> **A**ntiepileptics
> **S**ulfonamides
> **T**erbinafine
> **N**SAIDs
> **H**ydroxychloroquine
> **A**zoles/Other antifungals (or calcium channel blockers like diltiazem)
> **S**ennoside/Steroids

**Clinical Presentation**
The onset of AGEP is sudden and characteristically rapid. 
*   **Cutaneous Lesions:** The hallmark of the disease is the rapid evolution of numerous small pustules overlying a diffuse erythematous background. 
*   **Facial Involvement:** Facial edema and pustulation are highly characteristic and can clinically mimic anticonvulsant hypersensitivity syndrome (DRESS/DIHS).
*   **Severe Cutaneous Findings:** In severe cases, the eruption may be so extensive that it causes a positive [[Pemphigus Vulgaris|Nikolsky's sign]]. Widespread skin loss, purpuric atypical targets, and bullae may manifest, strongly simulating [[Stevens-Johnson syndrome]] (SJS) or [[toxic epidermal necrolysis]] (TEN). 
*   **Systemic Involvement:** Approximately 17% of patients display systemic involvement. The most common systemic complication is respiratory involvement. 

> [!warning] Diagram Alert
> clinical algorithm differentiating AGEP from Pustular Psoriasis based on history, morphology, and systemic findings

**Variant:** 
*   **Acute localized exanthematous pustulosis (ALEP):** Presents as acute acne-iform eruptions following antibiotic exposure. Its exact relationship to classical AGEP remains under investigation.

**Differential Diagnosis**
Differentiating AGEP from other acute dermatoses is critical for appropriate management.
1.  **[[Psoriasis|Pustular Psoriasis]]:** Particularly pustular psoriasis of pregnancy. Differentiation can be extremely difficult if the patient lacks characteristic psoriasis lesions elsewhere or has no personal/family history of psoriasis. 
2.  **[[Drug Reaction with Eosinophilia and Systemic Symptoms]] (DRESS):** DRESS must be suspected when severe facial edema and pustules are present. However, DRESS typically features prominent lymphadenopathy, [[Pulmonary Eosinophilia|eosinophilia]], and liver dysfunction. *Note: Recent reports suggest AGEP and DRESS syndrome may occasionally coexist*.
3.  **Stevens-Johnson syndrome (SJS) / Toxic Epidermal Necrolysis (TEN):** Approximately 1% of AGEP patients develop SJS/TEN-like skin loss and atypical targets. 
4.  **Microbial pustulosis:** Often seen in the setting of connective tissue disease, typically localizing to flexural areas with a more chronic course.

**Course and Prognosis**
AGEP is classically a self-limited course once the offending agent is discontinued.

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
