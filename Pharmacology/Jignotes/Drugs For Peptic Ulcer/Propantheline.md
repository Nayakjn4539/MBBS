---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 760
---

# Propantheline

#### Class and Overview
*   **Classification:** Antimuscarinic drugs / Anticholinergic agents.
*   **Role:** Historically utilized for the treatment of [[peptic ulcer disease]] and as an antispasmodic agent.

#### Mechanism of Action
*   **Receptor Blockade:** Acts as a competitive antagonist at [[muscarinic receptors]] in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Gastric Secretion:** Reduces the total volume of gastric juice secreted by the gastric parietal cells.
    *   *Important Caveat:* It does *not* significantly raise gastric pH unless there is food in the stomach to dilute the secreted gastric acid.
    *   Stimulated gastric secretion is less completely inhibited compared to basal secretion.
*   **Gastrointestinal Motility:** Exerts an antispasmodic effect, thereby decreasing gastrointestinal motility and relieving smooth muscle spasms.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of propantheline blocking muscarinic receptors on gastric parietal cells and its systemic side effects

#### Clinical Uses
*   **Peptic Ulcer Disease:** Historically prescribed to reduce gastric acid secretion and aid in ulcer healing.
*   **Gastrointestinal Spasms:** Used for symptomatic relief as an antispasmodic agent.

#### Current Clinical Status (Obsolescence)
*   **Sent into Oblivion:** Propantheline and other non-selective atropinic drugs (like oxyphenonium) are rarely used at present for acid-peptic disease.
*   **Reason for Decline:**
    1.  Effective doses required for ulcer healing invariably produce intolerable antimuscarinic side effects.
    2.  The introduction of highly specific and superior drugs, primarily [[proton pump inhibitors]] (PPIs) and [[H2 receptor antagonists]], has rendered them redundant.

#### Adverse Effects
Because propantheline lacks strict receptor selectivity, it produces widespread anticholinergic side effects at therapeutic doses:
*   **Gastrointestinal Tract:** [[Constipation]], dryness of mouth ([[xerostomia]]).
*   **Ocular Effects:** Blurred vision, pupillary dilation (mydriasis).
*   **Genitourinary System:** [[Urinary retention]].
*   **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]:** [[Tachycardia]] / Palpitations.

> **Mnemonic for Anticholinergic Side Effects of Propantheline:**
> Remember **PROP**:
> *   **P** - **P**upil dilation / **P**alpitations
> *   **R** - **R**etention of urine
> *   **O** - **O**bstipation (Constipation)
> *   **P** - **P**oor salivation (Dry mouth)

#### Comparison: Propantheline vs. Modern Anti-Ulcer Drugs

| Feature | Propantheline (Anticholinergic) | Proton Pump Inhibitors |
| :--- | :--- | :--- |
| **Primary Target** | Muscarinic receptors | [[Proton Pump Inhibitors\|Proton pump]] |
| **Effect on Gastric pH** | Minimal (unless food dilutes acid) | Very High (Profoundly raises pH) |
| **Side Effect Profile** | High (Systemic atropinic side effects) | Minimal (Highly targeted action) |
| **Current Usage** | Obsolete for [[peptic ulcers]] | First-line therapy for peptic ulcers |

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
