---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 41
Date: 2026-09-29
Time: 15:19
video link:
---

# Urinary System changes during Pregnancy

### Anatomical Changes in the Urinary System

During pregnancy, the urinary system undergoes profound structural alterations to accommodate physiological demands and mechanical pressures from the gravid uterus.

*   **Kidneys**: 
    *   Demonstrate functional renal hypertrophy. 
    *   The kidneys increase in size by approximately 1 to 1.5 cm. 
    *   While the glomeruli become larger, there is no increase in overall cell numbers.
*   **Renal Pelvis and Ureters**: 
    *   Significant dilatation of the renal calyces and [[ureters]] occurs, beginning before 14 weeks of gestation.
    *   **Right-sided predominance**: Dilatation is characteristically more marked on the right side. 
    *   *Causes of dilatation*:
        *   **Hormonal**: [[Progesterone]]-induced relaxation of the ureteral smooth muscle.
        *   **Mechanical**: Compression by the enlarging gravid uterus at the pelvic brim.
        *   **Vascular**: Pressure exerted on the right ureter by the engorged right ovarian vein complex.
        *   **Anatomical displacement**: Dextrorotation of uterus shifts pressure to the right, while the left ureter is cushioned and protected by the sigmoid colon.
*   **Bladder and Urethra**:
    *   The [[urinary bladder]] is displaced anteriorly and superiorly.
    *   Bladder sensation decreases while bladder capacity increases.
    *   Changes in urethral pressure and mechanical compression often result in stress urinary incontinence.

> [!warning] Diagram Alert
> Anatomical changes in the urinary tract during pregnancy showing right-sided ureteral dilatation, dextrorotated uterus, and engorged ovarian vessels

### Renal Hemodynamics and Functional Changes

Pregnancy induces a state of hypervolemia and intrarenal vasodilatation (decreased afferent and efferent resistance), leading to marked functional enhancements starting as early as 5-7 weeks.

*   **Renal Plasma Flow (RPF)**: Increases significantly by about 40%.
*   **Glomerular Filtration Rate (GFR)**: Increases by 20% by 12 weeks, ultimately rising by 40% to 65% (or roughly 50%) above non-pregnant levels.
*   **Urine Output**: Overall urine volume increases, and patients frequently experience nocturia.

### Alterations in Laboratory Parameters

Due to the increased glomerular filtration rate, the clearance of several solutes is accelerated, leading to a physiological decrease in their serum concentrations. *Note: Values considered "normal" in a non-pregnant state may actually indicate renal impairment during pregnancy.*

| Parameter | Change in Pregnancy | Physiological Mechanism |
| :--- | :--- | :--- |
| **[[Kidney function tests\|Serum Creatinine]]** | Decreased | Increased creatinine clearance (reaches 150-200 mL/min) |
| **Blood Urea Nitrogen** (BUN) | Decreased | Increased GFR and augmented clearance |
| **Serum Uric Acid** | Decreased | Increased GFR and altered tubular handling |

### Tubular Function and Excretion

The renal tubules adapt to the increased filtered load, but certain substances exceed the maximum tubular reabsorptive capacity, leading to their presence in urine.

*   **[[Glycosuria]]**: Seen normally in 5% to 50% of pregnancies. It results from a combination of increased GFR and an impaired tubular reabsorptive capacity for filtered glucose. *Fasting glycosuria* or repeated presence necessitates screening for gestational diabetes mellitus.
*   **[[Proteinuria]] and Albuminuria**: There is a physiological increase in the excretion of [[Protein|protein]] and [[albumin]].
*   **Electrolyte and Nutrient Excretion**: Excretion of [[amino acids]], [[calcium]], and bicarbonate increases. 
*   **[[Potassium]]**: Actively conserved during pregnancy.

### Osmoregulation and Fluid Balance

*   **Volume Overload**: Pregnancy is characterized by active retention of [[sodium]] (approx. 900 mEq), potassium (approx. 300 mEq), and water.
*   **Osmolality**: Serum sodium level and plasma osmolality decrease.
*   **Hormonal Control**: 
    *   There is a resetting of the osmotic thresholds for thirst and arginine vasopressin (AVP/ADH) secretion.
    *   Increased levels of [[estrogen]], progesterone, [[aldosterone]], and deoxycorticosterone drive fluid retention.
    *   Renin-angiotensin activity is significantly elevated.

### Clinical Implications and Complications

*   **Urinary Tract Infection (UTI)**: The combination of urinary stasis, vesicoureteral reflux, and a naturally short female urethra highly predisposes pregnant women to ascending infections. 
*   **Asymptomatic Bacteriuria**: Due to the anatomical and functional changes, bacteriuria can rapidly progress to [[acute pyelonephritis]] if left untreated, emphasizing the need for routine screening.
*   **[[Acute Renal Failure]]**: Can be precipitated by obstetric complications like placental abruption or [[preeclampsia]], exacerbated by the unique hemodynamic state of pregnancy.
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
