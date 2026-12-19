---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 835
Date: 2026-09-15
Time: 11:10
video link:
---

# Thyrotropin-Releasing Hormone

### Structure and Synthesis of Thyrotropin-Releasing Hormone

**Thyrotropin-Releasing Hormone (TRH)** is a vital hypothalamic hormone that serves as the primary regulator of the hypothalamo-pituitary-thyroid axis. 

*   **Chemical Nature:** TRH is an oligopeptide consisting of exactly 3 [[amino acids]] (a tripeptide). 
*   **Unique Features:** It features cyclization of a [[glutamine]] at its N-terminus (pyro-Glu) and an amidated C-terminus. 
*   **Precursor:** It is synthesized from a much larger prohormone precursor called **prepro-TRH**, which uniquely contains **six copies** of the TRH sequence.
*   **Source:** TRH is synthesized primarily by the parvocellular neurons located in the **paraventricular nucleus (PVN)** of the Adrenal Gland.

### Transport and Mechanism of Action

1.  **Axonal Transport:** After synthesis in the paraventricular nucleus, TRH is transported down the axons to nerve terminals located in the **median eminence**.
2.  **Vascular Delivery:** Upon stimulation, TRH is secreted from the nerve endings into the primary capillary plexus. It travels via the **hypothalamo-hypophysial portal vessels** directly to the sinuses of the **anterior pituitary gland** (adenohypophysis).
3.  **Cellular Signaling:** In the anterior pituitary, TRH binds to specific **[[G-protein coupled receptors]]** (TRH receptors) on the surface of target cells. 
4.  **Second Messengers:** Receptor activation primarily triggers the **phospholipase C pathway**, leading to an increase in intracellular [[calcium]] (via inositol triphosphate or IP3) and diacylglycerol (DAG), which subsequently drives hormonal exocytosis and gene transcription.

> [!warning] Diagram Alert
> Hypothalamic-pituitary-thyroid axis showing TRH secretion from the paraventricular nucleus, transport via the portal system to the anterior pituitary, and negative feedback by T3 and T4

### Physiological Functions

TRH exerts its actions on two distinct types of endocrine cells located within the anterior pituitary:

*   **Action on [[Thyrotropes]]:** TRH strongly stimulates both the synthesis and the pulsatile secretion of **[[Thyroid-Stimulating Hormone]] (TSH)** (also known as thyrotropin).
*   **Action on [[Lactotropes]]:** TRH acts as a potent stimulator for the synthesis and secretion of **[[Prolactin]]**. *(Note: Though [[Dopamine Precursor - Levodopa|dopamine]] is the primary inhibitor of prolactin, TRH serves as a major stimulatory factor, particularly clinically relevant in primary hypothyroidism).*

> **Mnemonic:** 
> To remember the two hormones stimulated by TRH, remember **"TRH"** = **T**SH & **R**eally **H**igh **P**rolactin. 

### Regulation of TRH Secretion

The secretion of TRH is finely tuned by both neural inputs and [[negative feedback mechanisms]] to maintain Functional Organization Of The Human Body And Control Of Internal Environment of the body's metabolic rate.

#### 1. Negative Feedback Control
*   **[[Thyroid Hormones]]:** Circulating free **[[Triiodothyronine]] (T3)** and **[[Thyroxine]] (T4)** exert a direct inhibitory negative feedback effect. High levels of T3 (which is often converted from T4 intracellularly via deiodinase enzymes) repress the expression of the prepro-TRH gene in the hypothalamus.

#### 2. Environmental and Neural Stimuli
*   **Circadian Rhythm:** TRH and TSH secretion follow a diurnal rhythm, with peak levels occurring during the overnight hours and lowest levels occurring around dinner time.
*   **Temperature:** Exposure to cold stimulates TRH secretion. This response is highly significant in human infants to generate heat (via [[thyroid hormone thermogenesis]]) but is generally negligible in adults.
*   **Stress & Fasting:** Unlike the [[corticotropin-releasing hormone]] (CRH) axis which is activated by stress, **TRH secretion is inhibited by stress**.

| Modulator | Effect on TRH Secretion | Mechanism/Notes |
| :--- | :--- | :--- |
| **Cold Exposure** | **Stimulates** | Primarily functional in infants; triggers calorigenesis. |
| **Triiodothyronine (T3) / Thyroxine (T4)** | **Inhibits** | Classic [[Feedback Regulation#Negative Feedback Mechanism\|negative feedback mechanism]] downregulating prepro-TRH expression. |
| **Physical Stress** | **Inhibits** | Represses the axis to conserve energy during systemic threats. |
| **[[Starvation]] / Fasting** | **Inhibits** | Prevents excessive [[Cellular Metabolism\|metabolism]] and wasting during low caloric intake. |
| **Severe Infection** | **Inhibits** | Contributes to "euthyroid sick syndrome" seen in chronic illnesses. |

### Applied Physiology and Clinical Significance

*   **Hypothalamic Hypothyroidism (Tertiary Hypothyroidism):** If the hypothalamus is damaged (e.g., via tumor, trauma, or radiation), TRH secretion fails. This leads to reduced TSH and secondary failure of the [[thyroid gland]] to produce thyroid hormones.
*   **[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]] due to Primary Hypothyroidism:** When the thyroid gland fails (primary hypothyroidism), low levels of T3 and T4 remove the negative feedback on the hypothalamus. This results in a massive compensatory hypersecretion of TRH. Because TRH also stimulates lactotropes, the excessively high TRH levels can cause clinically significant hyperprolactinemia, leading to galactorrhea and [[amenorrhea]] in females.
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
