---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 457
---

# Butyrophenones

### Overview of Butyrophenones

Butyrophenones are a chemical class of high-potency first-generation antipsychotics (also known as typical antipsychotics). These agents are structurally distinct from phenothiazines but share a similar core mechanism of action. 

*   **Major Drugs in the Class:** Haloperidol, [[Droperidol]], and Trifluperidol.
*   **Target Profile:** They are characterized by their strong affinity for dopamine receptors, making them highly effective for certain psychiatric and medical conditions, but also predisposing patients to significant motor side effects.

---

### Mechanism of Action

*   **Primary Action:** Butyrophenones act primarily as potent antagonists at dopamine D2 receptors within the [[central nervous system]]. 
*   **Psychiatric Efficacy:** By blocking D2 receptors in the [[limbic system]] and mesocortical areas, they effectively reduce the positive symptoms of [[schizophrenia]] (such as delusions and hallucinations).
*   **Antiemetic Effect:** They block dopamine receptors in the chemoreceptor trigger zone (CTZ) located in the medulla oblongata, which provides them with powerful antiemetic properties.

> [!warning] Diagram Alert
> Flowchart illustrating the dopaminergic pathways in the brain (mesolimbic, mesocortical, nigrostriatal, and tuberoinfundibular) and showing where butyrophenones exert their therapeutic vs. adverse effects

---

### Pharmacokinetics and Administration

*   **Routes of Administration:** Can be administered orally, intramuscularly (IM), or intravenously (IV). IM absorption provides rapid onset, which is highly valuable in acute psychiatric emergencies.
*   **Depot Formulations:** Long-acting injectable (LAI) formulations, such as haloperidol decanoate, are administered via deep IM injection. These slowly release the drug over 2 to 4 weeks, significantly improving compliance in outpatients who are nonadherent to oral medications.
*   **Metabolism:** They undergo extensive hepatic metabolism via the cytochrome P450 system.

---

### Clinical Uses

Butyrophenones have a wide range of psychiatric and non-psychiatric applications:

1.  **Psychotic Disorders:** Management of schizophrenia and acute psychotic states.
2.  **Acute Agitation and Mania:** Used for the rapid control of acute mania and severe agitation (often given via IM injection for rapid behavioral control).
3.  **Delirium / Organic Brain Syndromes:** Preferred agents for managing psychotic features in [[Vascular Dementia|dementia]] and delirium because they lack the strong anticholinergic properties that can worsen confusion (unlike low-potency phenothiazines).
4.  **Nausea and Vomiting:** 
    *   **Droperidol** is commonly used for the prophylaxis and treatment of postoperative nausea and vomiting (PONV).
    *   **Haloperidol** is utilized off-label for cannabinoid hyperemesis syndrome and as an adjunctive antiemetic in [[Ovarian Cancer#Palliative Care|palliative care]].
5.  **Anesthesia (Neuroleptanalgesia):** A fixed-dose combination of Droperidol (2.5 mg) and the potent opioid [[Fentanyl]] (0.05 mg) is used intravenously to produce neuroleptanalgesia—a state of deep sedation, intense [[analgesia]], and emotional detachment without total loss of consciousness.

---

### Comparison of Key Butyrophenones

| Feature | Haloperidol | Droperidol |
| :--- | :--- | :--- |
| **Primary Indication** | Schizophrenia, acute mania, agitation, delirium | Postoperative nausea and vomiting, neuroleptanalgesia |
| **Formulations** | Oral, IM, IV, Depot (Decanoate) | IM, IV |
| **Special Warnings** | High risk of extrapyramidal symptoms | Black box warning for QT prolongation |

---

### Adverse Effects and Toxicity

Because they are high-potency D2 antagonists, butyrophenones have a very high risk of inducing extrapyramidal symptoms (EPS). However, they are less sedating and cause less orthostatic hypotension than low-potency typical antipsychotics.

#### 1. Extrapyramidal Symptoms (EPS)
*   **Acute Dystonia:** Bizarre, painful muscle spasms (e.g., torticollis, linguo-facial grimacing, oculogyric crisis) occurring within hours to days. **Treatment:** Central anticholinergic drugs (e.g., IM [[promethazine]], [[diphenhydramine]], or benztropine).
*   **Akathisia:** Severe motor restlessness and a compelling urge to move, typically appearing within 1 to 8 weeks. **Treatment:** Dose reduction, beta blockers (e.g., propranolol), or [[benzodiazepines]] (e.g., clonazepam, [[Anticonvulsants#Diazepam|diazepam]]).
*   **Parkinsonism:** Drug-induced tremor, rigidity, and bradykinesia. **Treatment:** Central anticholinergic agents like trihexyphenidyl.
*   **Tardive Dyskinesia:** A late-onset (months to years), potentially irreversible complication featuring purposeless, repetitive movements (e.g., lip-smacking, tongue protrusion). **Treatment:** Discontinue offending agent if possible; manage with VMAT2 inhibitors such as valbenazine or deutetrabenazine.

> **Mnemonic for EPS Timeline: ADAPT**
> **A**cute **D**ystonia (hours to days)
> **A**kathisia (days to weeks)
> **P**arkinsonism (weeks to months)
> **T**ardive Dyskinesia (months to years)

#### 2. Neuroleptic Malignant Syndrome (NMS)
A rare but highly lethal reaction characterized by severe muscle rigidity, [[hyperthermia]], altered consciousness, and autonomic instability (fluctuating BP and heart rate).
*   **Treatment:** Immediate withdrawal of the antipsychotic, supportive care, and administration of dantrolene (a muscle relaxant) or [[bromocriptine]] (a dopamine agonist).

#### 3. Endocrine and Metabolic Effects
Blockade of D2 receptors in the tuberoinfundibular pathway removes the inhibitory tone on the pituitary, leading to [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]. This manifests clinically as galactorrhea, [[amenorrhea]], [[gynecomastia]], and impotence. 

#### 4. Cardiovascular Toxicity
Both Haloperidol and Droperidol carry a significant risk of QT prolongation on the ECG, which can precipitate life-threatening [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]] such as Torsades de pointes.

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
