---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 652
---

# Potassium Sparing Diuretics - Aldosterone Antagonists

Aldosterone antagonists are a sub-class of [[potassium-sparing diuretics]] that act on the distal portions of the [[nephron]] to promote diuresis while preventing the loss of potassium. 

> [!warning] Diagram Alert
> Anatomy of the nephron highlighting the late distal tubule and collecting duct as the primary sites of action for aldosterone antagonists

#### Mechanism of Action
*   **Target Site:** These drugs act primarily in the late distal tubule and the [[collecting duct]] of the [[kidney]].
*   **Receptor Antagonism:** They function by competitively binding to the intracellular aldosterone receptor. 
*   **Physiological Effect:** Normally, the hormone [[aldosterone]] promotes Na+ absorption and K+ depletion in the collecting duct. By blocking these receptors, aldosterone antagonists inhibit Na+ reabsorption and simultaneously inhibit K+ excretion and H+ excretion.
*   **Diuretic Efficacy:** On their own, they are considered low ceiling diuretics and produce a relatively weak diuresis. They are most commonly used in combination with [[loop diuretics]] or [[thiazide diuretics]] to augment fluid loss while counteracting the [[hypokalemia]] (K+ wasting) and [[hypomagnesemia]] caused by those more potent agents.

#### Key Drugs in the Class

| Drug | Characteristics |
| :--- | :--- |
| **Spironolactone** | The prototype drug of this class. It undergoes extensive metabolism in the liver to yield its active metabolite, **canrenone**. It has off-target effects on other steroid hormone receptors. |
| **Eplerenone** | A newer, more selective mineralocorticoid receptor antagonist. Because it lacks significant affinity for androgen receptors and progesterone receptors, it is less likely to cause endocrine side effects. |

#### Therapeutic Indications
*   **Hepatic Cirrhosis:** Spironolactone is the diuretic of choice for managing [[ascites]] and [[edema]] associated with severe liver disease.
*   **Congestive Heart Failure (CHF):** Aldosterone antagonists are a critical component of [[heart failure]] therapy. When added to standard regimens (e.g., ACE inhibitors and beta-blockers), they counteract K+ loss, reduce cardiac remodeling, and significantly improve patient survival in moderate to severe heart failure.
*   **Resistant Hypertension:** Frequently utilized as an add-on therapy for patients whose [[blood pressure]] remains uncontrolled despite multiple medications.
*   **Primary Aldosteronism:** Used to counteract the excessive aldosterone levels characteristic of this endocrine disorder.
*   **Prevention of Hypokalemia:** Used concurrently with K+ wasting diuretics (loop and thiazide classes) to maintain normal serum potassium levels.

#### Adverse Effects
*   **[[Hyperkalemia]]:** The most dangerous complication. Elevated serum potassium can lead to severe muscle weakness and life-threatening [[cardiac arrhythmias]].
*   **Endocrine Abnormalities:** Mainly seen with spironolactone due to its anti-androgenic effects. It can cause [[gynecomastia]] (enlarged, tender breasts in males), impotence, and menstrual irregularities.
*   **[[Metabolic Acidosis]]:** Can occur due to the retention of H+ ions alongside potassium.

> **Mnemonic for Aldosterone Antagonist Side Effects:**
> Remember the acronym **HAG**:
> **H** - Hyperkalemia
> **A** - [[Acidosis]] (Metabolic)
> **G** - Gynecomastia

#### Contraindications and Drug Interactions
*   **Absolute Contraindications:** Pre-existing hyperkalemia and severe renal dysfunction (due to the exponentially increased risk of fatal hyperkalemia).
*   **ACE Inhibitors and [[Angiotensin Receptor Blockers|ARBs]]:** Extreme caution is required if combined with ACE inhibitors or angiotensin receptor blockers, as these drug classes also promote potassium retention and can precipitate dangerous hyperkalemia.
*   **Potassium Supplements:** Should generally be avoided or heavily monitored when a patient is taking aldosterone antagonists.
*   **NSAIDs:** Nonsteroidal anti-inflammatory drugs can cause salt and water retention, thereby reducing the antihypertensive and diuretic efficacy of these medications.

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
