---
status: pending
tags: []
subject: Obstetrics
topic: Normal Puerperium
up: 92
---

# Physiology of Lactation

The physiology of [[Physiology of Lactation|lactation]] is a complex, continuous process that involves the preparation of the breasts during pregnancy, the initiation of milk secretion following delivery, and the maintenance of milk production through the continuous suckling of the infant. It is governed by a delicate interplay of endocrinological changes and neuroendocrine reflexes. 

#### Stages of Lactation
The process of lactation is classically divided into four distinct physiological stages:

1. **[[Mammogenesis]] (Preparation of breasts):**
   * *During pregnancy:* The mammary glands undergo extensive proliferation and lobuloalveolar development under the influence of [[estrogen]], [[progesterone]], and human placental lactogen.
   * Despite high levels of [[prolactin]] during pregnancy, actual milk secretion is inhibited by the high circulating levels of placental estrogen and progesterone.

2. **[[Lactogenesis]] (Synthesis and secretion of milk):**
   * *Stage I (Secretory differentiation):* Occurs from mid-pregnancy to late pregnancy. The alveolar cells differentiate into secretory cells capable of producing [[colostrum]].
   * *Stage II (Secretory activation):* Triggered by the delivery of the placenta. The sudden drop in circulating estrogen and progesterone removes the inhibitory effect on prolactin receptors in the breast tissue. Copious milk production ensues, typically coming in around day 2 to 3 of the puerperium.

3. **[[Galactopoiesis]] (Maintenance of lactation):**
   * For the continuous secretion of milk, regular nursing effort by the infant is essential. 
   * It relies primarily on the prolactin reflex and adequate emptying of the breasts.

4. **[[Galactokinesis]] (Ejection of milk):**
   * The active transfer of milk from the alveolar lumen into the lactiferous ducts and out through the nipple. This is mediated by the oxytocin reflex.

---

#### Hormonal Control of Lactation
The secretory activity of the mammary glands is governed by an intricate mix of primary and supportive hormones.

* **Prolactin:**
  * A polypeptide hormone synthesized by the lactotrophic cells of the anterior pituitary gland. 
  * *Primary action:* Stimulates the alveolar epithelial cells to synthesize milk components (protein, lactose, fat).
  * Its secretion is normally kept under constant inhibitory control by the [[Adrenal Gland\|hypothalamus]] via [[Dopamine Precursor - Levodopa|dopamine]] (also known as prolactin-inhibiting factor).
* **[[Oxytocin]]:**
  * Synthesized in the paraventricular nuclei and supraoptic nuclei of the hypothalamus and stored in the posterior pituitary gland.
  * *Primary action:* Stimulates the contraction of the myoepithelial cells surrounding the [[alveoli]], forcing milk into the ductal system.
* **Supportive Hormones:**
  * [[Glucocorticoids]], [[growth hormone]], [[thyroxine]], and [[insulin]] play permissive roles by facilitating the metabolic environment required for high-energy milk synthesis.

*Mnemonic to remember the core actions:* 
**PRO**lactin = **PRO**duction of milk.
**O**xytocin = **O**utput (Ejection) of milk.

---

#### The Neuroendocrine Reflexes
Breastfeeding operates via a positive feedback loop consisting of two major neuroendocrine reflexes triggered by the suckling stimulus.

**1. The Prolactin Reflex (Milk Production Reflex)**
* As the baby sucks at the areola, sensory nerve impulses travel from the nipple via the thoracic sensory nerves to the spinal cord and up to the hypothalamus.
* These impulses inhibit the release of dopamine, thereby releasing the anterior pituitary gland from inhibition.
* Prolactin is secreted into the bloodstream, travels to the breast, and stimulates the alveoli to produce milk for the *next* feed.

**2. The Oxytocin Reflex (Milk Ejection Reflex / Let-down Reflex)**
* The same sensory impulses from suckling reach the hypothalamus and stimulate the posterior pituitary gland.
* Oxytocin is released in pulses into the maternal circulation.
* Reaching the breast, oxytocin causes the myoepithelial cells to contract, actively squeezing the already-produced milk out of the alveoli into the lactiferous sinuses.
* *Note:* This reflex can be conditioned. The sound of the baby crying or the mother thinking about the baby can trigger oxytocin release, while severe anxiety, pain, or stress can inhibit it.

> [!warning] Diagram Alert
> Flowchart demonstrating the lactation reflex arc illustrating the role of the suckling stimulus, sensory nerve pathways to the hypothalamus, subsequent activation of anterior and posterior pituitary glands, and the target actions of prolactin and oxytocin on the breast

---

#### Composition of Colostrum vs. Mature Breast Milk
Colostrum is the deep yellow serous fluid secreted for the first few days post-delivery. It gradually transitions to mature [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]]. Colostrum is richer in [[Protein|proteins]] and immunological factors (like [[IgA]]), while mature milk is richer in fat and [[carbohydrates]] to support rapid neonatal growth.

| Component | Colostrum (%) | Breast milk (%) |
| :--- | :--- | :--- |
| **Protein** | 8.6 | 1.2 |
| **Fat** | 2.3 | 3.2 |
| **Carbohydrate** | 3.2 | 7.5 |
| **Water** | 86 | 87 |

---

#### Pharmacological Therapeutics in Lactation

**Lactation Failure and Galactagogues**
Inadequate milk production may result from infrequent suckling, anxiety, or endogenous suppression. Unrestricted, frequent feeding is the primary management.
* **Galactagogues** are drugs that increase milk production by antagonizing dopamine receptors, thereby increasing prolactin levels.
* Examples include [[Metoclopramide]] (10 mg thrice daily) and [[Domperidone]].
* Intranasal oxytocin can also be used to facilitate the let-down reflex by contracting myoepithelial cells.

**Suppression of Lactation**
Suppression may be medically indicated in cases of stillbirth, puerperal psychosis, active maternal [[tuberculosis]], or when the mother is on contraindicated medications (e.g., anticancer drugs, radioactive materials).
* **Cabergoline:** The current drug of choice. It is a long-acting dopamine agonist (e.g., 1 mg single dose or 0.25 mg BD for 2 days).
* **[[Bromocriptine]]:** Formerly used but largely abandoned due to high risks of adverse effects like [[Systemic hypertension|hypertension]], [[seizures]], and thromboembolic events.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
