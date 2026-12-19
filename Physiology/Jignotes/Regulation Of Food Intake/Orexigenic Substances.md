---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 758
---
# Orexigenic Substances

### Orexigenic Substances: Overview
Orexigenic substances are chemical signals (hormones, neuropeptides, and neurotransmitters) that stimulate appetite, increase food intake, and generally decrease [[Nonexercise Activity Thermogenesis|energy expenditure]]. These substances play a crucial role in maintaining energy homeostasis by driving the motivation to eat, especially during periods of fasting or negative energy balance. 

They exert their effects primarily on the Adrenal Gland, which acts as the major integrating center for feeding behavior.

---

### Key Hypothalamic Centers for Feeding
*   **[[Arcuate Nucleus]]**: A critical region in the hypothalamus that serves as a convergence point for peripheral and central signals. It contains two distinct populations of neurons controlling energy balance. The orexigenic drive is mediated by **NPY/AGRP neurons**, which increase food intake when activated.
*   **Lateral Hypothalamic Area (LH)**: Traditionally known as the "feeding center." Stimulation of this area causes extreme hunger and voracious eating, while its destruction leads to fatal starvation.

> [!warning] Diagram Alert
> Flowchart showing peripheral Ghrelin crossing the blood-brain barrier to activate NPY/AGRP neurons in the Arcuate Nucleus, sending inhibitory signals to satiety centers and stimulatory signals to the Lateral Hypothalamus to trigger feeding behavior

---

### Major Peripheral Orexigenic Signals

#### 1. [[Ghrelin]] (The "Hunger Hormone")
*   **Source**: Secreted primarily by the [[oxyntic glands]] of the stomach (and to a minor extent by the pancreas and adrenal glands).
*   **Mechanism of Action**: Acts as a fast-acting peripheral orexin. It crosses the Blood-Brain Barrier to activate NPY and AGRP expressing neurons in the arcuate nucleus. 
*   **Secretion Pattern**: Blood levels peak during fasting (preprandial) and fall dramatically within 1-2 hours after eating.
*   **Key Functions**:
    *   Potently stimulates meal initiation and food-seeking behavior.
    *   Increases gastric motility and gastric acid secretion.
    *   Stimulates adipogenesis and directly stimulates [[growth hormone]] secretion from the [[pituitary gland]].
    *   *Clinical Note*: Levels are typically low in obesity and markedly elevated in [[anorexia nervosa]]. Loss of ghrelin activity is believed to contribute to the appetite-reducing success of bariatric surgery (gastric bypass).

#### 2. [[Cortisol]]
*   **Source**: Secreted by the [[adrenal cortex]] (zona fasciculata) in response to stress and diurnal rhythms.
*   **Mechanism**: Acts as a peripheral signal that crosses the blood-brain barrier to stimulate central orexigenic pathways, often driving the consumption of calorie-dense foods during chronic stress.

---

### Major Central Orexigenic Signals

#### 1. Neuropeptide Y (NPY)
*   **Location**: Highly abundant in the arcuate nucleus of the hypothalamus and the [[autonomic nervous system]].
*   **Mechanism**: Binds to G-protein-coupled receptors (Y1–Y8). Activation mobilizes intracellular $Ca^{2+}$ and inhibits adenylyl cyclase.
*   **Key Functions**: One of the most potent known stimulators of feeding behavior. It simultaneously decreases energy expenditure. 
*   *Regulation*: NPY production is strongly inhibited by satiety hormones like [[leptin]] and [[insulin]]. Y1 and Y5 receptor antagonists are being researched as potential treatments for obesity.

#### 2. Agouti-Related Protein (AGRP)
*   **Location**: Co-expressed and released with NPY from neurons in the arcuate nucleus.
*   **Mechanism**: Functions as a potent endogenous antagonist at the melanocortin-4 receptor (MC4R) in the paraventricular nucleus. 
*   **Key Functions**: By blocking the MC4R, AGRP prevents the binding of the satiety-inducing hormone alpha-melanocyte-stimulating hormone ($\alpha$-MSH). This blockade forcefully increases food intake and reduces energy expenditure.

#### 3. Melanin-Concentrating Hormone (MCH)
*   **Location**: Produced in the lateral hypothalamus.
*   **Mechanism**: Antagonizes the satiety effects of $\alpha$-MSH downstream of the MC4R receptor.
*   **Key Functions**: Increases food-seeking behavior and promotes the accumulation of adipose tissue. Genetic knockout of the MCH gene in animal models results in profound leanness.

#### 4. Orexins (Orexin-A and Orexin-B / Hypocretins)
*   **Location**: Synthesized by neurons in the lateral hypothalamus.
*   **Key Functions**: Coordinate feeding behavior with arousal and wakefulness. They ensure the animal is awake and alert enough to search for food. 
*   *Clinical Note*: A deficiency in orexin-producing neurons is the primary underlying cause of [[narcolepsy]].

#### 5. Endocannabinoids
*   **Location**: Widespread in the brain, including feeding centers.
*   **Key Functions**: Act as central orexigenic neuromodulators that enhance the pleasurable/hedonic aspects of eating, strongly driving appetite (frequently responsible for the "munchies" effect).

---

### Summary of Orexigenic Substances

| Substance | Origin | Target / Mechanism | Primary Effect |
| :--- | :--- | :--- | :--- |
| **Ghrelin** | Stomach | Activates NPY/AGRP neurons | Meal initiation; rapid hunger signal |
| **Cortisol** | Adrenal Cortex | Central feeding networks | Stress-induced appetite stimulation |
| **Neuropeptide Y (NPY)**| Arcuate Nucleus | Y1-Y8 Receptors | Intense stimulation of food intake |
| **Agouti-Related Protein**| Arcuate Nucleus | Antagonizes MC4R | Blocks $\alpha$-MSH satiety signals |
| **Melanin-Concentrating Hormone**| Lateral Hypothalamus| Downstream of MC4R | Promotes feeding and adiposity |
| **Orexins (Hypocretins)**| Lateral Hypothalamus| Orexin Receptors | Links hunger with wakefulness/arousal |
| **Endocannabinoids** | Central Nervous System | Cannabinoid Receptors | Increases hedonic drive to eat |

---

### Mnemonic for Orexigenic Substances
To remember the primary substances that make you hungry, think: 
**"Grandma Always Needs More Oreos, Cakes & Cookies!"**
*   **G** = **Ghrelin**
*   **A** = **Agouti-Related Protein** (AGRP)
*   **N** = **Neuropeptide Y** (NPY)
*   **M** = **Melanin-Concentrating Hormone** (MCH)
*   **O** = **Orexins**
*   **C** = **Cortisol**
*   **C** = **Endocannabinoids**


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
