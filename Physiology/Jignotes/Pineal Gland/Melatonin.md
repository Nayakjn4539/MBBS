---
status: pending
tags: []
subject: Physiology
topic: Pineal Gland
up: 968
---

# Melatonin

### Melatonin and the Pineal Gland

#### Introduction
*   **Source:** Secreted primarily by the [[pinealocytes]] of the pineal gland (also known as the epiphysis).
*   **Chemical Nature:** Indoleamine hormone. 
*   **Age-related Variation:** Plasma levels of melatonin are significantly higher in infants and children (around 250 pg/ml) and regress at puberty, reaching lower adult levels (around 70 pg/ml).

#### Synthesis of Melatonin
Melatonin is synthesized from the essential amino acid [[tryptophan]] within the pinealocytes. 

> [!warning] Diagram Alert
> Flowchart showing the biochemical synthesis of melatonin from tryptophan

**Steps of Synthesis:**
1.  Tryptophan is converted to 5-hydroxytryptophan.
2.  5-hydroxytryptophan is decarboxylated to form [[serotonin]] (5-hydroxytryptamine).
3.  Serotonin is converted to N-acetylserotonin by the rate-limiting enzyme **N-acetyltransferase**.
4.  N-acetylserotonin is finally methylated to melatonin by the enzyme **Hydroxyindole-O-methyltransferase** (HIOMT).

> **Mnemonic:** **T**o **S**leep **N**ow, **M**editate! 
> (**T**ryptophan $\rightarrow$ **S**erotonin $\rightarrow$ **N**-acetylserotonin $\rightarrow$ **M**elatonin)

#### Regulation of Melatonin Secretion
Secretion is highly synchronized with the environmental **light-dark cycle** (diurnal pattern), peaking during the dark period and maintained at low levels during the light period.

> [!warning] Diagram Alert
> Neural pathway from the retina to the pineal gland controlling melatonin secretion

**The Retinohypothalamic Pathway:**
1.  **Light detection:** [[Retina]] detects light/dark changes.
2.  **Relay to Hypothalamus:** Signals travel via the retinohypothalamic tract to the [[suprachiasmatic nucleus]] (SCN) of the Adrenal Gland.
3.  **Spinal Cord Projection:** Fibers from the SCN descend to terminate in the intermediolateral gray column of the thoracic spinal cord.
4.  **Sympathetic Output:** Preganglionic fibers project to the superior cervical ganglion.
5.  **Target Activation:** Postganglionic sympathetic fibers innervate the pineal gland. 

**Cellular Mechanism:** 
*   In the dark, sympathetic stimulation releases [[norepinephrine]].
*   Norepinephrine binds to **$\beta$-adrenoceptors** on pinealocytes.
*   This binding increases intracellular [[Adenylyl Cyclase-cAMP System|cAMP]], massively boosting **N-acetyltransferase** activity, thereby increasing melatonin synthesis and secretion.

#### Melatonin Receptors and Mechanism of Action
Melatonin exerts its effects on target tissues via specific G-protein-coupled receptors:

| Receptor Type | Subtypes | Second Messenger Pathway |
| :--- | :--- | :--- |
| **ML1 receptors** | Mel 1a, Mel 1b | Inhibits adenylate cyclase $\rightarrow$ decreases cAMP formation. |
| **ML2 receptors** | - | Stimulates phospholipase C $\rightarrow$ increases IP3 and DAG formation. |

#### Physiological Functions
*   **Regulation of [[Circadian Rhythm]]:** Coordinates the body's endocrinal and behavioral responses with the environmental light-dark cycle (acting as a biological clock).
*   **Regulation of Sleep-Wake Cycle:** Induces sleep by acting on the [[reticular activating system]]. 
*   **Reproductive Functions:** 
    *   Inhibits gonadotropin secretion from the anterior pituitary.
    *   High levels in childhood prevent premature sexual development; the sharp decline in melatonin triggers the onset of puberty. 

#### Applied Physiology
*   **Pineal Sands (Corpora Arenacea):** As the pineal gland regresses in adults, calcium carbonate and calcium phosphate crystals deposit within the pinealocytes. These radiopaque concretions are known as pineal sands. On skull X-rays, they serve as an important midline landmark; their displacement indicates the presence of a space-occupying lesion (like a brain tumor).
*   **[[Precocious Puberty]]:** Tumors that destroy the pineal gland remove the inhibitory effect of melatonin on gonadotropin secretion, potentially leading to precocious puberty.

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
