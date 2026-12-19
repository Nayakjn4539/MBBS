---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 540
---

# Fentanyl

Fentanyl is a highly potent synthetic opioid analgesic that is chemically related to [[pethidine]] (also known as meperidine). It is a quintessential drug in anesthesia and pain management, renowned for its rapid onset and intense analgesic properties.

### Mechanism of Action
*   **Receptor Activity:** Fentanyl acts primarily as a full mu-opioid receptor agonist in the [[central nervous system]] (CNS) to modulate pain perception.
*   **Potency:** It is approximately 80 to 100 times more potent than [[morphine]].
*   **Analogues:** Related synthetic congeners include alfentanil, sufentanil, and remifentanil, which share similar pharmacological profiles but differ in pharmacokinetic speeds. Illicit analogues like carfentanil are up to 10,000 times more potent than morphine.

> [!warning] Diagram Alert
> Illustration of the mu-opioid receptor activation by Fentanyl in the central nervous system, showing the consequent reduction in pain signal transmission

### Pharmacokinetics
*   **Lipophilicity:** It is highly lipophilic, which allows for rapid penetration into the central nervous system and explains its rapid onset of action.
*   **Duration:** The duration of action is notably short (15 to 30 minutes) when given parenterally, as the drug rapidly redistributes away from the CNS into other tissues.
*   **Protein Binding:** Fentanyl exhibits the highest plasma protein binding capacity among commonly used opioids (approximately 90%).
*   **Metabolism:** It is primarily metabolized into inactive metabolites in the liver by the cytochrome P450 isoenzyme CYP 3A4. 
*   **Drug Interactions:** Co-administration with drugs that inhibit CYP 3A4 can significantly potentiate the clinical effects and toxicity of fentanyl.

### Clinical Uses and Routes of Administration

| Route of Administration | Clinical Indications & Notes |
| :--- | :--- |
| **Intravenous (IV)** | Used widely in general anesthesia for its analgesic and sedative effects. It is preferred for patients undergoing cardiovascular surgery or with poor cardiac function because it has minimal myocardial depressant effects and does not induce [[histamine]] release. |
| **Epidural / Intrathecal** | Combined with local anesthetics (e.g., bupivacaine) to provide regional analgesia for labor and postoperative pain. |
| **Transmucosal / Nasal** | Fast-acting formulations (lozenges, lollipops, nasal sprays) are highly effective for managing cancer-related breakthrough pain in opioid-tolerant patients. |
| **Transdermal (Patch)** | Creates a drug reservoir in the skin with a delayed onset (at least 12 hours) and prolonged offset. Indicated strictly for chronic severe pain. *Contraindicated* in opioid-naÃ¯ve patients and for acute or postoperative pain. |

### Special Therapeutic Applications
*   **Neuroleptanalgesia:** Fentanyl can be combined with [[droperidol]] (a neuroleptic agent) to produce neuroleptanalgesia. This state provides intense [[analgesia]] and [[sedation]] without complete loss of consciousness, allowing the patient to respond to commands during short surgical procedures.

### Adverse Effects and Toxicity
Like all opioids, fentanyl carries a significant risk of severe side effects, physical dependence, and a high potential for misuse, heavily contributing to the global opioid crisis. 

*   **Respiratory Depression:** Similar to morphine but with a much more rapid onset. Delayed respiratory depression can also occur, potentially due to [[enterohepatic circulation]].
*   **Wooden Chest Syndrome:** A unique and life-threatening complication characterized by severe rigidity in the diaphragm, chest wall, and upper airways. It is common after high induction doses and can be managed with neuromuscular blocking agents while controlling patient ventilation.
*   **Cardiovascular Effects:** Decreases heart rate via vagal activation and may cause mild [[Postural Hypotension|hypotension]], but maintains better cardiovascular stability than morphine due to the lack of histamine release.
*   **General Opioid Effects:** Includes nausea, vomiting, sedation, itching, and [[constipation]].

### Easy to Remember Mnemonic for Fentanyl

**F.E.N.T.A.N.Y.L.**
*   **F** - **F**ast onset and highly lipophilic
*   **E** - **E**ighty to 100 times more potent than morphine
*   **N** - **N**o histamine release (provides cardiovascular stability)
*   **T** - **T**ransdermal, **T**ransmucosal, IV, and spinal routes available,
*   **A** - **A**nesthesia adjunct and **A**cute breakthrough pain treatment
*   **N** - **N**euroleptanalgesia (when combined with droperidol)
*   **Y** - **Y**ields Wooden chest syndrome (truncal rigidity) at high IV doses
*   **L** - **L**iver metabolism via CYP 3A4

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
