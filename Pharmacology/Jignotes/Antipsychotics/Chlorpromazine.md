---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 452
---

# Chlorpromazine

### Classification
Chlorpromazine (CPZ) is a low-potency typical antipsychotic (also known as a first-generation antipsychotic or neuroleptic agent). Structurally, it belongs to the class of aliphatic phenothiazine derivatives. It is considered the prototype drug of the phenothiazines.

### Mechanism of Action
The therapeutic efficacy and adverse effect profile of chlorpromazine are directly related to its ability to antagonize multiple receptor systems in the [[central nervous system]] and periphery.

*   **Dopamine Receptor Blockade:** CPZ primarily blocks dopamine D2 receptors within the mesolimbic pathway and mesocortical pathway. This action is responsible for alleviating the positive symptoms of [[schizophrenia]] (such as hallucinations and delusions). 
*   **Pleiotropic Receptor Blockade:** Because it is a low-potency typical antipsychotic, it requires higher doses to achieve D2 blockade. This results in significant off-target blockade of other receptors, specifically:
    *   **Alpha-1 adrenergic receptors**
    *   **Muscarinic acetylcholine receptors**
    *   **H1 histamine receptors**
    *   **5-HT2 serotonin receptors** (minor)

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of chlorpromazine, showing its central blockade of D2 receptors in the mesolimbic pathway reducing psychotic symptoms, alongside its blockade of off-target receptors (Alpha-1, Muscarinic, H1) branching out to show corresponding adverse effects like hypotension, dry mouth, and sedation.

### Pharmacological Actions
*   **Central Nervous System:** In non-psychotic individuals, it produces the neuroleptic syndrome, characterized by emotional quietening, psychomotor slowing, indifference to surroundings, and a tendency to sleep (though easily arousable). In psychotic patients, it reduces agitation, aggressiveness, and corrects disturbed thought patterns without directly impairing intelligence.
*   **Antiemetic Action:** It is a potent antiemetic agent. By blocking dopamine D2 receptors in the chemoreceptor trigger zone (CTZ) of the medulla oblongata, it suppresses nausea and vomiting (note: it is ineffective for [[motion sickness]]).
*   **Autonomic Effects:** It blunts autonomic responses due to profound alpha-1 and muscarinic blockade.
*   **Temperature Regulation:** It depresses the hypothalamic thermoregulatory center, which can lead to [[hypothermia]].

### Pharmacokinetics
*   **Absorption & Bioavailability:** Oral absorption is variable. It undergoes extensive first-pass metabolism in the liver, resulting in an oral bioavailability of approximately 30%.
*   **Distribution:** It is highly lipophilic, readily crosses the Blood-Brain Barrier, and has a large [[volume of distribution]]. It is highly bound to [[plasma proteins]].
*   **Metabolism:** Extensively metabolized in the liver by the cytochrome P450 system, particularly via CYP2D6, CYP1A2, and CYP3A4 isoenzymes. 
*   **Half-life & Dosing:** It has a long elimination half-life (ranging from 20 to 24 hours up to 30 hours), which allows for once-daily dosing. The typical antipsychotic daily dose ranges from 100 to 800 mg/day.

### Therapeutic Uses
1.  **Schizophrenia and Psychotic Disorders:** Primarily used for acute and chronic management of psychosis, specifically targeting positive symptoms.
2.  **Acute Mania:** Can be used alongside mood stabilizers for rapid behavioral control.
3.  **Intractable Hiccups:** Considered a drug of choice for severe, persistent hiccups.
4.  **Nausea and [[Vomiting]]:** Used to control drug-induced and disease-induced emesis (excluding motion sickness).
5.  **Preanesthetic Medication:** Used to potentiate the effects of [[hypnotics]], [[Teratology and prescribing in pregnancy#Analgesics|analgesics]], and general anesthetics.

### Adverse Effects
The side effect profile is heavily dictated by its broad receptor-binding affinities. Because it is a low-potency agent, it has a lower risk of extrapyramidal symptoms compared to high-potency agents like haloperidol, but a much higher risk of autonomic and sedative side effects.

| Receptor Blocked | Clinical Manifestation (Side Effect) |
| :--- | :--- |
| **Dopamine D2 receptors (Nigrostriatal)** | Extrapyramidal symptoms (EPS): Parkinsonism, acute dystonia, akathisia, and tardive dyskinesia. |
| **Dopamine D2 receptors (Tuberoinfundibular)** |[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]], leading to galactorrhea, [[gynecomastia]], [[amenorrhea]], and infertility. |
| **Alpha-1 adrenergic receptors** | Orthostatic hypotension (fainting upon standing), reflex tachycardia, failure of ejaculation. |
| **[[Muscarinic receptors]]** | Anticholinergic effects: Dry mouth, blurred vision, [[constipation]], [[urinary retention]]. |
| **H1 histamine receptors** | Severe [[sedation]], weight gain. |

*   **Neuroleptic Malignant Syndrome (NMS):** A rare but life-threatening idiosyncratic reaction characterized by severe muscle rigidity, [[hyperthermia]], altered mental status, and autonomic instability. 
*   **Ocular Effects:** Chronic therapy can cause corneal deposits and lenticular deposits.
*   **Dermatological:** Can cause photosensitivity and a blue-grey skin discoloration.

### Mnemonic for Chlorpromazine Side Effects
Remember the word **"CHLOR"** to recall its broad receptor profile and effects:
*   **C**holinergic blockade (dry mouth, blurred vision, urinary retention)
*   **H**istamine blockade (sedation, weight gain)
*   **L**ow blood pressure (Alpha-1 blockade causing orthostatic hypotension)
*   **O**ther uses (antiemetic, intractable hiccups)
*   **R**igidity (Extrapyramidal symptoms from D2 blockade)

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
