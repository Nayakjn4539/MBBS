---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 483
---

# Clorgyline

Clorgyline is a pharmacological agent categorized under antidepressant drugs, specifically functioning as a selective MAO-A inhibitor. While many older monoamine oxidase inhibitors (MAOIs) are non-selective, the specific targeting of the isoenzyme MAO-A makes clorgyline distinct in its mechanism and pharmacological profile within the [[central nervous system]] (CNS). 

> [!warning] Diagram Alert
> flowchart showing the mechanism of monoamine oxidase a inhibition and subsequent accumulation of biogenic amines in the synaptic cleft

#### Mechanism of Action
*   **Enzyme Target:** Clorgyline acts on [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO), which is a mitochondrial enzyme found in nerve tissues, the gut, and the liver. 
*   **Isoenzyme Specificity:** There are two isoenzyme forms of MAO: MAO-A and MAO-B. Clorgyline is a highly specific selective MAO-A inhibitor. 
*   **Neurotransmitter Preservation:** Normally, MAO acts as a "safety valve" that oxidatively deaminates and inactivates excess biogenic amines (specifically [[Norepinephrine|noradrenaline]], [[Dopamine Precursor - Levodopa\|dopamine]], and [[serotonin]]) that leak out of synaptic vesicles when the [[neuron]] is at rest. 
*   **Synaptic Accumulation:** By inhibiting MAO-A, clorgyline prevents the degradation of these neurotransmitters, allowing them to accumulate within the presynaptic neuron and subsequently leak into the synaptic space, enhancing aminergic transmission.

#### Key Pharmacological Interactions and Toxicities
The use of MAOIs like clorgyline requires strict clinical monitoring due to severe, potentially fatal drug-food and drug-drug interactions.

*   **The Cheese Reaction (Tyramine Toxicity):**
    *   Tyramine is an indirectly acting sympathomimetic amine found in aged cheeses, cured meats, red wine, and pickled fish.
    *   Normally, dietary tyramine is rapidly inactivated by MAO in the gut and liver. 
    *   In the presence of an MAOI, un-metabolized tyramine reaches the systemic circulation, causing a massive release of stored [[catecholamines]] from nerve terminals.
    *   *Clinical Presentation:* This results in a hypertensive crisis characterized by occipital headache, stiff neck, [[tachycardia]], [[cardiac arrhythmias]], [[seizures]], and potential [[Stroke and Rheumatic Heart Disease|stroke]].
    *   *Management:* The drug of choice to treat this hypertensive emergency is IV [[phentolamine]] (an alpha-adrenergic antagonist).

*   **Serotonin Syndrome:**
    *   Co-administration of an MAOI with a selective serotonin reuptake inhibitor (SSRI) or a serotonin-norepinephrine reuptake inhibitor (SNRI) leads to extreme accumulation of serotonin.
    *   *Clinical Presentation:* [[Hyperthermia]], muscle rigidity, ocular clonus, [[Sweating Mechanism|sweating]], and autonomic instability.
    *   *Management:* Discontinue the offending agents; administer [[benzodiazepines]] for agitation, and if unresponsive, administer cyproheptadine (a 5-HT2 antagonist).

#### Pharmacological Comparison of MAO Isoenzymes

| Feature | MAO-A | MAO-B |
| :--- | :--- | :--- |
| **Primary Substrates** | Serotonin (5-HT), Noradrenaline (NA) | Dopamine (DA), Phenylethylamine |
| **Tissue Distribution** | Brain, Gut, Liver, [[Placenta Functions\|Placenta]] | Brain, [[Platelets]], Liver |
| **Selective Inhibitors** | Clorgyline, [[Moclobemide]] | Selegiline |
| **Clinical Application** | Depression, Anxiety disorders | [[Parkinson's disease]] |

#### Washout Periods
Because of the potent interactions between MAOIs and other antidepressant drugs, switching therapies requires strict timing:
*   A minimum **2-week washout period** is required before starting another antidepressant class after stopping an MAOI.
*   An exception is [[fluoxetine]], which has a very long half-life and requires at least a **6-week washout period** before an MAOI can be initiated.

#### Mnemonic for MAOI Adverse Effects & Interactions
**"CASH"**
*   **C**heese reaction (Hypertensive crisis with tyramine)
*   **A**utonomic effects (Dry mouth, blurred vision, [[constipation]])
*   **S**erotonin syndrome (if combined with SSRIs)
*   **H**ypotension (Orthostatic hypotension is a common paradoxical side effect)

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
