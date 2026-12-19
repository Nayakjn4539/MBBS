---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 753
---

# Hypothalamic Feeding Center

### Regulation Of Food Intake: Hypothalamic Feeding Center

## Overview of Neural Control
The [[Adrenal Gland\|hypothalamus]] serves as the master integrating center for the regulation of feeding behavior and energy balance. It acts as a highly sensitive servomechanism, coordinating various neural, hormonal, and chemical signals to maintain [[Adipocyte Differentiation|energy homeostasis]] and body weight. 

## Key Hypothalamic Nuclei

### 1. Lateral Hypothalamus (LH) - The "Feeding Center"
*   **Function:** Acts as the primary feeding center driving the desire to eat.
*   **Stimulation:** Elicits extreme hunger, a voracious appetite, and an intense drive to search for food (orexigenic effect).
*   **Destruction/Lesion:** Causes complete loss of the desire for food (anorexia), potentially leading to lethal starvation.

### 2. Ventromedial Hypothalamus (VMH) - The "Satiety Center"
*   **Function:** Acts as the primary [[satiety center]]. Normally, it inhibits the lateral hypothalamus to stop feeding once satiation is achieved.
*   **Stimulation:** Causes complete indifference to food and the cessation of eating (satiation).
*   **Destruction/Lesion:** Removes the inhibitory effect on the feeding center, leading to continuous overeating (hyperphagia) and tremendous obesity.

### 3. Arcuate Nucleus - The "Central Hub"
The [[arcuate nucleus]] of the hypothalamus is a critical site where multiple peripheral and central signals converge to regulate energy stores. It contains two functionally opposing sets of neurons that exert master control over appetite:

#### A. POMC/CART Neurons (Anorexigenic)
*   **Produce:** [[Pro-opiomelanocortin]] (POMC) which is cleaved to form $\alpha$-melanocyte-stimulating hormone ($\alpha$-MSH), and cocaine- and amphetamine-related transcript (CART).
*   **Action:** Activation **decreases food intake** and **increases energy expenditure**.
*   **Mechanism:** $\alpha$-MSH acts on [[melanocortin receptors]] (MCR-3 and MCR-4) in the paraventricular nuclei (PVN) to activate neural pathways that project to the nucleus tractus solitarius (NTS), increasing sympathetic nervous system activity and cellular energy expenditure.

#### B. AGRP/NPY Neurons (Orexigenic)
*   **Produce:** Neuropeptide Y (NPY) and agouti-related protein (AGRP).
*   **Action:** Activation **increases food intake** and **reduces energy expenditure**.
*   **Mechanism:** AGRP acts as an endogenous antagonist at the MCR-4 receptors in the PVN, blocking the satiety signals mediated by $\alpha$-MSH. NPY is a highly potent stimulator of food-seeking behavior.

> [!warning] Diagram Alert
> Flowchart illustrating the interplay between POMC/CART neurons, AGRP/NPY neurons, and peripheral hormones (Leptin, Insulin, Ghrelin) acting on the arcuate nucleus and paraventricular nucleus.

### 4. Mammillary Bodies
*   **Function:** Control the mechanical patterns of many feeding reflexes, such as licking the lips, chewing, and swallowing.

## Inputs to the Hypothalamic Feeding Centers
The hypothalamus receives continuous feedback from the body to rapidly and chronically adjust feeding behavior:
1.  **Neural Signals:** Afferent fibers from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (via the vagus nerve) provide sensory information about stomach filling and wall distension (a negative feedback mechanism to limit meal size).
2.  **Chemical Signals:** From circulating nutrients in the blood, such as [[glucose]], [[amino acids]], and [[fatty acids]], which signify nutrient abundance and satiety.
3.  **Gastrointestinal Hormones:** 
    *   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Released in response to fat and protein entering the duodenum; it activates local sensory nerves to send satiety messages to the brain, helping to terminate a meal.
    *   **[[Ghrelin]]:** Secreted primarily by the empty stomach; uniquely acts to stimulate AGRP/NPY neurons and increase appetite.
    *   **[[Peptide YY]] (PYY) and Glucagon-like peptide-1 (GLP-1):** Released postprandially and act centrally to inhibit food intake.
4.  **Adipose Tissue Hormones:** 
    *   **[[Leptin]]:** Secreted by adipocytes in proportion to total body fat stores. High levels inhibit AGRP/NPY neurons and stimulate POMC/CART neurons, promoting long-term satiety and energy expenditure.
5.  **Cerebral Cortex Signals:** Input regarding the sight, smell, and taste of food influences feeding behavior via higher brain centers and the [[limbic system]] (e.g., [[amygdala]] and nucleus accumbens).

## Summary of Orexigenic and Anorexigenic Substances

| Category | Definition | Key Examples |
| :--- | :--- | :--- |
| **[[Orexigenic substances]]** | Factors that stimulate feeding and increase appetite | Neuropeptide Y (NPY), Agouti-related protein (AGRP), Ghrelin, Endocannabinoids |
| **[[Anorexigenic substances]]** | Factors that inhibit feeding and promote satiety | $\alpha$-Melanocyte-stimulating hormone ($\alpha$-MSH), Cocaine- and amphetamine-related transcript (CART), Leptin, [[Insulin]], Cholecystokinin (CCK), Peptide YY (PYY), Glucagon-like peptide-1 (GLP-1) |

## Applied Physiology
*   **Hypothalamic Lesions:** Damage to specific nuclei due to tumors (e.g., [[Pituitary Gland#Craniopharyngioma|craniopharyngioma]]) or trauma can dramatically alter body weight.
    *   *Medial hypothalamic lesions* $\rightarrow$ Hyperphagia and severe obesity.
    *   *Lateral hypothalamic lesions* $\rightarrow$ Failure to eat and severe weight loss.
*   **[[Anorexia Nervosa]] & Bulimia:** Severe functional alterations in hypothalamic nuclei and their regulatory connections with the limbic system can result in these serious eating disorders.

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
