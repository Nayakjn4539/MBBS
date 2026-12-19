---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 173
---

# Microscopic Polyangiitis

### Microscopic Polyangiitis (MPA)

Microscopic polyangiitis is a systemic, antineutrophil cytoplasmic antibody-associated small-vessel vasculitis characterized by necrotizing inflammation without clinical granulomatosis. With the advent and widespread use of ANCA serologies, the diagnosis of this condition is becoming increasingly common. 

#### Epidemiology and Disease Course
*   **Incidence Gradient:** There is a notable geographic distribution, with southern European countries demonstrating three to four times as many cases.
*   **Disease Course:** Patients may present with an acute flulike illness or experience a prolonged, insidious evolution spanning months to years, which is referred to as "slowly progressive MPA".

#### Clinical Manifestations
The clinical presentation of microscopic polyangiitis is typically multisystemic, frequently involving the kidneys, lungs, and skin.

**1. Systemic Symptoms**
*   Patients consistently present with [[fever]], weight loss, myalgias, and arthralgias.

**2. Renal Involvement**
*   The kidneys are the most commonly affected major organs, with 80% to 90% of patients developing segmental necrotizing and crescentic glomerulonephritis.

**3. Pulmonary Involvement**
*   Pulmonary involvement occurs in 25% to 65% of cases.
*   Pulmonary capillaritis is a hallmark lung finding, occurring in 12% to 29% of patients, and can be complicated by severe pulmonary hemorrhage.

**4. Dermatologic Involvement**
*   Skin lesions occur in 44% of patients and can frequently be the initial clinical manifestation of the disease. 
*   In patients who present initially with cutaneous findings, livedo is observed in two-thirds of cases.
*   **Primary Lesions:** Purpuric papules and macules are the most frequently observed morphological findings.
*   **Other Cutaneous Signs:** Include [[livedo reticularis]], retiform purpura, cutaneous ulcers, and digital ischemia.
*   Urticarial lesions are a rare presentation, documented in only about 1% of cases.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic workup for a patient presenting with palpable purpura, branching into renal and pulmonary evaluations indicative of Microscopic Polyangiitis

#### Histopathology
*   A skin biopsy is highly valuable for diagnostic confirmation.
*   Biopsies obtained from macules, papules, petechiae, or sites adjacent to [[Hemorrhagic Disorders|ecchymoses]] classically reveal a necrotizing leukocytoclastic vasculitis situated in the reticular dermis.

#### Diagnosis and Evaluation
*   Diagnosis hinges on the combination of characteristic clinical features, supportive histopathology, and positive ANCA serologies.
*   Antimyeloperoxidase antibodies (MPO-ANCA) are frequently positive and serve as a highly useful marker for tracking disease activity.
*   Therapeutic management typically mirrors that of other severe ANCA-associated vasculitides, utilizing agents such as [[rituximab]], [[cyclophosphamide]], or [[mycophenolate mofetil]] for induction and maintenance of remission.

---

### Summary Tables

**Table 1: Frequency of Organ Involvement in Microscopic Polyangiitis**

| **Organ System** | **Specific Manifestation** | **Frequency** |
| :--- | :--- | :--- |
| **Renal** | Segmental necrotizing and crescentic glomerulonephritis | 80% - 90% |
| **Pulmonary** | Broad pulmonary involvement | 25% - 65% |
| | Pulmonary capillaritis (with/without hemorrhage) | 12% - 29% |
| **Cutaneous** | Purpuric papules, macules, cutaneous ulcers | 44% |

**Table 2: Cutaneous Manifestations of Microscopic Polyangiitis**

| **Manifestation Type** | **Specific Lesions** |
| :--- | :--- |
| **Most Common** | Purpuric papules, macules |
| **Vascular/Ischemic** | Livedo reticularis, retiform purpura, digital ischemia |
| **Severe/Destructive** | Cutaneous ulcers |
| **Rare (<1%)** | Urticarial lesions |

---

### Mnemonic for Microscopic Polyangiitis

To remember the core features of Microscopic Polyangiitis, think of the **MPA** triad:
*   **M** – **M**yalgias, **M**acules, and **M**PO-ANCA marker
*   **P** – **P**ulmonary capillaritis, **P**urpura, and **P**rogressive glomerulonephritis
*   **A** – **A**rthralgias and **A**cute flulike illness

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
