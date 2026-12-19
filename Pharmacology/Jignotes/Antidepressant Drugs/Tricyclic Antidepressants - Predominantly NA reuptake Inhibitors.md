---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 491
---

# Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors

### Classification of Predominantly NA Reuptake Inhibitors
Antidepressant Drugs (TCAs) are classically divided into tertiary amines and secondary amines. The **secondary amine tricyclics** (along with some related atypical/tetracyclic agents) predominantly act as Norepinephrine Reuptake Inhibitors (NRIs) with a much lower affinity for the Serotonin Transporter (SERT). 

**Mnemonic for Predominantly NA Reuptake Inhibiting TCAs:**
**P**lease **D**o **N**ot **A**sk **M**e
*   **P**rotriptyline
*   **D**esipramine
*   **N**ortriptyline
*   **A**moxapine
*   **M**aprotiline

### Mechanism of Action
The principal mechanism involves the modulation of monoamine neurotransmission in the [[Central Nervous System]]. 

1. **Primary Action:** They bind to and block the Norepinephrine Transporter (NET) located on the presynaptic terminal of the noradrenergic neurons. This prevents the reuptake of [[Norepinephrine|Noradrenaline]] (Norepinephrine) back into the presynaptic neuron, thereby increasing its concentration and dwell time in the [[synaptic cleft]]. 
2. **Receptor Blockade (Off-Target Effects):** Like all TCAs, secondary amines lack high specificity and antagonize several other receptors, causing multiple side effects. However, secondary amines generally have a milder side-effect profile compared to tertiary amines.
   *   [[Muscarinic Receptors]] (M1)
   *   [[Histamine#Histamine Receptors|Histamine Receptors]] (H1)
   *   Alpha-1 Adrenergic Receptors
   *   Voltage-gated Sodium Channels

> [!warning] Diagram Alert
> Pre-synaptic and post-synaptic noradrenergic neuron showing the mechanism of action of secondary amine TCAs blocking the Norepinephrine Transporter (NET) and their off-target receptor blockade (M1, H1, Alpha-1)

### Pharmacological Profiles and Dosages
The following table summarizes the typical daily dosages and key characteristics of the predominantly NA-acting TCAs.

| Drug | Typical Daily Dose | Unique Pharmacological Features |
| :--- | :--- | :--- |
| **[[Desipramine]]** | 100-200 mg | Active metabolite of [[Imipramine]]; primarily inhibits NA reuptake. |
| **Nortriptyline** | 75-150 mg | Active metabolite of Amitriptyline; better tolerated in elderly; less sedation and anticholinergic effects than tertiary amines. |
| **Protriptyline** | 15-40 mg | Strong NA reuptake inhibitor; notable for lacking sedative properties and can sometimes be stimulating. |
| **[[Amoxapine]]** | 200-300 mg | Blocks Norepinephrine Reuptake and acts as a Dopamine D2 Receptor Antagonist; carries a risk of extrapyramidal symptoms and [[seizures]] in overdose. |
| **Maprotiline** | 100-150 mg | Technically a tetracyclic structure, but functions as a strong NA reuptake inhibitor. |

### Pharmacokinetics
*   **Absorption and Distribution:** Readily absorbed via the gastrointestinal tract. They are highly lipophilic, resulting in extensive tissue distribution and a large [[Volume of Distribution]]. 
*   **Metabolism:** They undergo extensive first-pass hepatic metabolism by Cytochrome P450 enzymes, predominantly CYP2D6. Notably, Desipramine and Nortriptyline are the direct active metabolites of their respective tertiary amine parents (Imipramine and Amitriptyline).
*   **Excretion:** Eliminated primarily by the kidneys as inactive metabolites over a long elimination half-life (often allowing for once-daily dosing).

### Therapeutic Uses
*   **Endogenous Depression / Major Depressive Disorder:** Used for the treatment of depression, particularly when patients have not responded to [[Selective Serotonin Reuptake Inhibitors]] (SSRIs). The therapeutic response is usually delayed by 2-4 weeks.
*   **[[Attention Deficit Hyperactivity Disorder]] (ADHD):** Agents like Nortriptyline are used as second-line or alternative treatments in children with ADHD due to their noradrenergic action.
*   **Neuropathic Pain:** While tertiary amines (like Amitriptyline) are more commonly used, secondary amines can also be utilized for chronic pain conditions.

### Adverse Drug Reactions
Adverse effects arise due to the non-specific receptor binding of TCAs. Secondary amines (NA reuptake inhibitors) produce these effects to a lesser degree than tertiary amines, but they remain clinically significant.

*   **Anticholinergic (Antimuscarinic) Effects:** Dry mouth, blurred vision, [[constipation]], and [[urinary retention]].
*   **Cardiovascular Effects:** 
    *   [[Postural hypotension]] and [[tachycardia]] (due to Alpha-1 Adrenergic Blockade).
    *   [[Cardiac arrhythmias]] (due to blockade of Voltage-gated Sodium Channels in the myocardium), making TCA overdose highly lethal.
*   **CNS Effects:** 
    *   [[Sedation]] (due to H1 Histamine Blockade), though generally less sedating than tertiary TCAs. 
    *   Lowering of the seizure threshold, which may precipitate convulsions (notably with Amoxapine and Maprotiline).
*   **Metabolic:** Weight gain.

### Drug Interactions
*   **Monoamine Oxidase Inhibitors (MAOIs):** Co-administration is strictly contraindicated. Combining TCAs with MAOIs can precipitate a fatal Hypertensive Crisis or Serotonin Syndrome. A washout period of at least 2 weeks is required when switching between these classes.
*   **CNS Depressants:** Enhances the depressive effects of Alcohol, [[Benzodiazepines]], and [[Barbiturates]].
*   **Antihypertensives:** TCAs can block the mechanism of certain antihypertensives (like Clonidine) and exacerbate orthostatic hypotension.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
