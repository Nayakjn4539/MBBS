---
status: pending
tags: []
subject: Pharmacology
topic: Serotonin (5-Hydroxytryptamine)
up: 134
---
# 5-HT Receptor Antagonists

### Classification of 5-HT Receptor Antagonists

[[Serotonin]] (5-hydroxytryptamine or 5-HT) exerts its physiological effects through multiple receptor families. Most 5-HT receptors are [[G Proteins|G protein-coupled receptors]] (GPCRs), with the notable exception of the [[5-HT receptors and signaling mechanisms#5-HT3 Receptor|5-HT3 receptor]], which is a ligand-gated cation channel. 5-HT receptor antagonists are clinically crucial for treating conditions such as [[migraine]], emesis (nausea and vomiting), [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]], and serotonin syndrome. 

> [!warning] Diagram Alert
> Flowchart illustrating the major 5-HT receptor subtypes (5-HT2, 5-HT3) and their respective antagonist drugs mapping to their target organ effects

---

### 5-HT2 Receptor Antagonists

The 5-HT2 receptors (specifically 5-HT2A, 5-HT2B, and 5-HT2C) are linked to phospholipase C and mediate [[smooth muscle contraction]] and [[Platelets|platelet aggregation]]. 

*   **Cyproheptadine**
    *   **Mechanism:** Blocks 5-HT2A receptors, H1 histamine receptors, and [[muscarinic receptors]].
    *   **Clinical Uses:** Primarily used as the antidote to treat serotonin syndrome. It is also used to manage carcinoid syndrome, severe allergies, and acts as an appetite stimulant.
*   **Ketanserin**
    *   **Mechanism:** A selective 5-HT2A antagonist that also blocks alpha-1 adrenergic receptors.
    *   **Clinical Uses:** Prevents platelet aggregation and induces vasodilatation, making it occasionally useful in carcinoid syndrome and [[Systemic hypertension|hypertension]].
*   **Methysergide**
    *   **Mechanism:** Acts as an antagonist/partial agonist at 5-HT2A receptors and 5-HT2C receptors.
    *   **Clinical Uses:** Historically used for migraine prophylaxis and carcinoid syndrome. 
    *   **Adverse Effects:** Its clinical use is now extremely limited or obsolete because it causes severe complications such as retroperitoneal fibrosis and mediastinal fibrosis.
*   **[[Atypical Antipsychotics]]**
    *   **Mechanism:** Drugs like [[clozapine]], [[risperidone]], and [[olanzapine]] exert potent 5-HT2A antagonist properties alongside their primary dopamine D2 receptor blockade.
    *   **Clinical Uses:** Management of [[schizophrenia]] and [[bipolar disorder]].

---

### [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 Receptor Antagonists]]

The 5-HT3 receptor is the only serotonin receptor that functions as a ligand-gated ion channel. It is widely distributed in the central and peripheral nervous systems.

*   **Drugs:** [[Ondansetron]], [[granisetron]], and [[palonosetron]].
*   **Mechanism of Action:** They competitively block 5-HT3 receptors centrally in the chemoreceptor trigger zone (CTZ) and the nucleus tractus solitarius (NTS) in the medulla. Peripherally, they block receptors on vagal nerve terminals in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Clinical Uses:** They are highly efficacious antiemetic agents and are considered the drugs of choice for the prevention and treatment of chemotherapy-induced nausea and vomiting and postoperative nausea and vomiting.
*   **Adverse Effects:** Generally well tolerated. Minor adverse effects include headache and gastrointestinal disturbances.

> **Mnemonic for 5-HT3 Antagonists:** 
> Remember **"-SETRON"** 
> They **SET** the **RON**g (wrong) feelings of nausea straight! (Ondan**setron**, Grani**setron**).

---

### [[Ergot Alkaloids]] (Mixed Action)

These are complex bioactive compounds derived from the fungus *Claviceps purpurea*.

*   **Drugs:** Ergotamine and dihydroergotamine.
*   **Mechanism:** They possess complex partial agonist and antagonist actions at 5-HT1 receptors, 5-HT2 receptors, alpha-adrenergic receptors, and dopaminergic receptors.
*   **Clinical Uses:** Approved for the treatment of acute migraine headaches. Ergometrine (Ergonovine) is specifically utilized as a uterotonic agent in [[postpartum hemorrhage]] due to its ability to induce myometrial contraction.
*   **Adverse Effects:** They are potent vasoconstrictors and can cause nausea and rebound headaches. 
*   **Contraindications:** Strictly contraindicated in patients with [[angina pectoris]], peripheral vascular disease, and during pregnancy because they can cause [[gangrene]], fetal distress, and miscarriage.

---

### Summary Table of 5-HT Receptor Antagonists

| Drug Class / Agent | Primary Receptor Target | Major Clinical Indications | Notable Adverse Effects / Notes |
| :--- | :--- | :--- | :--- |
| **Cyproheptadine** | 5-HT2A, H1, Muscarinic | Serotonin syndrome, Carcinoid syndrome | Drowsiness, anticholinergic effects |
| **Methysergide** | 5-HT2A/2C | Migraine prophylaxis | Retroperitoneal fibrosis |
| **Atypical antipsychotics** | 5-HT2A, D2 | Schizophrenia | Weight gain, metabolic syndrome |
| **Ondansetron / Granisetron** | 5-HT3 | Chemotherapy-induced emesis, Postoperative nausea | Headache, minor gastrointestinal disturbances |
| **Ergotamine** | 5-HT1 / 5-HT2 (Partial agonist/antagonist) | Acute migraine | Severe vasoconstriction, contraindicated in pregnancy |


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
