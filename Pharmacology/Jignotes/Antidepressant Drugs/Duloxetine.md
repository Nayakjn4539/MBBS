---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 506
---

# Duloxetine

**Class:** Serotonin/norepinephrine reuptake inhibitor (SNRI). It is structurally and functionally similar to another commonly used SNRI, [[venlafaxine]].

> [!warning] Diagram Alert
> Flowchart illustrating the dual inhibition of serotonin and norepinephrine reuptake by duloxetine at the presynaptic nerve terminal and its downstream effects on pain pathways and mood regulation

#### Mechanism of Action
*   **Dual Reuptake Inhibition:** Duloxetine exerts its effects by inhibiting the reuptake of both [[serotonin]] (5-HT) and [[norepinephrine]] (NA) from the synaptic cleft, increasing their availability and enhancing monoaminergic neurotransmission in the brain and spinal cord.
*   **Receptor Selectivity:** Unlike traditional Antidepressant Drugs (TCAs), duloxetine does *not* possess significant antihistaminic activity or alpha-receptor blocking activity, which spares patients from severe sedation and postural hypotension. It does, however, possess mild antimuscarinic effects.

#### Pharmacokinetics
*   **Absorption:** It is well absorbed following oral administration.
*   **Metabolism:** It undergoes extensive hepatic metabolism mediated by microsomal enzymes.

#### Clinical Indications
While it has antidepressant efficacy comparable to TCAs, duloxetine is a highly versatile drug with major indications extending beyond psychiatric disorders:
1.  **Major Depressive Disorder:** Used as a standard treatment for endogenous depression.
2.  **Neuropathic Pain:** Recognized as a first-line drug for the management of diabetic neuropathy and other forms of chronic neuropathic pain. 
    *   *Clinical Pearl:* If monotherapy with duloxetine yields an unsatisfactory response in treating neuropathic pain, it can be successfully combined with pregabalin or [[gabapentin]].
3.  **[[Fibromyalgia]]:** Proven to be highly effective and is a primary treatment option for this widespread pain disorder.
4.  **Stress Urinary Incontinence:** Specially indicated for use in women. The drug enhances norepinephrine signaling, which subsequently increases urethral tone and reduces accidental leakage.
5.  **Panic Disorder:** Effectively used for the maintenance therapy of panic attacks.

> **Mnemonic for the Clinical Uses of Duloxetine: D-U-L-O-X**
> *   **D** - **D**epression & **D**iabetic neuropathy
> *   **U** - **U**rinary incontinence (stress-type)
> *   **L** - **L**ong-term maintenance for panic disorder
> *   **O** - **O**uch! (Pain disorders like Fibromyalgia)
> *   **X** - **X**-tra pain relief when combined with Pregabalin

#### Adverse Effects
The adverse effect profile of duloxetine is generally considered milder than that of older antidepressants, particularly concerning gastrointestinal side effects and sexual dysfunction.
*   **Central Nervous System:** It can be mildly sedating, but paradoxically, agitation and insomnia can occur in a few patients.
*   **Cardiovascular:** Can trigger a rise in [[blood pressure]] (BP) in a subset of patients due to its noradrenergic effects.
*   **Autonomic:** May cause mild antimuscarinic effects (e.g., dry mouth).

#### Dosage and Formulations
*   **Standard Dose:** 30–80 mg/day.
*   **Common Brand Names:** 
    *   CYMBALTA (available as 20, 30, 60 mg tablets).
    *   DULIFE, DELOK, DULANE (available as 20, 30, 40 mg capsules).

#### Summary of Key Drug Features

| Feature | Details |
| :--- | :--- |
| **Drug Category** | Serotonin-norepinephrine reuptake inhibitor (SNRI) |
| **Primary Metabolism** | Hepatic microsomal enzymes |
| **Advantage over TCAs** | Lacks significant alpha blocker or antihistaminic side effects |
| **First-line Therapy** | Diabetic neuropathy and fibromyalgia |
| **Unique Mechanism Use** | Increases urethral tone to treat stress urinary incontinence |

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
