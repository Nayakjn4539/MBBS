---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 505
---

# Desvenlafaxine

> [!warning] Diagram Alert
> Flowchart illustrating the hepatic metabolism of venlafaxine into its active metabolite, desvenlafaxine

#### Classification and Overview
*   **Drug Class:** Desvenlafaxine is classified as a serotonin/norepinephrine reuptake inhibitor (SNRI). 
*   **Chemical Relationship:** It is the primary active metabolite of another well-known SNRI, [[venlafaxine]]. Chemically, it is referred to as desmethylvenlafaxine.

#### Mechanism of Action
*   As an SNRI, desvenlafaxine exerts its effects by inhibiting the neuronal reuptake of both [[serotonin]] and [[norepinephrine]].
*   This inhibition increases the levels of these monoamine neurotransmitters in the synaptic cleft, which mediates its clinical antidepressant actions.

#### Clinical Uses
*   **Primary Indication:** It is utilized primarily for the management of depression and major depressive disorder.
*   Its overall therapeutic actions and clinical applications are highly similar to those of its parent drug, venlafaxine.

#### Adverse Effects
Desvenlafaxine shares a side effect profile that closely mirrors other SNRIs and venlafaxine. Notable side effects associated with this class include:
*   **Central Nervous System:** Insomnia.
*   **Cardiovascular:** Potential for orthostatic hypotension.

#### Dosage and Preparations
The following table summarizes the standard dosing and commercial availability of desvenlafaxine:

| Parameter | Details |
| :--- | :--- |
| **Typical Dose** | 50–100 mg/day. |
| **Route of Administration** | Oral. |
| **Formulations** | Available as 50 mg and 100 mg tablets. |
| **Common Trade Names** | D-VENIz, NEWVEN, VENz-OD. |

#### Mnemonic for Desvenlafaxine
Remember the word **DES**:
*   **D** – **D**esmethylvenlafaxine (It is the active metabolite of venlafaxine).
*   **E** – **E**levates
*   **S** – **S**erotonin and Norepinephrine (Mechanism of action as an SNRI).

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
