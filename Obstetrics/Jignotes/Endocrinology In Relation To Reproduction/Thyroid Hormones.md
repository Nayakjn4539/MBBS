---
status: pending
tags: []
subject: Obstetrics
topic: Endocrinology In Relation To Reproduction
up: 47
---

# Thyroid Hormones

### Physiological Alterations in Maternal Thyroid Function

During pregnancy, profound changes occur in the maternal [[thyroid gland]] and its circulating hormones to meet the metabolic demands of the mother and the developing fetus. 

*   **Changes in Thyroxine-Binding Globulin (TBG):** Early in the first trimester, circulating levels of [[thyroxine-binding globulin]] significantly increase, reaching their zenith at about 20 weeks, and stabilizing at approximately double the baseline values for the remainder of the pregnancy. This elevation is driven by two factors:
    *   Increased hepatic synthesis stimulated by high levels of maternal [[estrogen]].
    *   Reduced clearance/metabolism due to increased sialylation and glycosylation of the TBG molecule.
*   **Changes in Total vs. Free Thyroid Hormones:** 
    *   Because of the elevated TBG, **total** serum thyroxine (Total T4) and **total** [[triiodothyronine]] (Total T3) concentrations increase sharply between 6 and 9 weeks of gestation, reaching a plateau around 18 weeks. 
    *   The physiologically active **free** [[thyroxine]] (Free T4) levels rise only slightly in the first trimester, peaking concurrently with [[human chorionic gonadotropin]] (hCG) levels, before returning to normal reference ranges.
*   **The Role of hCG (Gestational Thyrotoxicosis):** human chorionic gonadotropin shares an identical alpha-subunit with [[thyroid-stimulating hormone]] (TSH). High levels of hCG (such as in early pregnancy, multifetal gestation, or molar pregnancy) can weakly stimulate the maternal TSH receptors, leading to increased free T4 and a physiological suppression of maternal TSH.

### Fetal Thyroid Development and Placental Transfer

The developing fetus is entirely reliant on maternal thyroxine during the first trimester, which crosses the placenta in small, but vital, quantities to ensure normal fetal brain development.

*   **Timeline of Fetal Thyroid Function:**
    *   **10–12 weeks:** The fetal thyroid gland begins to concentrate [[iodine]]. 
    *   **20 weeks:** The synthesis and secretion of fetal thyroid hormones commence, driven by the fetal pituitary's secretion of TSH. 
    *   **At birth:** Approximately 30% of the T4 found in the umbilical cord blood is still of maternal origin.

> [!warning] Diagram Alert
> Flowchart detailing the chronological timeline of fetal thyroid development from conception to 20 weeks, highlighting maternal dependency versus fetal autonomy

**Placental Permeability to Thyroid-Related Substances**

| Substance | Crosses Placenta? | Clinical Significance |
| :--- | :--- | :--- |
| **Maternal T4 / T3** | Yes (in small amounts) | Crucial for early fetal neurologic development before 12 weeks. |
| **Thyroid-stimulating hormone (TSH)** | **No** | Fetal thyroid function is independent of maternal TSH. |
| **Thyroid-stimulating immunoglobulins (TSI)** | Yes (IgG antibodies) | Can cause fetal thyrotoxicosis in mothers with [[Graves Disease\|Graves disease]]. |
| **Antithyroid Drugs (PTU / Methimazole)** | Yes | Can cause fetal goitrous hypothyroidism if mother is over-treated. |
| **Iodine** | Yes | Required for fetal thyroid synthesis; excessive doses or [[radioactive iodine]] can severely damage the fetal thyroid. |

*Mnemonic for maternal hormones that do NOT cross the placenta:*
**"Placenta Can't Import These Endocrines" (P-CITE)**
*   **P**rolactin-Inhibiting Hormone (PIH)
*   **C**alcitonin
*   **I**nsulin
*   **T**SH
*   **E**rythropoietin

### Hyperthyroidism in Pregnancy

Overt [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]] in pregnancy is relatively uncommon but presents significant risks to both mother and fetus. 

*   **Etiology:** The overwhelming majority of thyrotoxicosis in pregnancy is caused by Graves disease, an autoimmune disorder characterized by TSH-receptor antibodies. 
*   **Clinical Features:** Tachycardia, heat intolerance, tremor, weight loss (or lack of appropriate pregnancy weight gain), and sometimes exophthalmos or goiter. 
*   **Maternal Complications:** Increased risk of [[preeclampsia]], heart failure, placental abruption, thyroid storm, and infection.
*   **Fetal Complications:** Prematurity, intrauterine growth restriction (IUGR), and stillbirth. The transplacental passage of maternal TSH-receptor antibodies can cause fetal goitrous thyrotoxicosis (characterized by fetal tachycardia and hydrops).
*   **Management:** Treated with antithyroid medications called thionamides, specifically propylthiouracil (PTU) or methimazole. Because these drugs cross the placenta, the lowest effective maternal dose must be used to prevent fetal goitrous hypothyroidism. radioactive iodine ablation is absolutely contraindicated during pregnancy.

### Hypothyroidism in Pregnancy

[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]] must be rigorously managed to prevent adverse obstetric and neurodevelopmental outcomes.

*   **Etiology:** The most common cause is [[Hashimoto thyroiditis]], characterized by glandular destruction mediated by antithyroid peroxidase antibodies. In developing regions, endemic iodine deficiency remains a major cause.
*   **Clinical Features:** Fatigue, cold intolerance, constipation, and excessive weight gain. It can be difficult to distinguish from normal pregnancy symptoms. 
*   **Maternal and Fetal Complications:** Untreated overt hypothyroidism carries high risks of spontaneous abortion, preeclampsia, preterm delivery, and placental abruption. Most critically, inadequate maternal thyroxine in early gestation causes deficient intellectual and neurobehavioral development in the offspring.
*   **Management:** Prompt treatment with levothyroxine is required. For women already diagnosed with hypothyroidism prior to conception, the maternal levothyroxine dosage routinely requires a 30% to 50% escalation at 4 to 6 weeks of gestation to maintain target TSH levels and accommodate the increased TBG and metabolic clearance.

### Iodine Requirements in Pregnancy

Adequate iodine intake is an absolute requisite for normal fetal neurological development. 
*   **Increased Demand:** Pregnancy increases maternal iodine requirements due to increased maternal thyroid hormone production, increased renal iodine clearance, and direct fetal iodine needs. 
*   **Deficiency:** Severe deficiency is associated with fetal brain damage and [[Iodine#Endemic Cretinism|endemic cretinism]]. 
*   **Excess:** Extreme over-supplementation (>500 mcg/day) should be avoided, as excessive iodine can paradoxically inhibit thyroid function and lead to fetal goiter and [[Subclincial Hypothyroidism#Subclinical Hypothyroidism|subclinical hypothyroidism]].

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
