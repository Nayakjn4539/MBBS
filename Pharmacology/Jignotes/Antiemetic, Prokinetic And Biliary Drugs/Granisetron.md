---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 811
---

# Granisetron 

### Overview
Granisetron is a potent and highly selective 5-HT3 receptor antagonist primarily utilized clinically as an antiemetic agent. It is highly efficacious in managing nausea and vomiting associated with specific medical treatments and surgical procedures.

> [!warning] Diagram Alert
> Flowchart depicting the emetic reflex pathway showing 5-HT release from enterochromaffin cells, activation of vagal afferents, and stimulation of the chemoreceptor trigger zone, highlighting the exact blockade site of 5-HT3 antagonists

### Mechanism of Action
Granisetron exerts its antiemetic effects through both central and peripheral mechanisms:
*   **Peripheral Action:** Cytotoxic drugs and radiation cause tissue damage in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], leading to the release of [[serotonin]] (5-HT) from enterochromaffin cells. Granisetron blocks the 5-HT3 receptors located on the extrinsic primary afferent neurones of the [[enteric nervous system]], preventing the transmission of emetogenic signals via the vagus nerve.
*   **Central Action:** It also blocks 5-HT3 receptors located within the chemoreceptor trigger zone (CTZ) in the area postrema and the [[nucleus of the solitary tract]] (NTS) in the medulla oblongata, halting the central integration of the emetic reflex.

### Clinical Indications
Granisetron is primarily indicated for the prevention and treatment of:
1.  **Chemotherapy-induced nausea and vomiting (CINV):** Often used in combination with a corticosteroid (like [[dexamethasone]]) and/or an NK1 receptor antagonist for maximum efficacy.
2.  **Postoperative nausea and vomiting (PONV):** Used prophylactically or as rescue therapy following general anaesthesia.
3.  **Radiation-induced nausea and vomiting:** Particularly nausea secondary to upper abdominal irradiation.
4.  **Hyperemesis of pregnancy:** Used when severe nausea and vomiting fail to respond to first-line agents.

*Clinical Pearl:* Granisetron and other [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]] are **not effective** against [[motion sickness]], as the [[vestibular apparatus]] primarily relies on histamine and acetylcholine pathways rather than serotonin. 

### Pharmacokinetics and Administration
A unique advantage of Granisetron over other agents in its class is the availability of a long-acting transdermal formulation.

| Route of Administration | Formulations Available | Clinical Notes & Standard Dosages |
| :--- | :--- | :--- |
| **Intravenous (IV)** | Intravenous injection, Infusion | • **PONV:** 0.35 to 3 mg intravenously <br> • **General/Palliative (e.g., HIV care):** 10 µg/kg IV single dose <br> • Often infused over 15 minutes, starting 30 minutes before [[Chemotherapy of Multi-bacillary Leprosy\|chemotherapy]]. |
| **Oral (PO)** | Tablets, Oral solution | • **General/Palliative:** 2 mg PO single dose |
| **Transdermal** | Transdermal patch | • Applied 24 to 48 hours before chemotherapy <br> • Can be worn continuously for up to 7 days. |

### Adverse Effects
Granisetron is generally well tolerated, but patients may experience side effects typical of the 5-HT3 receptor antagonist class:
*   **Headache** (Most common)
*   **[[Constipation]]** (Due to slowed gastrointestinal transit)
*   **Dizziness**
*   **QT prolongation** (Although the risk exists across the class, ECG monitoring should be considered in high-risk patients with preexisting [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] or cardiac conduction disorders).

### Mnemonic for 5-HT3 Antagonists (The "-setron" drugs)
To remember the clinical uses of **Granisetron** (and other -setrons), think of the **CROP** of indications:
*   **C**hematherapy-induced nausea
*   **R**adiation-induced nausea
*   **O**perations (Postoperative nausea and vomiting)
*   **P**regnancy (Hyperemesis)

*(Remember: **M**otion sickness is **M**issing from the CROP!)*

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
