---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Food Intake
up: 754
---

# Hypothalamic Satiety Center

### **Anatomical Location and Core Function**
The ventromedial hypothalamus (VMH) serves as the primary [[satiety center]] in the brain. It is responsible for providing a sense of nutritional satisfaction that actively inhibits the desire to eat. 
*   **Interaction with the Feeding Center:** Food intake is dictated by the continuous interaction between the satiety center (VMH) and the feeding center located in the lateral hypothalamus (LH).
*   Normally, as the body attains adequate nutrition, the ventromedial hypothalamus becomes highly active and sends inhibitory signals to the lateral hypothalamus, resulting in satiation (cessation of eating).

### **Physiological Mechanisms of Satiety**

**1. The Glucostatic Hypothesis**
*   The discharge of neurons in the ventromedial hypothalamus depends heavily on their own glucose utilization.
*   Following a meal, the plasma glucose concentration rises.
*   This rise increases the activity of the satiety center neurons.
*   The increased discharge inhibits the feeding center, leading to a feeling of fullness. This mechanism allows the Adrenal Gland to act as a glucostat.

**2. Integration via the Arcuate Nucleus**
The [[arcuate nucleus]] of the hypothalamus is a major convergence site for peripheral signals (hormones and nutrients) and relays information to the ventromedial hypothalamus and the paraventricular nucleus (PVN). It contains two distinct populations of neurons:
*   **POMC/CART neurons:** Produce alpha-melanocyte-stimulating hormone (α-MSH) and cocaine- and amphetamine-regulated transcript. Activation of these neurons **decreases food intake** (anorexigenic effect) and increases energy expenditure.
*   **AGRP/NPY neurons:** Produce agouti-related protein and neuropeptide Y. Activation of these neurons **increases food intake** (orexigenic effect) and decreases energy expenditure. 
*   *Note:* AGRP acts as an endogenous antagonist at the [[melanocortin receptors]] (MCR-3 and MCR-4) in the paraventricular nucleus, blocking the satiety effects of α-MSH.

### **Hormonal Regulation of the Satiety Center**

The satiety center is regulated by a variety of peripheral hormonal signals that cross the Blood-Brain Barrier or act on the arcuate nucleus.

| Hormone | Source | Effect on Satiety | Mechanism of Action |
| :--- | :--- | :--- | :--- |
| **[[Leptin]]** | Adipose tissue | Promotes Satiety | Stimulates POMC/CART neurons and inhibits AGRP/NPY neurons; indicates adequate fat stores. |
| **[[Insulin]]** | Beta cells of pancreas | Promotes Satiety | Similar to leptin; acts on the arcuate nucleus to suppress appetite and reflect acute nutrient abundance. |
| **[[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK)** | I cells of duodenum | Promotes Satiety (Short-term) | Released in response to fatty acids and peptides; activates vagus nerve sensory afferents to signal satiation and terminate a meal. |
| **[[Peptide YY]] (PYY)** | L cells of intestine | Promotes Satiety | Released in response to luminal lipids; directly suppresses appetite. |
| **Glucagon-like peptide 1 (GLP-1)** | L cells of intestine | Promotes Satiety | Enhances glucose tolerance and suppresses meal size. |
| **[[Ghrelin]]** | Oxyntic glands of stomach | Inhibits Satiety (Promotes Hunger) | The "hunger hormone." Peaks during fasting; activates AGRP/NPY neurons to stimulate food intake. |

### **Other Factors Influencing Satiety**
*   **Gastrointestinal Distension:** Stretch inhibitory signals from the stomach and duodenum are transmitted via the vagus nerve to directly suppress the feeding center and promote satiety.
*   **Oral Receptors:** Chewing, salivation, swallowing, and tasting "meter" the food passing through the mouth. After a certain amount has passed, the feeding center is temporarily inhibited (lasting 20-40 minutes) even if the GI tract is not fully distended.

### **Pathophysiology and Clinical Correlates**

*   **Lesions of the Satiety Center:** Bilateral destruction of the ventromedial hypothalamus removes the inhibitory control over the feeding center. The animal or patient cannot be satiated, leading to hyperphagia (voracious and continuous eating) and tremendous hypothalamic obesity (often reaching up to four times normal body weight).
*   **Stimulation of the Satiety Center:** Artificial electrical stimulation of the ventromedial hypothalamus causes complete satiation. The subject will exhibit aphagia (refusal to eat) even in the presence of highly appetizing food.
*   **Genetic Obesity:** Mutations in the melanocortin receptors (especially MCR-4) or the POMC gene disrupt the normal satiety signaling pathways from the arcuate nucleus to the paraventricular nucleus, representing the most common monogenic causes of severe, early-onset human obesity.

> [!warning] Diagram Alert
> Flowchart showing the interaction between the ventromedial hypothalamus, lateral hypothalamus, and the arcuate nucleus in the regulation of food intake, including hormonal inputs like Leptin, Insulin, and Ghrelin

> **Mnemonic for Hypothalamic Centers:**
> *   **V**entro**M**edial Hypothalamus = **V**ery **M**uch Full (Satiety Center)
> *   **L**ateral **H**ypothalamus = **L**ets **H**unger (Feeding Center)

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
