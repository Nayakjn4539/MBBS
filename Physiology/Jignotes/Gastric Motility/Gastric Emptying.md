---
status: pending
tags: []
subject: Physiology
topic: Gastric Motility
up: 683
---
# Gastric Emptying

Gastric emptying is the physiological process by which the stomach delivers its mixed and ground contents, known as chyme, into the [[Parts of GI System|duodenum]] at a controlled rate. This process ensures that the small intestine has adequate time for the neutralization of gastric acid, as well as the optimal digestion and absorption of nutrients. 

### Mechanism of Gastric Emptying
The distal portion of the stomach (the antrum) is primarily responsible for mixing and emptying. 
*   **Pyloric Pump**: As stomach contractions move towards the pyloric sphincter, they become intense peristaltic contractions called the pyloric pump. These contractions generate the high pressure needed to push chyme through the pylorus.
*   **Pyloric Sphincter**: Under resting conditions, the pyloric sphincter remains tonically contracted, allowing only fluids and highly liquefied chyme to pass. With every action of the pyloric pump, the sphincter partially opens to allow a few milliliters of chyme to enter the duodenum. 

> [!warning] Diagram Alert
> Schematic representation of the pyloric pump action and the controlled release of chyme through the pyloric sphincter into the duodenum

---

### Factors Regulating Gastric Emptying

The regulation of gastric emptying involves a balance between stimulatory factors arising from the stomach and powerful inhibitory factors arising from the duodenum. 

#### 1. Gastric Factors (Promote Emptying)
Factors intrinsic to the stomach generally facilitate the emptying of its contents.
*   **Gastric Distension**: Increased volume of food stretches the stomach wall, stimulating local myenteric reflexes and central vagovagal reflexes. This greatly accentuates the activity of the pyloric pump and simultaneously inhibits (relaxes) the pyloric sphincter.
*   **Hormonal Control**: [[Gastrin]], released from G cells in the antrum in response to meat and protein breakdown products, strongly stimulates the secretion of highly acidic gastric juice. It also has a moderate stimulatory effect on gastric motor functions, specifically enhancing the activity of the pyloric pump. 

#### 2. Duodenal Factors (Inhibit Emptying)
The duodenum provides powerful negative feedback to slow down gastric emptying when the volume of chyme exceeds the intestine's capacity to process it. 

**A. Enterogastric Nervous Reflexes**
When food enters the duodenum, multiple nervous reflexes are initiated to inhibit the pyloric pump and increase the tone of the pyloric sphincter. These are mediated by three neural routes:
1.  Directly via the [[enteric nervous system]] in the gut wall.
2.  Through extrinsic nerves to the prevertebral sympathetic ganglia and back through inhibitory sympathetic nerve fibers.
3.  Through the vagus nerves to the brain stem, inhibiting normal excitatory vagal signals.

*Triggers for the Enterogastric Reflex include:*
*   Distension of the duodenum.
*   Irritation of the duodenal mucosa.
*   High acidity of duodenal chyme (pH dropping below 3.5 to 4).
*   Presence of protein and fat breakdown products.
*   Hyperosmolality or hypo-osmolality of the chyme (to prevent rapid fluid shifts).

**B. Hormonal Factors**
Hormones released by the upper small intestine in response to specific nutrients (especially fats) strongly inhibit gastric emptying.
*   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK)**: The most potent inhibitor. Released from I cells in the duodenum and jejunum in response to fat and protein breakdown products. CCK acts as a competitive inhibitor of gastrin to block increased stomach motility and stimulates gallbladder contraction.
*   **[[Secretin]]**: Released from S cells in the duodenal mucosa in response to gastric acid. 
*   **[[Gastric Inhibitory Peptide]] (GIP)**: Released from the upper small intestine in response to fat and carbohydrates.
*   **Other Peptides**: [[Vasoactive intestinal peptide]] (VIP) and [[Peptide YY]] (PYY) also contribute to slowing propulsive motility.

**Mnemonic for Hormones Inhibiting Gastric Emptying:**
**"C**an't **S**tomach **G**roceries"
*   **C** = **C**CK (Cholecystokinin)
*   **S** = **S**ecretin
*   **G** = **G**IP (Gastric Inhibitory Peptide)

---

### Rate of Emptying Based on Food Type

The macronutrient composition of a meal dictates how quickly it leaves the stomach:
1.  **Carbohydrates**: Empty the fastest.
2.  **Proteins**: Empty at a moderate rate.
3.  **Fats**: Empty the slowest (can take several hours due to strong CCK-mediated inhibition).

> [!warning] Diagram Alert
> Graph showing the comparative rates of gastric emptying for a carbohydrate-rich meal, a protein-rich meal, and a fat-rich meal over time

---

### Summary of Influencing Factors

| Factor | Source | Effect on Gastric Emptying | Primary Mechanism/Trigger |
| :--- | :--- | :--- | :--- |
| **Gastric Distension** | Stomach | **Promotes** | Stretch receptors activate myenteric reflexes and vagovagal reflexes. |
| **Gastrin** | Stomach | **Promotes** | Enhances pyloric pump activity in response to proteins. |
| **Enterogastric Reflex** | Duodenum | **Inhibits** | Neural feedback triggered by acid, distension, hypertonicity, or mucosal irritation. |
| **Cholecystokinin (CCK)** | Duodenum | **Inhibits** | Released by I cells in response to fats; inhibits pyloric pump. |
| **Secretin** | Duodenum | **Inhibits** | Released by S cells in response to acidic chyme. |
| **Gastric Inhibitory Peptide** | Small intestine| **Inhibits** | Released in response to fats and carbohydrates. |

---

### Clinical and Applied Physiology

#### Dumping Syndrome
This occurs when the stomach empties its contents too rapidly into the jejunum. It is a common complication after gastric surgeries (e.g., [[gastrectomy]] or gastric bypass surgery). 
*   **Pathophysiology**: The rapid entry of a hypertonic meal draws a massive amount of fluid from the blood into the intestinal lumen via osmosis.
*   **Symptoms**: Leads to hypovolemia, [[Postural Hypotension|hypotension]], dizziness, sweating, and weakness. A secondary phase of [[Hypoglycemia in neonate|hypoglycemia]] can occur due to a massive release of insulin in response to the rapid carbohydrate load.

#### Vagotomy and Gastric Stasis
*   **Pathophysiology**: Vagal stimulation promotes gastric emptying. Surgical sectioning of the vagus nerve (often done historically to treat severe [[peptic ulcer disease]]) results in the loss of parasympathetic excitatory signals.
*   **Consequence**: Leads to severe delayed emptying (gastroparesis) and gastric stasis. 
*   **Management**: A vagotomy is typically accompanied by a drainage procedure such as a pyloroplasty (widening the pylorus) or a gastrojejunostomy to ensure food can properly exit the stomach.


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
