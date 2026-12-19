---
status: pending
tags: []
subject: Dermatology
topic: Oral Diseases
up: 312
---

# Cyclic Neutropenia

Cyclic neutropenia (also known as periodic neutropenia) is a rare genetic hematologic disorder characterized by regular, recurrent episodes of abnormally low levels of neutrophils in the peripheral blood. Because neutrophils are critical for immune defense, this cyclical depletion leads to recurrent systemic, mucocutaneous, and specifically severe oral manifestations.

#### Etiology and Pathogenesis
*   **Genetic Mutation:** The disease is caused by a germline mutation in the ELANE gene, which encodes the enzyme neutrophil elastase. 
*   **Inheritance Pattern:** It is primarily inherited as an autosomal dominant trait, although sporadic (de novo) cases occur frequently.
*   **Mechanism:** The defect in neutrophil elastase is thought to trigger accelerated [[apoptosis]] (programmed cell death) of bone marrow progenitor cells. This premature destruction halts the steady production of neutrophils, resulting in regular intervals where peripheral neutrophils drastically drop or completely disappear.
*   **Associated Immunodeficiency:** Some cases have been reported in association with agammaglobulinemia.

> [!warning] Diagram Alert
> flowchart illustrating the 21 day pathophysiological cycle of bone marrow progenitor cell apoptosis leading to a 5 to 8 day period of severe peripheral neutropenia followed by spontaneous recovery

#### The Neutropenic Cycle
The clinical timeline of the disease follows a highly predictable rhythm:
*   **Cycle Duration:** The complete cycle typically repeats every **21 days**, though it can range from 12 to 30 days.
*   **Neutropenic Phase:** The phase of profound [[neutropenia]] lasts for **5 to 8 days**. During this window, the patient is highly vulnerable to opportunistic infections and mucosal breakdown.

#### Clinical Manifestations

**Oral Manifestations (Hallmark Features)**
Oral disease is often the most prominent and distressing aspect for the patient, flaring specifically during the neutropenic phase.
*   **Mouth ulcerations:** Patients develop severe, painful ulcers, often with extensive involvement of the buccal mucosa.
*   **Ulcer Morphology:** The ulcers are irregularly outlined and characteristically covered by a grayish white necrotic slough.
*   **Dental Discoloration:** The anterior teeth may exhibit a distinctive grayish brown discoloration.
*   **Periodontal Disease:** Chronic recurrent attacks lead to periodontitis and premature alveolar bone loss.

**Systemic and Cutaneous Manifestations**
*   **Systemic Symptoms:** The onset of the neutropenic phase is commonly accompanied by [[fever]] and malaise.
*   **Opportunistic Cutaneous Infections:** During the 5-8 day nadir, patients frequently develop skin infections including [[abscesses]], [[furuncles]], pyomyositis, and [[cellulitis]].
*   **Severe Complications:** Noma (cancrum oris), a rapidly progressive gangrenous infection of the oral and facial tissues, can occur.
*   **Reactive Dermatoses:** Episodes of [[urticaria]] and [[erythema multiforme]] have also been reported in these patients.

#### Diagnostic Mnemonic
To easily remember the features of Cyclic Neutropenia, use the mnemonic **PERIODIC**:
*   **P**eriodontitis & premature bone loss
*   **E**LANE gene mutation
*   **R**ecurrent fevers
*   **I**ntervals of 21 days
*   **O**ral ulcers (with grayish white slough)
*   **D**ecreased neutrophils (for 5-8 days)
*   **I**nfections (opportunistic cutaneous)
*   **C**oloration changes (grayish brown anterior teeth)

#### Differential Diagnosis: Cyclic vs. Severe Congenital Neutropenia
It is critical to distinguish cyclic neutropenia from severe congenital neutropenia, as both are caused by mutations in the exact same gene but have vastly different prognostic implications.

| Feature | Cyclic Neutropenia | Severe Congenital Neutropenia |
| :--- | :--- | :--- |
| **Genetic Cause** | ELANE gene mutation | ELANE gene mutation (at a different specific site) |
| **Neutrophil Pattern** | Fluctuates periodically (every ~21 days) | Persistently and severely low |
| **Malignancy Risk** | **Does not** predispose to leukemia | Strongly predisposes to myelodysplasia and acute myelogenous leukemia |
| **Primary Clinical Focus** | Recurrent mouth ulcerations, periodontitis, and skin infections | Severe, life-threatening systemic bacterial infections |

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
