---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 479
---

# Pathophysiology of Depression

The exact pathophysiology of depression is complex and multifactorial. Current understanding revolves around several interconnected neurochemical, endocrine, and neuroplastic theories.

#### **1. The Monoamine Hypothesis**
This is the classical theory of depression, which postulates that the condition is caused by a functional deficit of monoamine neurotransmitters at certain synapses in the brain.
*   **Key Neurotransmitters Involved:**
    *   **[[Norepinephrine|Noradrenaline]] (NA):** Involved in energy, interest, and motivation.
    *   **[[Serotonin|5-Hydroxytryptamine]] (5-HT or serotonin):** Regulates mood, sleep, appetite, and impulse control.
    *   **[[Dopamine Precursor - Levodopa|Dopamine]] (DA):** Governs the reward and pleasure pathways.
*   In a healthy state, these monoamines act on [[G Proteins|G protein-coupled receptors]] to exert their antidepressive pathways. A reduction in their synaptic concentration or receptor sensitivity leads to depressive symptoms.

#### **2. Neuroendocrine and Stress Pathways (Prodepressive Pathways)**
Chronic stress is a major trigger for depression, leading to detrimental structural and functional changes in the [[central nervous system]].
*   **Hypothalamic-Pituitary-Adrenal axis (HPA axis) Hyperactivity:** Severe or prolonged stress chronically activates the HPA axis, leading to sustained elevations in glucocorticoids (cortisol).
*   **Glutamatergic Excitotoxicity:** Stress enhances the excitotoxic action of the excitatory neurotransmitter glutamate.
    *   This excitotoxicity is primarily mediated by the overactivation of NMDA receptors.
*   **Neural Apoptosis:** The toxic combination of excessive glucocorticoids and glutamate excitotoxicity switches on the expression of specific genes that promote neural apoptosis (programmed cell death).
    *   This neuronal loss and shrinkage are most prominently observed in the [[hippocampus]] and the [[prefrontal cortex]], areas critical for memory, emotion, and executive function.

#### **3. The Neurotrophic Hypothesis**
This modern theory focuses on impaired neuroplasticity and cellular resilience in the brain.
*   **Brain-Derived Neurotrophic Factor (BDNF):** BDNF is a crucial protein that supports the survival of existing neurons and encourages the growth and differentiation of new neurons and synapses.
*   **Mechanism of Action:** BDNF binds to and activates a specific kinase-linked receptor called the TrkB receptor (tropomyosin receptor kinase B).
*   **Role in Depression:** 
    *   In depression, stress and genetic vulnerability lead to a decrease in BDNF levels.
    *   Normally, activation of the TrkB receptor switches on genes that protect neurons against [[apoptosis]] and promote neurogenesis (the generation of new neurons, particularly in the dentate gyrus of the hippocampus).
    *   Effective antidepressant therapies (which increase monoamines) ultimately lead to an upregulation of BDNF, restoring neurogenesis and repairing the neural circuitry.

> [!warning] Diagram Alert
> Flowchart comparing the "Prodepressive Pathways" (Stress -> HPA axis activation -> Glutamate/NMDA excitotoxicity -> Neural apoptosis in hippocampus/prefrontal cortex) versus the "Antidepressive Pathways" (Monoamines -> BDNF release -> TrkB receptor activation -> Neurogenesis and cell survival).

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
