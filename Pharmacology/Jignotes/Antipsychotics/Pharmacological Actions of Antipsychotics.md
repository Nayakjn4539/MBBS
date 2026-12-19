---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 450
---

# Pharmacological Actions of Antipsychotics

### Receptor Blockade Profile
*   **Typical Antipsychotics (First-Generation):** Primarily act by blocking Dopamine D2 receptors in the mesolimbic pathway and mesocortical pathway.
*   **[[Atypical Antipsychotics]] (Second-Generation):** Possess both Serotonin 5-HT2 receptors and D2 antagonist properties. 

### Central Nervous System (CNS) Actions
*   **In Non-Psychotic Individuals:** Administration produces a state known as the **"Neuroleptic syndrome"**. It is characterized by indifference to surroundings, paucity of thought, psychomotor slowing, and emotional quietening. Spontaneous movements are minimized, and there is a tendency to fall asleep (easily arousable), but without causing slurring of speech or ataxia.
*   **In Psychotic Individuals:** 
    *   **Positive Symptoms:** Blockade of Dopamine D2 receptors diminishes positive symptoms of [[schizophrenia]] such as hallucinations, delusions, and agitation.
    *   **Negative Symptoms:** Atypical Antipsychotics are more effective at improving negative symptoms like apathy and blunted affect due to their combined Serotonin receptor blockade.

### Extrapyramidal Motor Effects (EPS)
These are motor side effects primarily caused by Dopamine D2 receptor blockade in the [[nigrostriatal pathway]].
*   **Drug-induced Parkinsonism:** Presents with rigidity, tremors, and bradykinesia.
*   **Acute Muscular Dystonias:** Bizarre muscle spasms usually involving linguo-facial muscles, leading to grimacing, tongue thrusting, [[torticollis]], or locked jaw.
*   **Akathisia:** A feeling of severe motor restlessness, apparent agitation, and the compelling desire to constantly move or pace.
*   **Tardive Dyskinesia:** A late-onset, often irreversible condition characterized by involuntary movements like facial dyskinesia, lip smacking, and tongue protrusion.
*   **Neuroleptic Malignant Syndrome (NMS):** A rare but potentially fatal reaction characterized by severe muscle rigidity, [[hyperthermia]], altered mental status, and autonomic instability (fluctuating blood pressure and heart rate).

*Mnemonic to remember the onset timeline of EPS:* **"ADAPT"**
*   **A**cute **D**ystonia (Hours to Days)
*   **A**kathisia (Days to Weeks)
*   **P**arkinsonism (Weeks to Months)
*   **T**ardive Dyskinesia (Months to Years)

> [!warning] Diagram Alert
> flowchart showing the four major dopamine pathways in the brain and the corresponding clinical effects of d2 receptor blockade

### Neuroendocrine and Metabolic Actions
*   **[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]:** By blocking dopamine in the tuberoinfundibular pathway and depressing the Adrenal Gland, antipsychotics remove the inhibitory control on [[prolactin]] secretion. This leads to galactorrhea, [[amenorrhea]], [[gynecomastia]], infertility, and [[erectile dysfunction]].
*   **Metabolic Effects:** Significant weight gain is common, particularly with Atypical Antipsychotics. They can also cause alterations in glucose and lipid profiles, increasing the risk of [[metabolic syndrome]].
*   **Thermoregulation:** Antipsychotics depress the hypothalamus, interfering with normal thermoregulatory mechanisms.

### Autonomic Nervous System (ANS) Actions
The pharmacological actions on the ANS are due to the blockade of multiple off-target receptors:
*   **Muscarinic Receptor Blockade (Anticholinergic effects):** Produces dry mouth, blurred vision (loss of visual accommodation), [[constipation]], and [[urinary retention]].
*   **Alpha-1 Adrenergic Receptor Blockade:** Leads to vasodilation, resulting in lowered blood pressure and orthostatic hypotension (postural hypotension).
*   **Histamine H1 Receptor Blockade:** Strongly contributes to sedation and weight gain.

### Antiemetic Actions
*   Most typical antipsychotics are potent antiemetics.
*   They control a wide range of drug- and disease-induced vomiting by blocking Dopamine D2 receptors in the chemoreceptor trigger zone (CTZ) of the medulla oblongata.
*   *Note:* They are highly effective for conditions like chemotherapy-induced nausea but are generally not effective for [[motion sickness]], as the dopaminergic pathway through the CTZ is not the primary mechanism involved in motion sickness.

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
