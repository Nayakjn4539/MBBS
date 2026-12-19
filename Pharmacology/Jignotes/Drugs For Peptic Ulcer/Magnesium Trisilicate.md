---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 776
---

# Magnesium Trisilicate

**Classification**
Magnesium Trisilicate belongs to the category of **nonsystemic antacids**. It is widely used in the pharmacological management of acid-peptic disease and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD).

> [!warning] Diagram Alert
> flowchart showing neutralization of gastric acid by magnesium trisilicate and the subsequent cessation of pepsin activity

**Mechanism of Action**
*   **Acid Neutralization:** As a weak base, Magnesium Trisilicate directly neutralizes gastric acid (HCl) in the lumen of the stomach. Because it is a nonsystemic antacid, it is not absorbed into the systemic circulation to any clinically significant extent.
*   **Inhibition of [[Pepsin]]:** By raising the gastric pH above 5, it indirectly inhibits the proteolytic activity of pepsin, which requires a highly acidic environment to function properly.
*   **Mucosal Protection:** Like other antacids, it helps in protecting the gastric mucosa from acid-induced injury, promoting the healing of [[duodenal ulcers]] (and to a lesser extent, gastric ulcers).

**Adverse Effects**
*   **[[Acute Diarrhoeal Diseases|Diarrhea]]:** The most prominent side effect of all magnesium salts, including Magnesium Trisilicate, is osmotic diarrhea. 
*   **Combination Strategy:** To counterbalance the laxative effect, Magnesium Trisilicate is almost always co-formulated with aluminum salts (like aluminum hydroxide), which inherently cause [[constipation]]. This combination preserves normal bowel function.

*Mnemonic for Antacid Side Effects:*
*   **M**agnesium = **M**akes you go (Diarrhea)
*   **Al**uminum = **Al**l stopped up (Constipation)

**Clinical Uses**
*   **[[Peptic Ulcer Disease]] (PUD):** Used for symptomatic relief of ulcer pain.
*   **Gastroesophageal Reflux Disease (GERD):** Provides rapid, short-term relief of heartburn and acid eructation.
*   **Nonulcer dyspepsia:** Relieves functional symptoms of epigastric pain, bloating, and gas.

**Common Formulations & Combinations**
Magnesium Trisilicate is rarely used alone. It is typically found in mixed proprietary formulations.

| Drug Combination | Common Brand Name | Key Ingredients |
| :--- | :--- | :--- |
| **Alginate + Antacid** | Gaviscon | Alginic acid (500 mg) + Magnesium trisilicate (25 mg) + Aluminum hydroxide gel (100 mg) + [[Sodium bicarbonate]] (170 mg) |
| **Antacid Suspension** | Reflux Liquid | Sodium alginate (200 mg) + Aluminum hydroxide gel (300 mg) + Magnesium trisilicate (125 mg) |

*Note on Alginates:* When combined with antacids, alginates increase the viscosity of gastric contents and form a thick, frothy layer that floats like a raft on top of the stomach contents. This physical barrier prevents the contact of gastric acid with the esophageal mucosa.

**Contraindications & Precautions**
*   **[[Acute renal failure|Renal Failure]]:** [[Magnesium]] can accumulate in patients with compromised [[Renal Function Tests\|renal function]], leading to systemic magnesium toxicity (manifesting as CNS depression and muscle weakness).
*   **Sodium restriction:** Some commercial magnesium trisilicate mixtures (especially those combined with sodium bicarbonate) contain high concentrations of sodium. These must be avoided in patients on a sodium-restricted diet (e.g., those with [[Heart failure|congestive heart failure]] or severe [[Systemic hypertension\|hypertension]]).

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
