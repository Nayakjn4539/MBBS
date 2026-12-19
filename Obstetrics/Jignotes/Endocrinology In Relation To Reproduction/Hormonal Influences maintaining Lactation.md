---
status: pending
tags: []
subject: Obstetrics
topic: Endocrinology In Relation To Reproduction
up: 49
---
# Hormonal Influences maintaining Lactation

### Overview of Lactation Stages

The physiological process of breast milk production and secretion is divided into four distinct phases, each governed by a specific set of hormones. The maintenance of established [[Physiology of Lactation|lactation]] specifically refers to **[[Galactopoiesis]]**. 

| Phase of Lactation | Clinical Definition | Major Hormonal Influences |
| :--- | :--- | :--- |
| **[[Mammogenesis]]** | Growth and development of the mammary glands | [[Estrogen]], [[Progesterone]], [[Prolactin]], Human placental lactogen |
| **[[Lactogenesis]]** | Initiation of milk secretion | Prolactin |
| **[[Galactokinesis]]** | Ejection of milk or let-down reflex | [[Oxytocin]] |
| **Galactopoiesis** | Maintenance of established lactation | Prolactin, Oxytocin, and supportive metabolic hormones |

*Mnemonic to remember the stages of lactation:*
**M**y **L**ittle **G**iant **G**oat
**M**ammogenesis ➔ **L**actogenesis ➔ **G**alactokinesis ➔ **G**alactopoiesis

---

### Key Hormones Maintaining Lactation

The continuous maintenance of milk production and delivery requires the delicate interplay of two primary hormones—Prolactin and Oxytocin—driven heavily by the mechanical stimulus of the infant's nursing.

#### 1. Prolactin (The Milk Producing Hormone)
Prolactin is the absolute prerequisite for the ongoing synthesis and secretion of [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] into the [[alveoli]]. 
*   **Source:** It is a polypeptide hormone synthesized and secreted by the lactotrophic cells of the anterior pituitary gland. 
*   **Structural Similarity:** It is structurally similar to [[growth hormone]] and human placental lactogen.
*   **Mechanism of Action:** It acts directly on the prolactin receptors located in the [[Simple diffusion|epithelial cells]] of the mammary alveoli to stimulate the continuous secretion of milk.
*   **Regulation:** Prolactin is under tonic inhibitory control by the [[Adrenal Gland\|hypothalamus]] via the secretion of [[Dopamine Precursor - Levodopa|dopamine]] (also known as prolactin-inhibiting factor). Suckling blocks this dopamine release, thereby allowing prolactin levels to surge.

#### 2. Oxytocin (The Milk Ejecting Hormone)
While prolactin produces the milk, Oxytocin is responsible for propelling it out of the alveoli and into the infant's mouth (the **let-down reflex** or Galactokinesis). Without oxytocin, milk accumulates in the breasts, leading to [[Breast feeding problems#Breast Engorgement|breast engorgement]] and subsequent cessation of lactation.
*   **Source:** It is synthesized in the hypothalamus and transported down nerve fibers to be stored in the posterior pituitary gland.
*   **Mechanism of Action:** Released in pulsatile bursts in response to suckling, it acts on the star-shaped myoepithelial cells that surround the lactiferous ducts and alveoli. It forces these cells to contract, squeezing milk into the larger ducts. 

#### 3. Supportive Metabolic Hormones
In addition to the primary drivers, the secretory activity of the mammary glands requires a supportive nutritional and metabolic environment. These hormones do not initiate lactation but directly or indirectly enhance and maintain the secretory activity of the breast:
*   **[[Glucocorticoids]]** 
*   **Growth hormone**
*   **[[Thyroxine]]**
*   **[[Insulin]]**

---

### The Lactation Reflex Arc

The physiological maintenance of lactation relies heavily on a neuroendocrine reflex arc triggered by the infant. Regular nursing is essential to ensure a continuous supply of milk. 

1.  **Afferent Pathway (Neural):** The infant suckling the areola and nipple stimulates sensory nerve endings. These nerve impulses travel via the intercostal nerves to the spinal cord and ascend to the hypothalamus.
2.  **Efferent Pathway (Endocrine):** 
    *   *Inhibition:* The hypothalamus decreases the release of dopamine, lifting the inhibition on the anterior pituitary gland, which subsequently secretes Prolactin to make more milk.
    *   *Stimulation:* The hypothalamus triggers the posterior pituitary gland to release stored Oxytocin into the bloodstream, causing the myoepithelial cells to contract and eject milk.

> [!warning] Diagram Alert
> diagram showing the lactation reflex arc detailing the neural afferent pathways from the breast to the hypothalamus and the endocrine efferent pathways involving prolactin and oxytocin release from the pituitary gland to the breast

---

### Clinical Correlates in Maintaining Lactation

*   **Frequent Emptying:** Frequent feedings (8–12 feeds per 24 hours) ensure continuous stimulation of the Lactation reflex arc, which is required to keep Prolactin levels consistently elevated. Furthermore, effective milk transfer relies on a good latch-on where the infant's mouth covers the areola to compress the lactiferous sinuses.
*   **Use of Galactogogues:** If non-pharmacological techniques fail, medications that antagonize dopamine receptors (e.g., [[Metoclopramide]], [[Domperidone]]) can be used. By blocking the inhibitory effect of dopamine on the anterior pituitary, these drugs artificially elevate Prolactin levels to increase milk production.
*   **Suppression of Lactation:** Conversely, if lactation needs to be suppressed (e.g., following a stillbirth or due to maternal [[HIV  AIDS|HIV infection]]), a dopamine agonist like Cabergoline or [[Bromocriptine]] is administered to strongly inhibit Prolactin secretion.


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
