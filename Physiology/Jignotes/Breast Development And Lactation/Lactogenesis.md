---
status: pending
tags: []
subject: Physiology
topic: Breast Development And Lactation
up: 1076
---

# Lactogenesis

### Phases of Lactation
Lactation occurs in four distinct, sequential physiological phases. 
*   **[[Mammogenesis]]**: Growth and development of the mammary glands and breast tissue.
*   **Lactogenesis**: The initiation of milk synthesis and secretion by the alveolar epithelium.
*   **[[Galactokinesis]]**: The expulsion or ejection of milk from the breast (milk let-down reflex).
*   **[[Galactopoiesis]]**: The maintenance of continuous milk production and secretion.

**Mnemonic for Stages of Lactation:**
**M**oms **L**ove **G**iving **G**allons!
**M**ammogenesis â†’ **L**actogenesis â†’ **G**alactokinesis â†’ **G**alactopoiesis

---

### Lactogenesis: Process of Synthesis & Milk Secretion
Lactogenesis specifically refers to the cellular changes by which the mammary alveolar cells acquire the ability to synthesize, store, and secrete milk. 

#### 1. Timing and Triggers
*   **Late Pregnancy:** During the final weeks of gestation, the breasts secrete a watery fluid called **[[Colostrum]]**.
*   **Post-Partum Trigger:** True lactogenesis (the secretion of copious mature milk) is triggered 24 to 48 hours after childbirth.
*   **Hormonal Shift:** During pregnancy, high levels of placental [[estrogen]] and [[progesterone]] stimulate breast hypertrophy but physically *block* the actual lactogenic effect of [[prolactin]] on the breast tissue. Following the delivery of the placenta, there is a sudden and dramatic drop in circulating estrogen and progesterone. This abrupt withdrawal removes the inhibitory block, allowing prolactin to exert its full lactogenic effect on the alveolar epithelium.

#### 2. Hormonal Regulation
Prolactin is the principal hormone responsible for lactogenesis.
*   **Source:** Secreted by the lactotrophs (also known as carminophils or acidophils) of the anterior pituitary gland.
*   **Precursor:** Synthesized as Preprolactin â†’ Proprolactin â†’ Prolactin.
*   **Stimulatory Factors:** Thyrotropin releasing hormone (TRH), Prolactin releasing factor (PRF), [[oxytocin]], neurotensin, and the mechanoreceptor stimulus from the suckling/cry of the baby.
*   **Inhibitory Factors:** Prolactin inhibiting factor (which is primarily [[Dopamine Precursor - Levodopa|dopamine]]) and [[somatostatin]]. 

#### 3. Mechanism of Action of Prolactin
Prolactin functions via a specific cell membrane receptor using the **[[JAK-STAT pathway]]**.
1. Prolactin binds to the prolactin receptor (PR) on the cell membrane of the alveolar cell.
2. Activation of Janus kinase (JAK) occurs.
3. JAK phosphorylates the Signal Transducer and Activator of Transcription (STAT) proteins.
4. Phosphorylated STAT translocates to the [[nucleus]] and binds to the [[DNA]].
5. Transcription of specific mRNA occurs, leading to protein synthesis.
6. This promotes the synthesis of key milk components: **Casein** (milk protein), **[[Lactose]]** (milk carbohydrate), and **[[Lipids]]**, as well as the enzymes necessary for their production.

> [!warning] Diagram Alert
> Flowchart illustrating the JAK-STAT pathway of prolactin acting on the mammary alveolar cell to produce casein, lactose, and lipids

---

### Secretions: Colostrum vs. Mature Milk

#### Colostrum
*   Secreted in the later weeks of pregnancy and for the first few days immediately following childbirth.
*   **Appearance/Texture:** Yellowish, thick, and watery fluid.
*   **Composition Highlights:** Extremely rich in [[Protein|proteins]] (up to 8.5%), [[immunoglobulins]] (providing passive immunity), and lactoferrin. It contains considerably less fat and [[carbohydrates]] compared to mature milk.

#### Human Milk
Transitions from colostrum to mature human milk within a few days postpartum. It provides a naturally balanced diet for the infant.
*   **Proteins:** Contains caseinogen and lactalbumin. Milk proteins are easily digested and assimilated in the infant's GI tract because low infant gastric acidity fails to denature them.
*   **Immunity:** Rich in secretory IgA, lactoferrin, and lysozymes protecting against GI infections.
*   **Growth Factors:** Contains [[Lactogenesis|epidermal growth factor]], [[insulin]], and IGF-I.

**Comparison Table: Milk Composition**

| Component | Colostrum (%) | Human Milk (%) | Cow's Milk (%) |
| :--- | :--- | :--- | :--- |
| **Water** | - | 87.0 - 88.5 | 87.0 |
| **Solids** | - | 11.5 - 13.0 | 13.0 |
| **Proteins** | 8.5 | 1.0 - 2.5 | 3.5 |
| **Carbohydrates (Lactose)** | 3.5 | 6.0 - 6.8 | 4.7 - 4.8 |
| **Fat** | 2.5 | 3.5 - 5.0 | 3.5 |
| **Minerals (Na+, K+, Cl-)** | 0.35 | 0.18 - 0.25 | 0.75 |
| **Calcium** | - | 0.03 - 0.04 | 0.14 |

---

### Applied Physiology of Lactogenesis

*   **[[Lactational Amenorrhea]]**: Copious milk production (driven by high prolactin) actively suppresses the secretion of [[gonadotropins]] ([[Follicle-Stimulating Hormone|FSH]] and [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]) and [[Gonadotropin-Releasing Hormone|GnRH]]. This suppression inhibits the [[menstrual cycle]] and [[ovulation]], acting as a natural (though not entirely foolproof) method of contraception during the active breastfeeding period.
*   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] / Prolactinoma**: Excess secretion of prolactin (often from a pituitary adenoma) causes galactorrhea (inappropriate milk secretion) and [[amenorrhea]] in females. In males, it suppresses [[spermatogenesis]] and causes impotency and [[gynecomastia]].
*   **Chiari-Frommel syndrome**: A condition characterized by persistent galactorrhea and amenorrhea following a recent pregnancy, due to continuous excess secretion of prolactin and subsequent inhibition of GnRH.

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
