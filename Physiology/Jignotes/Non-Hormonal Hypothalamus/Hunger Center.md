---
status: pending
tags: []
subject: Physiology
topic: Non-Hormonal Hypothalamus
up: 1320
---

# Hunger Center

### Hypothalamic Control of Feeding and Satiety

The Adrenal Gland plays a central, non-hormonal role in the regulation of food intake, appetite, and energy expenditure. It integrates peripheral metabolic signals and neural inputs to modulate feeding behaviors through specialized neuronal centers.

#### Major Hypothalamic Feeding Centers
Food intake is primarily controlled by the dynamic opposition of two major groups of hypothalamic nuclei:

| Hypothalamic Nucleus | Primary Function | Effect of Stimulation | Effect of Destruction (Lesion) |
| :--- | :--- | :--- | :--- |
| **Lateral hypothalamus (LH)** | **Feeding Center** (Hunger Center) | Voracious appetite, extreme hunger, intense food-seeking behavior. | Loss of desire for food (anorexia), which can lead to lethal starvation. |
| **Ventromedial hypothalamus (VMH)** | **Satiety Center** | Satiation and complete cessation of eating. | Inability to be satiated, voracious appetite leading to tremendous obesity. |

*Normal Physiology:* The ventromedial hypothalamus typically exerts an inhibitory tone on the lateral hypothalamus to stop feeding once sufficient satiation has been achieved. 

> **Mnemonic:** 
> * **L**ateral makes you **L**ean (if destroyed). You need your **L**ateral hypothalamus to **L**ove food.
> * **V**entro**M**edial makes you **V**ery **M**assive (if destroyed).

#### The Arcuate Nucleus: Neuronal Control of Appetite
The [[arcuate nucleus]] of the hypothalamus is the primary site of convergence for nervous and peripheral signals that regulate energy stores. It contains two distinct and opposing types of neurons that govern appetite and energy expenditure:

1. **Orexigenic Neurons (Appetite-Stimulating):**
   * Produce neuropeptide Y (**NPY**) and agouti-related protein (**AGRP**).
   * **Action:** Activation *increases* food intake and *reduces* energy expenditure. 
   * **Mechanism:** AGRP acts as an antagonist at melanocortin receptors, blocking satiety signals.

2. **Anorexigenic Neurons (Appetite-Suppressing):**
   * Produce [[pro-opiomelanocortin]] (**POMC**) and cocaine- and amphetamine-related transcript (**CART**).
   * POMC undergoes cleavage to form α-melanocyte-stimulating hormone (**α-MSH**).
   * **Action:** Activation *decreases* food intake and *increases* energy expenditure.
   * **Mechanism:** α-MSH stimulates melanocortin receptors (MCR-3 and MCR-4) in the paraventricular nuclei, activating pathways that increase sympathetic activity.

> [!warning] Diagram Alert
> Flowchart illustrating the arcuate nucleus interacting with peripheral hormones (leptin, ghrelin, insulin, CCK) and projecting to the paraventricular nuclei to regulate food intake and sympathetic energy expenditure.

#### Peripheral Hormonal Inputs to the Hypothalamus
The neurons within the arcuate nucleus act as a sensory hub for circulating hormones that reflect the body's nutritional and energy status:

*   **[[Ghrelin]]:** A hormone secreted by the stomach during fasting. It *activates* AGRP/NPY neurons, strongly stimulating appetite.
*   **[[Leptin]]:** Secreted by adipose tissue in proportion to fat stores. It *inhibits* AGRP/NPY neurons and *stimulates* POMC/CART neurons, resulting in decreased food intake and increased energy expenditure.
*   **[[Insulin]]:** Secreted by the [[pancreas]] in response to glucose. Similar to leptin, it *inhibits* AGRP/NPY and *stimulates* POMC/CART neurons to reduce appetite.
*   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Released by the intestine in response to fat and protein. It serves as a short-term satiety signal, stimulating POMC/CART neurons to halt feeding.

#### Mechanical and Behavioral Aspects of Feeding
While the lateral hypothalamus and ventromedial hypothalamus control the *drive* and *quantity* of food consumed, other neural structures mediate the mechanics and behavioral aspects of eating:

*   **Mammillary bodies:** Control the physical reflexes associated with feeding, such as licking the lips and swallowing.
*   **Brainstem:** Centers in the brainstem strictly control the mechanical act of chewing, salivating, and swallowing. The hypothalamus excites these lower brainstem centers to initiate the mechanical feeding process.
*   **[[Limbic system]]:** Extrahypothalamic centers like the [[amygdala]], septum, and nucleus accumbens regulate the behavioral, emotional, and reward-based aspects of feeding (e.g., cravings, food addiction).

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
