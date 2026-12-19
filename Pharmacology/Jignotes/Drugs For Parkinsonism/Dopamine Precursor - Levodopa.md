---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 434
---

# Dopamine Precursor - Levodopa

### [[Dopamine Precursor - Levodopa|Levodopa]] (L-DOPA)
*   Levodopa is the most effective symptomatic therapy for the treatment of [[Parkinson's disease]]. 
*   It is a pharmacologically inert metabolic precursor of dopamine.

### Mechanism of Action
*   In Parkinson's disease, the degeneration of dopaminergic neurons in the [[substantia nigra]] leads to a severe deficiency of dopamine in the striatum.
*   **Why not administer Dopamine directly?** Exogenously administered dopamine has no therapeutic value because it is highly polar and does not cross the Blood-Brain Barrier (Blood-Brain Barrier).
*   **Action of Levodopa:**
    *   Levodopa is an amino acid precursor that actively crosses the BBB via an amino acid carrier-mediated transport system.
    *   Once inside the [[central nervous system]] (CNS), it is taken up by the surviving nigrostriatal neurons.
    *   Within the neurons, it is decarboxylated into active dopamine by the enzyme dopa decarboxylase (also known as aromatic L-amino acid decarboxylase).
    *   The newly synthesized dopamine restores dopaminergic neurotransmission by interacting with D2 receptors in the [[basal ganglia]].

> [!warning] Diagram Alert
> Flowchart showing the absorption of Levodopa, its transport across the blood-brain barrier via amino acid carriers, and its intracellular conversion to Dopamine by dopa decarboxylase in the striatum.

### Pharmacokinetics
*   **Absorption:** Rapidly absorbed from the gastrointestinal tract. It competes with dietary neutral amino acids for absorption in the gut and for active transport across the BBB.
*   **Metabolism:** Levodopa undergoes extensive first-pass metabolism. When administered alone, roughly 97-98% is converted to dopamine in peripheral tissues by peripheral dopa decarboxylase.
*   **Distribution:** Because of massive peripheral conversion, only a tiny fraction (1-3%) of the administered dose actually reaches the brain.
*   **Half-life:** It has a very short plasma half-life of 1 to 2 hours.

### Role of [[Periphaeral Decarboxylase Inhibitors#Peripheral Decarboxylase Inhibitors|Peripheral Decarboxylase Inhibitors]]
*   To prevent extensive peripheral breakdown, Levodopa is almost always administered in a fixed-dose combination with a peripheral decarboxylase inhibitor such as Carbidopa or Benserazide.
*   These inhibitors are highly ionized and **do not cross the BBB**, meaning they exclusively inhibit peripheral dopa decarboxylase without affecting the conversion of Levodopa to dopamine within the brain.
*   **Advantages of the Combination:**
    *   **Increased CNS Availability:** Markedly increases the amount of Levodopa that reaches the brain.
    *   **Dose Reduction:** Allows for a significant reduction (up to 75%) in the total daily dose of Levodopa required.
    *   **Decreased Peripheral Toxicity:** Diminishes the peripheral formation of dopamine, drastically reducing side effects like nausea, vomiting, and [[cardiac arrhythmias]].

### Adverse Effects
The adverse effects of Levodopa are predominantly dose-related and can be classified into early (short-term) and late (long-term) complications.

**Early / Short-Term Effects**
*   **Gastrointestinal:** Nausea, vomiting, and anorexia are nearly universal at the initiation of therapy due to stimulation of the chemoreceptor trigger zone (tolerance usually develops).
*   **Cardiovascular:** [[Postural hypotension]] (often asymptomatic) and cardiac arrhythmias (due to peripheral catecholamine buildup).
*   **Other:** Alterations in taste sensation.

**Late / Long-Term Effects**
*   **Dyskinesias (Abnormal Movements):** Manifest as facial tics, grimacing, tongue thrusting, and choreoathetoid movements of the limbs. They appear in almost all patients after a few years of therapy. No tolerance develops, but they respond to dose reduction or the addition of [[Amantadine]].
*   **Behavioral and Psychological Effects:** Manifest as mild anxiety, insomnia, nightmares, confusion, or frank psychosis and hallucinations. This is attributed to excessive dopamine action in the [[limbic system]].
*   **Motor Fluctuations:** As the disease progresses and neuronal storage capacity for dopamine is lost, therapeutic response becomes erratic.
    *   **"Wearing-off" effect:** End-of-dose deterioration where symptoms return before the next scheduled dose.
    *   **"On-off" phenomenon:** Rapid, unpredictable shifts between periods of good motor control ("on") and severe parkinsonian disability ("off").

**Mnemonic for Levodopa Side Effects:**
**DOPA**
*   **D** - **D**yskinesias
*   **O** - **O**rthostatic hypotension / **O**n-off phenomenon
*   **P** - **P**sychosis
*   **A** - **A**rrhythmias / **A**ngle-closure glaucoma 

### Drug Interactions
*   **[[Vitamin B6|Pyridoxine]] (Vitamin B6):** Acts as a necessary cofactor for dopa decarboxylase. When Levodopa is given without a decarboxylase inhibitor, pyridoxine drastically accelerates its peripheral breakdown, abolishing its therapeutic effect.
*   **Antipsychotics (e.g., Phenothiazines, [[Butyrophenones]]):** These drugs potently block central dopamine receptors, directly reversing the antiparkinsonian effects of Levodopa. 
*   **Nonselective MAO Inhibitors (e.g., Phenelzine):** Prevent the degradation of peripherally synthesized [[catecholamines]], which can precipitate a fatal hypertensive crisis.
*   **[[Domperidone]]:** A D2 receptor antagonist that blocks the chemoreceptor trigger zone to alleviate Levodopa-induced nausea. Because it does not cross the BBB, it safely controls vomiting without compromising central antiparkinsonian efficacy.

### Contraindications
*   **Absolute Contraindications:**
    *   **Psychosis or [[Schizophrenia]]:** Dopamine augmentation will severely exacerbate psychotic symptoms.
    *   **Concurrent use of Nonselective MAO Inhibitors**.
*   **Relative Contraindications:**
    *   **[[Angle closure glaucoma]]:** Levodopa-induced mydriasis can precipitate an acute attack.
    *   **[[Peptic ulcer disease]]:** Increased risk of gastrointestinal bleeding.
    *   **[[Melanoma]]:** Levodopa is a precursor for melanin synthesis and may theoretically worsen malignant melanoma.
    *   **[[Ischemic heart disease]]:** Caution is required due to the risk of precipitating cardiac arrhythmias or exacerbating angina.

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
