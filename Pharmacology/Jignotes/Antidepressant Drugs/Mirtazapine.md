---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 512
---

# Mirtazapine

#### Classification
Mirtazapine is classified as an Atypical antidepressant. More specifically, it belongs to a unique pharmacological class known as NaSSA (Noradrenergic and specific serotonergic antidepressants). 

#### Mechanism of Action
The exact mechanism of action of mirtazapine is unique compared to traditional reuptake inhibitors like SSRIs or Antidepressant Drugs. It acts via multiple receptor blockades:
*   **Alpha-2 Antagonism:** It blocks central presynaptic alpha-2 adrenergic autoreceptors (on noradrenergic neurons) and alpha-2 adrenergic heteroreceptors (on serotonergic neurons). This dual blockade removes inhibitory feedback, markedly enhancing the release of both [[norepinephrine]] (NE) and [[serotonin]] (5-HT) into the synaptic cleft. 
*   **Selective 5-HT Receptor Antagonism:** It potently blocks postsynaptic 5-HT2 receptors and 5-HT3 receptors. By blocking these, it forces the increased synaptic serotonin to selectively stimulate 5-HT1 receptors, which are primarily responsible for the antidepressant and anxiolytic effects, while avoiding the adverse effects typically mediated by 5-HT2 (e.g., sexual dysfunction, insomnia) and 5-HT3 (e.g., nausea, gastrointestinal upset).
*   **H1 Histamine Antagonism:** It acts as a potent antagonist at central H1 histamine receptors, which is responsible for its prominent [[sedation]] and appetite-stimulating effects.
*   **Other Receptors:** It has mild antimuscarinic activity and practically no antidopaminergic activity. 

> [!warning] Diagram Alert
> Flowchart demonstrating mirtazapine blocking presynaptic alpha-2 receptors leading to increased NE and 5-HT release, alongside the blockade of 5-HT2 and 5-HT3 redirecting serotonin transmission solely through the 5-HT1 receptor.

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Oral |
| **Half-Life (t½)** | Approximately 16 hours |
| **Metabolism** | Hepatic, primarily mediated by CYP2D6 enzymes |
| **Standard Dosing** | 15–45 mg/day |
| **Timing of Dose** | Typically administered once daily at bedtime due to its strong sedative properties |

#### Clinical Indications
*   **Major Depressive Disorder (MDD):** Offers efficacy comparable to Antidepressant Drugs (TCAs) in both mild and severe depression.
*   **Depression with Insomnia:** Given its potent sedative effects, it is an excellent choice for patients whose depression presents with prominent sleep disturbances.
*   **Depression with Anorexia or Severe Weight Loss:** Useful in patients who need to gain weight, particularly the elderly or medically compromised. 
*   **Alternative to SSRIs/SNRIs:** Often utilized when patients experience intolerable sexual dysfunction from other antidepressant classes.
*   **Generalized Anxiety Disorder:** Can be used as an adjunct or alternative therapy.

#### Adverse Effects
The adverse effect profile of mirtazapine is heavily influenced by its receptor affinities:
*   **Sedation and Somnolence:** Highly sedating due to intense H1 histamine receptor blockade. (Interestingly, lower doses tend to be more sedating than higher doses because higher doses recruit more norepinephrine transmission, which offsets the antihistamine sedation).
*   **Weight Gain and Increased Appetite:** A very frequent complaint, making it a primary reason for drug discontinuation in otherwise healthy overweight patients. Sometimes associated with obesity and [[metabolic syndrome]] changes. 
*   **Autonomic Effects:** Can cause mild dry mouth, sweating, and tremors. 
*   **Orthostatic Hypotension:** Can occur, though less prominent than with TCAs.
*   **Absence of Sexual Side Effects:** Unlike SSRIs, it essentially has a zero incidence of [[erectile dysfunction]], anorgasmia, or delayed ejaculation due to its blockade of 5-HT2 receptors.

#### Mnemonic for Mirtazapine
Remember the key features of mirtazapine using the acronym **MIRT**:
*   **M** - **M**eals are increased (causes intense appetite and weight gain)
*   **I** - **I**nsomnia relief (potent sedation, given at night)
*   **R** - **R**elease of NE and 5-HT is increased (via alpha-2 blockade)
*   **T** - **T**olerable sexually (Zero sexual dysfunction)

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
