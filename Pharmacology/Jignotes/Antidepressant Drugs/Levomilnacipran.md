---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 508
---

# Levomilnacipran

### Classification and Overview
*   **Drug Class:** Serotonin/Norepinephrine Reuptake Inhibitors (SNRIs).
*   **Primary Category:** Typical antidepressant drugs.
*   **Related Drugs in Class:** [[Duloxetine]], [[Venlafaxine]], and [[Desvenlafaxine]].

### Mechanism of Action
*   Like other members of the SNRI class, levomilnacipran exerts its antidepressant effects by modulating neurotransmission in the [[central nervous system]] (CNS). 
*   It acts presynaptically by inhibiting the reuptake of both [[serotonin]] (5-HT) and [[norepinephrine]] (NE). 
*   By blocking these reuptake transporters, the drug prevents the clearance of these monoamines, permitting them to accumulate and remain active in the synaptic space for a longer duration.

> [!warning] Diagram Alert
> Illustration of a synapse showing Levomilnacipran blocking the SERT and NET transporters on the presynaptic neuron, resulting in an abundance of serotonin and norepinephrine neurotransmitters in the synaptic cleft

### Therapeutic Uses
Because levomilnacipran belongs to the SNRI class, it shares the broader therapeutic applications characteristic of this group:
*   **Major Depressive Disorder (MDD):** Utilized as a standard pharmacotherapy for clinical depression.
*   **Neuropathic Pain:** While non-opioid analgesics are used for nociceptive pain, neuropathic pain responds optimally to agents like SNRIs, Antidepressant Drugs (Antidepressant Drugs), and [[anticonvulsants]].
*   **Anxiety Disorders:** SNRIs generally exert a delayed but sustained beneficial effect in managing persistent conditions like generalized anxiety disorder and social anxiety.

### Adverse Effects and Toxicities
The adverse effect profile of levomilnacipran aligns with the physiological impact of elevated serotonin and norepinephrine:
*   **Central Nervous System Effects:** Insomnia is notably high, alongside dizziness and agitation.
*   **Cardiovascular/Autonomic Effects:** There is a high potential for orthostatic hypotension.
*   **Gastrointestinal Effects:** Nausea, [[constipation]], and dry mouth.
*   **Genitourinary Effects:** Serotonergic medications carry a notable risk of sexual dysfunction.
*   **Serotonin Syndrome:** A potentially fatal condition presenting with [[tachycardia]], [[Systemic hypertension|hypertension]], rigid muscles, oculonus, and [[seizures]] when serotonin levels become dangerously high.

### Significant Drug Interactions

| Co-administered Drug Class | Clinical Consequence | Management / Precaution |
| :--- | :--- | :--- |
| **Monoamine Oxidase Inhibitors (MAOIs)** | Extreme risk of fatal **serotonin syndrome** (e.g., hypertensive crisis, [[hyperthermia]]). | Absolutely contraindicated. A washout period of at least 2 weeks is strictly required between discontinuing an SNRI and initiating an MAOI. |
| **Antiplatelets / [[Aspirin (Acetyl Salicylic Acid)\|Salicylates]] / NSAIDs** | Increased risk of bleeding due to altered platelet function. | Monitor coagulation profile and observe for clinical signs of hemorrhage. |

### Mnemonic for SNRI Class Drugs
To remember the major SNRIs used in the treatment of depression (as grouped together in pharmacological texts):

**V**ery **D**epressed **L**ives **D**elighted
*   **V** = **Venlafaxine**
*   **D** = **Desvenlafaxine**
*   **L** = **Levomilnacipran**
*   **D** = **Duloxetine**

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
