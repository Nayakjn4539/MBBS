---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 860
---

# Oxytocin

Oxytocin is a nonapeptide (9-amino acid) hormone that acts primarily as a neuromodulator in the brain and as a systemic hormone mediating reproductive functions. It is one of the two major hormones released by the posterior pituitary gland (the other being [[antidiuretic hormone]]).

#### Synthesis, Transport, and Storage
*   **Site of Synthesis:** Synthesized primarily in the [[magnocellular neurons]] of the Adrenal Gland. 
    *   About 5/6th of oxytocin is produced in the paraventricular nucleus (PVN).
    *   About 1/6th is produced in the supraoptic nucleus (SON).
*   **Precursor Processing:**
    *   **Pre-pro-oxytocin:** Formed in the endoplasmic reticulum (signal peptides are lost here).
    *   **Pro-oxytocin:** Formed in the Golgi apparatus.
*   **Transport:** The hormone is packaged into secretory granules along with its specific carrier protein, neurophysin I. It travels down the axons of the supraoptico-paraventricular hypophyseal tract.
*   **Storage:** Stored in dilated nerve endings known as [[Herring bodies]] within the posterior pituitary ([[neurohypophysis]]) until an appropriate stimulus triggers release.

#### Excitation-Secretion Coupling (Release)
*   **Release Mechanism:** Action potentials generated in the hypothalamus travel down the axons to the posterior pituitary.
*   The electrical stimulus opens voltage-gated calcium channels, causing an influx of Ca²⁺.
*   This triggers the exocytosis of secretory granules, releasing oxytocin and neurophysin I directly into the systemic circulation.

#### Mechanism of Action
Oxytocin acts on target tissues via specific membrane receptors, employing a classical second-messenger cascade.

| Step | Action |
| :--- | :--- |
| **Receptor Binding** | Binds to the oxytocin receptor (a [[G Proteins\|G-protein coupled receptor]]). |
| **Enzyme Activation** | Activates phospholipase-C situated in the cell membrane. |
| **Second Messengers** | Cleaves PIP2 into inositol triphosphate (IP3) and diacylglycerol (DAG). |
| **Intracellular Response** | IP3 mobilizes calcium from the sarcoplasmic reticulum, while DAG activates protein kinase C. |
| **Final Effect** | The massive increase in intracellular Ca²⁺ triggers powerful contractions of the target smooth muscle cells. |

#### Physiological Actions

**1. In Females:**
*   **[[Parturition]] (Labor):** Oxytocin powerfully stimulates the contraction of the pregnant myometrium, particularly toward the end of gestation.
    *   *Sensitization:* In the later stages of pregnancy, increased estrogen levels drastically upregulate the expression of oxytocin receptors in the uterine muscle.
    *   *Neuroendocrine reflex:* As the fetus descends and stretches the cervix, mechanoreceptors send afferent signals to the hypothalamus, triggering a massive release of oxytocin. This positive feedback loop is known as the Ferguson reflex.
    *   *Synergism:* Oxytocin also stimulates the placenta to release [[prostaglandins]] (like Prostaglandin-F2α), which induce gap junctions in the myometrium to coordinate contractions and further facilitate the expulsion of the fetus.
*   **Lactation ([[Galactokinesis]]):** Responsible for the [[milk ejection reflex]] (or milk let-down). 
    *   Suckling by the infant stimulates mechanoreceptors in the nipple.
    *   Signals are relayed to the hypothalamus to release oxytocin.
    *   Oxytocin causes contraction of the myoepithelial cells that surround the alveoli and ducts of the mammary gland, squeezing milk into the major ducts and out of the nipple.
    *   *Note:* Higher brain centers also influence this reflex; the sound of a baby crying can trigger milk let-down, whereas psychological stress or fear can inhibit it via sympathetic override.

**2. In Males:**
*   Circulating oxytocin levels spike at the time of ejaculation. 
*   It causes contraction of the smooth muscle lining the vas deferens, helping to propel sperm toward the urethra during the male sexual act.

> [!warning] Diagram Alert
> Flowchart demonstrating the neuroendocrine reflex arc of milk ejection, showing the pathway from nipple mechanoreceptors to the hypothalamus, posterior pituitary, and finally the myoepithelial cells of the breast

#### Degradation
Once it has exerted its effects, oxytocin is locally inactivated in the mammary gland and the myometrium by the tissue-specific enzyme oxytocinase.

#### Applied Physiology (Clinical Significance)
*   **[[Indications and Contraindications of Labour#Induction of Labor|Induction of Labor]]:** Synthetic [[oxytocics]] (e.g., Pitocin) are administered intravenously in a hospital setting to induce labor if spontaneous contractions fail to begin at term, or to augment labor that is progressing too slowly.
*   **Management of [[Postpartum Hemorrhage]]:** The most common clinical use of oxytocin is its administration immediately following the delivery of the placenta. The intense, sustained uterine contractions it produces compress the bleeding spiral arteries of the myometrium, effectively controlling and preventing excessive blood loss.

> **Mnemonic for Oxytocin Functions: "M-I-L-C"**
> **M** - **M**yoepithelial cell contraction (Milk ejection / Galactokinesis)
> **I** - **I**nduction of labor (Clinical use)
> **L** - **L**abor progression (Ferguson reflex)
> **C** - **C**ontrol of bleeding (Prevents postpartum hemorrhage)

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
