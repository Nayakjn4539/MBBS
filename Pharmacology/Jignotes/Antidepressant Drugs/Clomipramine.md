---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 490
---

# Clomipramine

Clomipramine is a prominent tertiary amine member of the Antidepressant Drugs (TCAs) class. It is widely recognized for its robust efficacy in managing both depressive disorders and specific anxiety-related conditions, primarily due to its potent effects on central monoamine neurotransmission.

#### Mechanism of Action (Pharmacodynamics)
*   **Reuptake Inhibition:** Clomipramine primarily acts by inhibiting the reuptake of both [[serotonin]] (5-HT) and [[norepinephrine]] (NE) from the [[synaptic cleft]] back into the presynaptic neuron.
*   **Receptor Blockade (Off-target effects):** Like other Tricyclic Antidepressants, it non-selectively blocks several other receptors, which accounts for its extensive side-effect profile:
    *   **[[Muscarinic receptors]]**: Leads to anticholinergic effects.
    *   **Histamine H1 receptors**: Leads to [[sedation]] and weight gain.
    *   **Alpha-1 adrenergic receptors**: Leads to orthostatic hypotension.

> [!warning] Diagram Alert
> mechanism of action of clomipramine at the synaptic cleft showing inhibition of serotonin and norepinephrine reuptake transporters

#### Clinical Indications
Though newer agents like [[Selective Serotonin Reuptake Inhibitors]] (SSRIs) are often preferred due to a safer side-effect profile, Clomipramine remains highly valuable in clinical practice for several indications:
*   **Obsessive-compulsive disorder (OCD):** While SSRIs are the first-line drugs of choice due to better patient acceptability, Clomipramine is highly effective in treating OCD. It is often used when patients are refractory to SSRIs.
*   **Major depression:** Used effectively for clinical depression.
*   **[[Anaesthesia and Pain Relief#Chronic Pain|Chronic pain]]:** Prescribed for chronic pain conditions, with or without comorbid depression.

#### Pharmacokinetics and Dosing
| Parameter | Description |
| :--- | :--- |
| **Typical Daily Dose** | 25–150 mg/day (Some references recommend 100–200 mg/day). |
| **Maximum Dose** | 300 mg/day. |
| **Metabolism** | Undergoes hepatic metabolism via [[cytochrome P450]] enzymes. Its active metabolite also exhibits strong norepinephrine reuptake inhibition. |

#### Adverse Effects
Because of its multi-receptor blockade, Clomipramine presents a wide array of adverse effects, which are dose-dependent. 

| System / Receptor Blocked | Clinical Presentation | Severity / Frequency |
| :--- | :--- | :--- |
| **Muscarinic blockade** | Dry mouth, [[constipation]], blurred vision, [[urinary retention]] | High (3+) |
| **Histamine H1 blockade** | Sedation, weight gain | Moderate (2+) |
| **Alpha-1 blockade** | Orthostatic hypotension, dizziness | Moderate (2+) |
| **[[Omega-3 Fatty Acid#Cardiovascular System\|Cardiovascular system]]** | Tachycardia, [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]], conduction delays | High (3+) |
| **[[Central Nervous System]]** | Lowers the seizure threshold increasing the risk of [[seizures]] | High (3+) |
| **Reproductive System** | Sexual dysfunction (e.g., delayed ejaculation, anorgasmia) | High (3+) |

#### Drug Interactions and Toxicity
*   **Monoamine Oxidase Inhibitors (MAOIs):** Co-administration with MAOIs is strictly contraindicated due to the severe risk of fatal serotonin syndrome. A washout period of at least 2 weeks is required when switching between these classes.
*   **Central Nervous System Depressants:** Enhances the sedative effects of alcohol, [[benzodiazepines]], and other CNS depressants.
*   **Overdose:** TCA overdose is notoriously lethal. It presents with severe arrhythmias, seizures, and [[coma]]. The cornerstone of managing cardiac toxicity in TCA overdose is the administration of [[sodium bicarbonate]].

#### Funny Mnemonic for Clomipramine
To remember the key side effects and standout clinical use for Clomipramine, just remember **CLOMI**:
*   **C** - **C**ardiac effects (Arrhythmias, [[tachycardia]]) & **C**hronic pain
*   **L** - **L**ethargy (Sedation from H1 blockade)
*   **O** - **O**bsessive-Compulsive Disorder (Highly effective!)
*   **M** - **M**uscarinic blockade (dry mouth, urinary retention)
*   **I** - **I**mpotence (sexual dysfunction) & **I**ncreased weight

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
