---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 635
---

# Neural Control of Hunger and Appetite

### Neural Centers for the Regulation of Feeding and Satiety

The control of hunger, appetite, and satiety is fundamentally driven by complex neural circuits within the [[central nervous system]], primarily integrated at the level of the `Adrenal Gland. These centers coordinate the mechanical processes of eating with metabolic demands and peripheral hormonal signals.

#### Major Hypothalamic Centers

The `hypothalamus` functions as the master regulator of energy balance and food intake, containing two classic, distinct functional centers:

1. **`Lateral Hypothalamus (LH) - The Feeding Center:**
   - **Function:** Stimulation of this area causes an intense desire for food, increased appetite, and hyperphagia.
   - **Lesion Effect:** Bilateral destruction leads to a complete loss of appetite, leading to potentially lethal starvation.
2. **`Ventromedial Hypothalamus (VMH) - The Satiety Center:**
   - **Function:** Stimulation causes an animal to stop eating immediately, displaying complete indifference to food (satiation).
   - **Lesion Effect:** Destruction leads to a voracious, uncontrollable appetite resulting in severe `obesity.

_Mnemonic:_

- **L**ateral Hypothalamus = **L**et's eat! (Feeding center)
- **V**entromedial Hypothalamus = **V**ery Much full! (Satiety center)

---

### The [[Arcuate Nucleus]]: The Primary Integration Site

The `arcuate nucleus` of the hypothalamus is the critical convergence point for peripheral signals (hormones and nutrients) and central neural pathways. It contains two distinct, opposing populations of neurons:

#### 1. `POMC/CART Neurons (Satiety/Anorexigenic)

- **Secretions:** Produce [[pro-opiomelanocortin]] (POMC), which is cleaved into `alpha-melanocyte-stimulating hormone (α-MSH), and `cocaine- and amphetamine-regulated transcript (CART).
- **Mechanism:** α-MSH binds to [[melanocortin receptors]] (specifically `MCR-3 and `MCR-4) in the `paraventricular nuclei (PVN).
- **Action:** Decreases food intake, increases energy expenditure, and stimulates [[Autonomic Nervous System|sympathetic nervous system]] activity.

#### 2. `NPY/AGRP Neurons (Hunger/Orexigenic)

- **Secretions:** Produce `neuropeptide Y (NPY) and `agouti-related protein (AGRP).
- **Mechanism:** NPY acts as a potent stimulator of feeding behavior. AGRP acts as a direct antagonist at `MCR-4` receptors, blocking the satiety effects of α-MSH.
- **Action:** Promotes food intake and decreases energy expenditure.

> [!warning] Diagram Alert
> neural pathways and hormonal integration of appetite control in the arcuate nucleus of the hypothalamus

---

### Peripheral Signals Modulating Appetite

The brain receives continuous feedback regarding the body's energy stores and the acute status of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. These are divided into short-term (meal-to-meal) and long-term regulators.

#### Short-Term Regulation (Meal Initiation and Termination)

- **[[Ghrelin]]:** The primary "hunger hormone." Secreted by the [[oxyntic glands]] of the stomach during fasting. It peaks right before meals, directly activating `NPY/AGRP neurons` to stimulate appetite.
- **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Released by `I cells in the [[Parts of GI System|duodenum]] in response to dietary fats and proteins. It acts on local sensory nerves, sending signals via the `vagus nerve to inhibit feeding centers.
- **[[Peptide YY]] (PYY) & `Glucagon-like peptide-1 (GLP-1):** Secreted by the intestine (specifically `L cells) following a meal. They exert strong anorexigenic effects on the hypothalamus to terminate feeding.
- **Gastrointestinal Distension:** [[Mechanoreceptors]] in the stomach and duodenum detect stretching and send inhibitory signals via the `vagus nerve` to suppress the feeding center.
- **Oral Receptors:** Chewing, salivation, and tasting provide "metering" signals that transiently inhibit the hypothalamic feeding center to prevent overeating before food is completely digested.

#### Long-Term Regulation (Energy Homeostasis)

- **[[Leptin]]:** A peptide hormone secreted by `adipocytes (fat cells) in direct proportion to the amount of body fat stores. It crosses the `Blood-Brain Barrier and acts on leptin receptors (LepR) in the arcuate nucleus. It stimulates `POMC/CART neurons`and inhibits`NPY/AGRP neurons`, thereby reducing food intake and increasing energy expenditure.
- **[[Insulin]]:** Secreted by the [[pancreas]], insulin shares a very similar central mechanism to leptin, signaling the status of energy repletion to the brain, suppressing appetite.

---

### Summary of Neurohormonal Regulators

| Classification                    | Substances                           | Primary Source | Effect on Appetite |
| :-------------------------------- | :----------------------------------- | :------------- | :----------------- |
| **Orexigenic (Stimulate Hunger)** | `Neuropeptide Y` (NPY)               | Hypothalamus   | Increases          |
|                                   | `Agouti-related protein` (AGRP)      | Hypothalamus   | Increases          |
|                                   | `Ghrelin`                            | Stomach        | Increases          |
|                                   | `Melanin-concentrating hormone (MCH) | Hypothalamus   | Increases          |
| **Anorexigenic (Inhibit Hunger)** | `alpha-MSH                           | Hypothalamus   | Decreases          |
|                                   | `Leptin`                             | Adipose Tissue | Decreases          |
|                                   | `Insulin`                            | Pancreas       | Decreases          |
|                                   | `Cholecystokinin` (CCK)              | Duodenum       | Decreases          |
|                                   | `Peptide YY` (PYY)                   | Ileum/Colon    | Decreases          |
|                                   | `Glucagon-like peptide-1` (GLP-1)    | Intestine      | Decreases          |

---

### Role of Higher Brain Centers

While the `hypothalamus` is the central integrator, other neural regions also modulate feeding:

1. **`Brainstem:** Controls the actual mechanics of feeding, such as salivation, chewing, and swallowing. Lesions above the `mesencephalon leave these mechanical reflexes intact but abolish the drive to seek food.
2. **[[Amygdala]] and [[Prefrontal Cortex]] ([[Limbic System]]):** These regions govern the behavioral, emotional, and qualitative aspects of eating. They control food choice and preferences. Bilateral destruction of the `amygdala` can cause "psychic blindness," where the subject loses the ability to determine the appropriate quality and type of food to consume.
3. **Reward Pathways:** The [[mesolimbic dopaminergic system]] (involving the `nucleus accumbens and `ventral tegmental area) heavily influences the motivation to eat and the hedonic (pleasure-driven) consumption of highly palatable foods, often overriding homeostatic satiety signals.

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
