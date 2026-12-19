---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 475
---
# Pathophysiology of Bipolar Disorder

### Classification and Clinical Presentation of Bipolar Disorder

[[Bipolar disorder]] is a complex mood disorder (also known as an affective disorder) characterized by cyclically alternating manic phases and depressive phases. While the exact etiology remains incompletely understood, it involves profound shifts in mood, energy, and functioning. 

| Classification Type | Key Clinical Features |
| :--- | :--- |
| **Type I** | Features full mania episodes only, or alternating episodes of both mania and depression. |
| **Type II** | Characterized by cycles of hypomania alternating with major depression, completely lacking full mania episodes. |
| **Rapid Cyclers** | Patients who experience $\ge$ 4 distinct episodes of mania or depression within a single year. |

**Clinical Manifestations:**
*   **Mania:** Presents with elation or an irritable mood, reduced sleep, hyperactivity, uncontrollable thought and speech, and potentially reckless or violent behaviour.
*   **Depression:** Manifests as deep sadness, loss of interest and pleasure, feelings of worthlessness and guilt, physical and mental slowing, melancholia, and self-destructive ideation.

---

### Pathophysiological Mechanisms

The pathophysiology of bipolar disorder is multi-factorial, heavily involving disrupted intracellular signaling, neurotransmitter imbalances, and impaired neuroplasticity.

#### 1. Intracellular Signaling and Second Messengers (The Inositol Depletion Hypothesis)
Overactivity of the phosphatidyl inositol pathway is a foundational feature in the genesis of manic symptoms.
*   Various excitatory neurotransmitters bind to Gq protein-coupled receptors in the brain, which activates the enzyme phospholipase C (PLC).
*   PLC hydrolyzes membrane lipids to generate crucial second messengers: inositol trisphosphate (IP3) and diacylglycerol (DAG).
*   This cascade triggers widespread calcium mobilization and the activation of protein kinase C (PKC), leading to cellular hyperexcitability.
*   *Therapeutic Proof:* [[Lithium]], the classic mood stabilizer, exerts its antimanic action by specifically inhibiting the enzyme inositol-1-phosphatase. This blocks the recycling of inositol, depletes cellular inositol stores, and effectively dampens this hyperactive signaling cascade. 
*   Additionally, altered glycogen synthase kinase 3 (GSK-3) signaling is heavily implicated in the disease process and is another primary molecular target for psychotropic drugs.

> [!warning] Diagram Alert
> flowchart illustrating the gq-plc-ip3-ca2+ signaling cascade and the exact site of action where lithium inhibits inositol-1-phosphatase in the neuronal cell

#### 2. Neurotransmitter and Monoamine Dysregulation
Abnormalities in monoaminesâ€”specifically [[Norepinephrine|noradrenaline]] (NA), [[Dopamine Precursor - Levodopa\|dopamine]] (DA), and [[Serotonin\|5-hydroxytryptamine]] (5-HT)â€”acting on various [[G Proteins\|G protein-coupled receptors]] play a central role in mood fluctuation.
*   **The Manic Phase:** Strongly linked to excessive dopamine transmission. The fact that dopamine D2 receptor antagonists (like haloperidol) and [[atypical antipsychotics]] can rapidly control acute mania strongly supports this dopamine hypothesis.
*   **The Depressive Phase:** Traditionally associated with a severe deficiency in these same monoaminergic pathways.

#### 3. Neurotoxicity, Stress, and Impaired Neuroplasticity
The interplay between severe stress, excitotoxicity, and neuronal death heavily contributes to the structural brain changes seen in bipolar patients.
*   **Excitotoxicity:** Chronic stress activates the hypothalamic-pituitary-adrenal axis, which in turn greatly enhances the excitotoxic actions of glutamate. Excessive glutamate acts via NMDA receptors to switch on the expression of genes that promote neural apoptosis (cell death) in the [[hippocampus]] and [[prefrontal cortex]].
*   **Loss of Neuroprotection:** Bipolar depression is associated with reduced levels of brain-derived neurotrophic factor (BDNF). Normally, BDNF binds to TrkB receptors to initiate intracellular pathways that protect neurons against apoptosis and promote neurogenesis.

#### 4. Ionic Flux and Membrane Abnormalities
The disorder is also linked to the abnormal distribution and altered fluxes of essential ions (such as [[sodium]] and [[potassium]]) across neuronal membranes.
*   Lithium ions (Li+) can partially replace body Na+ and distribute nearly equally inside and outside the cells. This ionic substitution is thought to stabilize the electrical properties of hyper-excitable brain cells.

---

### Pharmacological Correlation

The medications utilized to treat bipolar disorder directly mirror its complex pathophysiology:
*   **Mood Stabilizers:** Agents like Lithium, valproate, [[carbamazepine]], and [[lamotrigine]] effectively stabilize mood swings by modulating Na+ channels, dampening overactive secondary messenger systems (like the IP3/DAG pathway), or increasing inhibitory [[Gamma-Aminobutyric Acid|GABA]] activity.
*   **Atypical Antipsychotics:** Drugs such as [[olanzapine]], [[aripiprazole]], and [[quetiapine]] are heavily utilized in both acute mania and maintenance therapy, capitalizing on their ability to block dopamine D2 receptors and modulate 5-HT2 receptors.

> **Mnemonic for Lithium Side Effects:**
> *To remember the major complications when treating the pathophysiology of bipolar disorder with Lithium, think of a manic patient as a **HOTHEAD**:*
> *   **H** -[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] 
> *   **O** - [[Obesity]] (weight gain)
> *   **T** - Tremor (fine to coarse)
> *   **H** - [[Hypercalcemia]]
> *   **E** - [[Ebstein anomaly]] (Teratogenic effect)
> *   **A** - Acne
> *   **D** - [[Diabetes insipidus]] (Nephrogenic)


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
