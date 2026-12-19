---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 910
---

# Fight-or-Flight Response

### Definition and Concept

The fight-or-flight response (also known as the sympathetic alarm reaction or mass discharge) is an integrated physiological mechanism that prepares the body to cope with emergency situations. It allows an individual to decide whether to stand and fight or flee from danger. This widespread response is mediated by the continuous interaction of the sympathoadrenal medullary system and the hypothalamic-pituitary-adrenal axis.

### Major Triggers

The response is evoked by various physical, emotional, or biological stressors, including:

- [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]
- Hypovolemia
- [[Hypothermia]]
- Severe pain or physical trauma
- Intense emotions (fear, anxiety, anger)

> [!warning] Diagram Alert
> Flowchart demonstrating the stress response starting from the hypothalamus, leading to sympathetic nerve activation, adrenal medulla stimulation, and the subsequent release of epinephrine and norepinephrine into the bloodstream

### Pathophysiology and Mechanism of Action

During critical situations, the Adrenal Gland sends signals down the spinal cord to preganglionic sympathetic fibers. These fibers release [[acetylcholine]], which binds to [[nicotinic receptors]] on the chromaffin cells of the [[adrenal medulla]].
This causes a massive [[exocytosis]] of secretory granules, releasing large quantities of [[catecholamines]] into the systemic circulation:

1.  **[[Epinephrine]]** (~80-85% of secretion)
2.  **[[Norepinephrine]]** (~10-20% of secretion)
3.  **[[Dopamine Precursor - Levodopa|Dopamine]]** (~1-3% of secretion)

These circulating catecholamines bind to specific [[adrenergic receptors]] (α1, α2, β1, β2, β3) on distant target cells to elicit rapid, body-wide changes.

### Systemic Effects of the Fight-or-Flight Response

| Organ System         | Physiological Response                                  | Receptor Involved           | Functional Purpose                                                               |
| :------------------- | :------------------------------------------------------ | :-------------------------- | :------------------------------------------------------------------------------- |
| **Cardiovascular**   | Increased heart rate (tachycardia) & [[cardiac output]] | β1                          | Pumps more blood to vital organs                                                 |
| **Cardiovascular**   | Increased myocardial contractility                      | β1                          | Enhances pumping efficiency                                                      |
| **Blood Vessels**    | Vasodilation in active skeletal muscle                  | β2                          | Increases oxygen and nutrient delivery to muscles                                |
| **Blood Vessels**    | Vasoconstriction in skin, gut, and kidneys              | α1                          | Shunts blood away from non-essential organs                                      |
| **Respiratory**      | Bronchodilation & increased respiratory rate            | β2                          | Maximizes oxygen intake and gas exchange                                         |
| **Metabolic**        | Increased [[glycogenolysis]] & [[gluconeogenesis]]      | β2                          | Raises [[Blood glucose homeostasis\|blood glucose]] levels for immediate energy  |
| **Metabolic**        | Increased [[lipolysis]]                                 | β1, β3                      | Releases [[free fatty acids]] as an alternative fuel source                      |
| **Eyes**             | Mydriasis (pupil dilation)                              | α1                          | Increases visual field and lets more light into the eye                          |
| **Gastrointestinal** | Relaxation of GI smooth muscle; sphincter contraction   | α1, β2                      | Halts digestion to conserve energy                                               |
| **Urinary**          | Relaxation of detrusor muscle; sphincter contraction    | α1, β2                      | Prevents urination (urinary retention)                                           |
| **Skin**             | Piloerection & increased sweating                       | α1, Sympathetic Cholinergic | Heat dissipation; makes body appear larger                                       |
| **Blood & Spleen**   | Splenic contraction                                     | α1                          | Injects concentrated red blood cells into circulation (increases hematocrit) |

### Detailed Metabolic and Nervous System Changes

#### 1. Carbohydrate and Fat Metabolism

The response heavily favors energy mobilization to fuel actively contracting skeletal muscle and the brain:

- **Hyperglycemia:** Epinephrine directly stimulates glycogenolysis in the liver and muscles. It also promotes hepatic gluconeogenesis.
- **Hormonal Shift:** Stimulates [[glucagon]] secretion (via β2) and inhibits [[insulin]] secretion (via α2), ensuring glucose remains in the blood for vital tissues.
- **Lipid Mobilization:** Activates [[hormone-sensitive lipase]], leading to profound lipolysis and the conversion of free fatty acids into [[ketone bodies]] (ketogenic action) in the liver.

#### 2. Calorigenesis

- Increases the [[basal metabolic rate]] (BMR) by 10% to 15%.
- Enhances non-shivering [[thermogenesis]] and heat production.

#### 3. Central Nervous System (CNS)

- Circulating catecholamines activate the [[reticular activating system]] in the brainstem.
- This results in increased mental alertness, arousal, heightened focus, anxiety, and sometimes coarse tremors of the extremities.

> **Mnemonic for the Fight-or-Flight Response: "SPEED"**
>
> - **S**weating & Sphincter contraction (GI/GU)
> - **P**upil dilation (Mydriasis)
> - **E**nergy mobilization (Increased Blood Glucose & Free Fatty Acids)
> - **E**levated Heart Rate, Contractility, & Blood Pressure
> - **D**igestion & Diuresis halted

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
