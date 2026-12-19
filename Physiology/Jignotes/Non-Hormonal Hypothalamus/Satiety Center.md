---
status: pending
tags: []
subject: Physiology
topic: Non-Hormonal Hypothalamus
up: 1319
---

# Satiety Center

### Satiety Center and the Neural Regulation of Feeding

The regulation of food intake and energy expenditure is a complex behavioral function primarily controlled by the [[Adrenal Gland\|hypothalamus]]. The hypothalamus integrates peripheral metabolic signals, neural inputs, and hormonal feedback to maintain [[Adipocyte Differentiation|energy homeostasis]] and defend the body's set point for adiposity.

#### Primary Hypothalamic Nuclei in Feeding
The control of feeding is anatomically divided into two opposing functional centers within the hypothalamus:

*   **Satiety Center**: Located in the **ventromedial hypothalamus (VMH)**. 
    *   *Function:* Elicits the feeling of fullness and satiation. Normally, the VMH inhibits the feeding center to stop food intake when adequate nutrition has been consumed.
    *   *Lesion:* Bilateral destruction of the VMH results in an inability to reach satiation. The feeding center becomes overactive, leading to intense hyperphagia (voracious appetite) and extreme obesity. 
*   **Feeding Center**: Located in the **lateral hypothalamus (LH)**.
    *   *Function:* Stimulates the desire for food and drives food-seeking behavior.
    *   *Lesion:* Damage to the LH causes a profound loss of appetite (anorexia), leading to lethal [[starvation]] if untreated.

*Mnemonic to remember the centers:*
*   **VMH** (Ventromedial Hypothalamus): **V**ery **M**uch **H**eavy. If you destroy the VMH, you get *very much heavy* (obese). Alternatively, **V**entromedial makes you feel **V**ery full.
*   **LH** (Lateral Hypothalamus): **L**ets **H**unger. If you destroy the LH, you become **L**ean (lose hunger).

#### The [[Arcuate Nucleus]]: The Integration Hub
The **arcuate nucleus** of the hypothalamus is the primary site where peripheral and nervous signals converge to regulate energy stores. It contains two distinct, highly specialized populations of neurons that project to the VMH and LH:

1.  **Anorexigenic Neurons (Satiety-Promoting):** 
    *   Produce **[[pro-opiomelanocortin]] (POMC)** and **cocaine- and amphetamine-regulated transcript (CART)**.
    *   POMC is cleaved to yield **alpha-melanocyte-stimulating hormone ($\alpha$-MSH)**.
    *   *Action:* $\alpha$-MSH binds to [[melanocortin receptors]] (specifically **MC4R** and **MC3R**) in the paraventricular nucleus and other regions to *decrease* food intake and *increase* [[Nonexercise Activity Thermogenesis|energy expenditure]] (via increased [[Autonomic Nervous System\|sympathetic nervous system]] outflow).
2.  **Orexigenic Neurons (Appetite-Stimulating):**
    *   Produce **neuropeptide Y (NPY)** and **agouti-related protein (AGRP)**.
    *   *Action:* NPY strongly stimulates feeding behavior. AGRP acts as an endogenous antagonist at the melanocortin receptors (MC4R), blocking the satiety effects of $\alpha$-MSH, thereby *increasing* food intake and *reducing* energy expenditure.

> [!warning] Diagram Alert
> flowchart showing the arcuate nucleus POMC/CART and NPY/AGRP neurons projecting to the paraventricular nucleus and lateral hypothalamus, including their specific neurotransmitters and effects on food intake

#### Peripheral Signals Regulating the Satiety Center
The arcuate nucleus and the satiety center constantly receive chemical and neural signals from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], adipose tissue, and the [[endocrine pancreas]]. 

| Signal / Hormone | Origin | Action on Hypothalamus | Overall Effect on Feeding |
| :--- | :--- | :--- | :--- |
| **[[Leptin]]** | Adipose tissue (fat cells) | Stimulates POMC/CART; Inhibits NPY/AGRP | **Anorexigenic** (Promotes satiety, decreases intake) |
| **[[Insulin]]** | [[Beta cells]] of the [[pancreas]] | Stimulates POMC/CART; Inhibits NPY/AGRP | **Anorexigenic** (Signals energy abundance, promotes satiety) |
| **[[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK)** | I cells in the [[Parts of GI System\|duodenum]] | Activates vagal afferent pathways targeting the nucleus tractus solitarius | **Anorexigenic** (Short-term satiety, reduces meal size) |
| **[[Peptide YY]] (PYY)** | L cells in the ileum and colon | Inhibits NPY/AGRP neurons | **Anorexigenic** (Inhibits food intake) |
| **Glucagon-like peptide 1 (GLP-1)** | L cells in the intestine | Acts on GLP-1 receptors in the brain | **Anorexigenic** (Reduces appetite, delays gastric emptying) |
| **[[Ghrelin]]** | Stomach (fundus) | Activates NPY/AGRP neurons | **Orexigenic** (Potent hunger signal, levels peak before a meal) |

#### Role of the [[Gut-Brain Axis]] and Other Neural Centers
*   **Vagus nerve integration**: Gastric distension and luminal nutrients activate vagal afferent pathways. These signals travel to the **nucleus tractus solitarius (NTS)** in the medulla oblongata, which then relays the satiety signals to the hypothalamus to suppress meal size and terminate feeding.
*   **Brainstem centers**: Control the *mechanical* aspects of eating (chewing, licking, swallowing). The hypothalamus regulates the *quantity* of intake but relies on the brainstem to execute the motor patterns of ingestion.
*   **[[Limbic system]] and [[Amygdala]]**: Control the behavioral and hedonic (pleasure) aspects of eating. The **nucleus accumbens** and dopaminergic pathways from the ventral tegmental area form the reward center, linking food consumption to pleasure and motivation, which can override homeostatic satiety signals (a key mechanism in primary obesity).

> [!warning] Diagram Alert
> schematic showing the gut-brain axis with ghrelin from the stomach, CCK from the duodenum, and leptin from adipose tissue traveling through the bloodstream to act on the arcuate nucleus of the hypothalamus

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
