---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 497
---

# Fluvoxamine

**Fluvoxamine** is a widely prescribed antidepressant belonging to the class of **[[Selective Serotonin Reuptake Inhibitors]] (SSRIs)**. It is particularly noted for its efficacy in treating specific psychiatric conditions, notably obsessive-compulsive disorder, and its unique pharmacokinetic profile involving prominent enzyme inhibition.

#### Mechanism of Action
*   **Target:** Binds to and selectively inhibits the neuronal serotonin transporter (**SERT**) located on the presynaptic nerve terminal.
*   **Effect:** Prevents the reuptake of **[[serotonin]]** (**5-hydroxytryptamine** or **5-HT**) from the [[synaptic cleft]] back into the presynaptic neuron.
*   **Result:** Enhances and prolongs serotonergic neurotransmission by increasing the concentration and dwell time of 5-HT at postsynaptic [[Serotonin#Serotonin Receptors|serotonin receptors]].

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of SSRIs blocking SERT at the presynaptic membrane and the subsequent accumulation of serotonin in the synaptic cleft

#### Clinical Indications
Fluvoxamine is utilized for a variety of psychiatric conditions:
1.  **Obsessive-Compulsive Disorder (OCD):** Fluvoxamine is considered a **drug of choice** for OCD due to excellent patient acceptability.
    *   *Note:* Treating OCD generally requires higher doses and a longer response time (typically 2 to 3 months) compared to the treatment of depression.
2.  **Major Depressive Disorder (MDD):** Effective for the treatment of typical depression.
3.  **Anxiety Disorders:** Used for the sustained treatment of generalized anxiety disorder and social phobias.
4.  **Posttraumatic Stress Disorder (PTSD)**.

#### Pharmacokinetics
*   **Duration of Action:** Fluvoxamine is a shorter-acting SSRI compared to others in its class (e.g., [[fluoxetine]]). 
*   **Metabolism:** It undergoes extensive hepatic metabolism.
*   **Dosage:** The typical therapeutic dose ranges from **50 to 200 mg/day**. Commercially available preparations include 50 mg and 100 mg tablets (e.g., FLUATOR, REVILIFE).

#### Drug Interactions (Highly Testable)
Fluvoxamine is a **potent inhibitor of hepatic microsomal enzymes**, which leads to numerous, clinically significant drug-drug interactions.
*   **[[Cytochrome P450]] Inhibition:** It strongly inhibits **CYP1A2**, **CYP2C8**, and **CYP3A3/4**.
*   **Specific Drug Elevations:** 
    *   **Alosetron:** Co-administration with fluvoxamine (50-200 mg/day) increases alosetron exposure by roughly 6-fold via CYP1A2 inhibition.
    *   **[[Lidocaine]]:** Intravenous lidocaine metabolism is inhibited, increasing the risk of lidocaine toxicity.
*   **Monoamine Oxidase Inhibitors (MAOIs):** Co-administration of fluvoxamine and MAOIs is strictly contraindicated due to the risk of precipitating **Serotonin Syndrome**. A strict washout period is required when switching between these drug classes.

#### Adverse Effects
Fluvoxamine is generally well-tolerated and lacks many of the toxicities seen with older antidepressants (like Antidepressant Drugs), but it does have specific side effects:
*   **Gastrointestinal disturbances:** Nausea is highly prevalent (rated 3+ severity) and is one of the most common complaints. [[Vomiting]] and [[Epidemiology & control of acute diarrheal disease|diarrhea]] may also occur.
*   **Sexual dysfunction:** Highly significant (rated 3+ severity) and can include delayed ejaculation, anorgasmia, and decreased libido.
*   **Central Nervous System:** It causes *less* agitation compared to fluoxetine. 
*   **Minimal/Absent Effects:** Fluvoxamine causes negligible to zero [[sedation]], anticholinergic effects (no dry mouth or [[urinary retention]]), orthostatic hypotension, weight gain, or [[cardiac arrhythmias]].

#### Fluvoxamine vs. Fluoxetine Comparison
| Feature | Fluvoxamine | Fluoxetine |
| :--- | :--- | :--- |
| **Duration of Action** | Shorter-acting | Longest-acting (due to active metabolites) |
| **Enzyme Inhibition** | Potent inhibitor of CYP1A2, CYP2C8, CYP3A3/4 | Potent inhibitor of CYP2D6 |
| **CNS Effects** | Less agitation | More agitation |

***

### 💡 Mnemonic for Fluvoxamine Features
To remember the key high-yield features of Fluvoxamine, remember **FLUVOX**:
*   **F** - **F**requent nausea (major GI side effect)
*   **L** - **L**idocaine toxicity (due to CYP inhibition)
*   **U** - **U**nwanted thoughts (Drug of choice for OCD)
*   **V** - **V**ery potent inhibitor of CYP1A2, CYP2C8, and CYP3A4
*   **O** - **O**rthostasis is absent (No orthostatic hypotension)
*   **X** - **X**-rated problems (Sexual dysfunction is highly common)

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
