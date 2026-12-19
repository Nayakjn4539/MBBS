---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 882
---

# Basal Metabolic Rate and Thyroid Hormone

### Regulation of Basal Metabolic Rate by Thyroid Hormones

[[Thyroid hormones]], specifically [[Thyroxine]] (T4) and [[Triiodothyronine]] (T3), are the primary regulators of the body's [[Basal Metabolic Rate]] (BMR). They govern the fundamental rate of oxygen consumption and energy expenditure in resting cells.

#### Cellular and Molecular Mechanisms
Thyroid hormones increase the BMR through highly coordinated intracellular and genomic effects:
*   **Mitochondrial Biogenesis and Activity:** T3 significantly increases the size, number, and total surface area of [[mitochondria]]. It promotes the synthesis of mitochondrial cytochromes and directly enhances cytochrome oxidase activity, driving up oxidative phosphorylation.
*   **Activation of the Na+-K+ ATPase pump:** Thyroid hormones upregulate the synthesis and activity of the [[Na+-K+ ATPase]] enzyme in the [[cell membrane]]. Because this pump utilizes a massive amount of ATP, its continuous operation heavily drives cellular energy expenditure and raises the BMR.
*   **Nuclear Gene Transcription:** T4 is converted into the more active T3 by intracellular deiodinases. T3 binds to the nuclear Thyroid hormone receptor (TR), forming a heterodimer with the Retinoid X receptor (RXR). This complex binds to the Thyroid hormone response element (TRE) on DNA, upregulating the transcription of numerous metabolic enzymes.

> [!warning] Diagram Alert
> Flowchart illustrating T3 entering the cell, binding to the nuclear TR/RXR heterodimer, initiating gene transcription, and subsequently increasing mitochondrial number and Na+-K+ ATPase pumps

#### Target Tissues and Exceptions
The calorigenic effect (increased oxygen consumption) of thyroid hormones is observed in almost all body tissues, such as skeletal muscle, liver, heart, and kidneys. However, there are highly specific exceptions where thyroid hormones do **not** increase oxygen consumption.

**Mnemonic to remember the exceptions:** **SPLAT U**
*   **S**pleen
*   **P**ituitary (Anterior)
*   **L**ymph nodes
*   **A**dult brain
*   **T**estes
*   **U**terus

#### Quantitative Impact on BMR
*   **Normal State:** In a resting human, normal oxygen consumption is approximately 250 mL/min. 
*   **[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]:** Oxygen consumption can increase to 400 mL/min. BMR increases to +60% to +100% above normal.
*   **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]:** Complete lack of thyroid secretion causes the BMR to fall by -40% to -50% below normal.

#### Intermediary Metabolism Fueling the BMR
To sustain the high basal metabolic rate, thyroid hormones accelerate the metabolism of all major macronutrients:
1.  **Carbohydrate metabolism:** Upregulates intestinal glucose absorption, hepatic [[gluconeogenesis]], and [[glycogenolysis]] to ensure a steady supply of fuel.
2.  **Fat metabolism:** Enhances [[lipolysis]] from adipose tissue, mobilizing free fatty acids for oxidation. It also drastically reduces plasma cholesterol levels.
3.  **[[Metabolic Changes During Lactation#Protein Metabolism|Protein metabolism]]:** Increases both protein synthesis and protein catabolism. In excess levels, protein catabolism dominates, leading to [[Kwashiorkor|muscle wasting]].

#### Calorigenic Action and Thermogenesis
Because the process of generating ATP and burning macronutrients is inherently inefficient, much of the energy is released as heat. This heat production secondary to the increased BMR is known as the calorigenic action of thyroid hormones. It plays a critical role in normal temperature regulation and explains the classic thermal symptoms seen in clinical thyroid pathologies.

#### Clinical Correlations: BMR Dysfunctions

| Clinical Parameter | Hyperthyroidism | Hypothyroidism |
| :--- | :--- | :--- |
| **BMR Levels** | Highly elevated (+60% to +100%) | Drastically reduced (-40% to -50%) |
| **Temperature Tolerance** | Heat intolerance due to excess heat production | Cold intolerance due to lack of thermogenesis |
| **Body Weight** | Weight loss despite hyperphagia (increased appetite) | Weight gain despite poor appetite |
| **Skin Signs** | Warm, moist skin with excessive sweating | Dry, cold, and yellowish skin (due to [[Vitamin A#Carotenemia\|carotenemia]]) |
| **Energy Levels** | Extreme fatigue paired with an inability to sleep (insomnia) | Lethargy, weakness, and extreme somnolence (sleeping 12-14 hours/day) |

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
