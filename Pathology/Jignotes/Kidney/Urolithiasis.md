---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 728
---

# Urolithiasis

### Urolithiasis (Nephrolithiasis)

**Definition and Pathogenesis**
*   **Urolithiasis** (or **nephrolithiasis**) refers to the precipitation of a **urinary solute** as a stone within the **[[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]]**. 
*   **Pathogenesis**: The formation of **urinary calculi** is primarily driven by the supersaturation of urine. Major risk factors include a high concentration of the solute in the **urinary filtrate** and a low **urine volume** (such as in dehydration).

**Clinical Presentation**
*   Patients typically present with **colicky pain** (often described as **renal colic**).
*   Pain is frequently accompanied by **[[hematuria]]** and **unilateral flank tenderness**.
*   Most stones are passed spontaneously within hours; if the stone is retained, **surgical intervention** or **lithotripsy** may be required.

> [!warning] Diagram Alert
> simple drawing illustrating the common anatomical sites of stone impaction in the urinary tract including the ureteropelvic junction, the pelvic brim, and the vesicoureteral junction

### Types of Urinary Stones

**1. Calcium Stones**
*   **Incidence:** This is the most common type, accounting for 75–80% of all **renal stones**.
*   **Causes:** Associated with idiopathic **hypercalciuria**, **[[hypercalcemia]]**, **hyperoxaluria**, **hyperuricosuria**, primary hyperthyroidism/hyperparathyroidism, and **distal renal tubular acidosis**. 
*   **Pathogenesis:** Results from the supersaturation of **calcium ions** in the urine. The precipitation of calcium salts is often favored by an **alkaline urinary pH**.
*   **Morphology:** These stones are generally small and can have a smooth contour or present as an irregular jagged mass of **spicules**.
*   **Radiology:** Radio-opaque. 

**2. Struvite Stones (Triple Stones / Staghorn Calculi)**
*   **Incidence:** Account for 10–15% of stones.
*   **Composition:** Formed of **magnesium ammonium phosphate**.
*   **Causes:** Driven by **urinary tract infection** involving urease-producing organisms, classically ***Proteus*** species.
*   **Pathogenesis:** The bacterial urease enzyme cleaves **urea** into **[[ammonia]]**, creating an **alkaline urinary pH** which induces rapid salt precipitation.
*   **Morphology:** Forms large, solitary, branching structures that progressively accrete and fill the **renal pelvis** and calyces, creating a **staghorn calculus**.

**3. Uric Acid Stones**
*   **Incidence:** Account for approximately 6% of **urinary calculi**.
*   **Causes:** Commonly formed in cases of **hyperuricaemia** and **hyperuricosuria**. Important etiologies include primary **gout**, dehydration, and secondary gout due to high cell turnover seen in **[[Disorders of Sweat glands#Malignant Tumours|malignant tumours]]** like **myeloproliferative disorders** and **leukaemias** (especially post-chemotherapy). Administration of uricosuric drugs like **[[Aspirin (Acetyl Salicylic Acid)|salicylates]]** and **probenecid** also contributes.
*   **Pathogenesis:** Triggered by an **acidic urine** (pH below 6.0) and decreased solubility of **[[Uric Acid Synthesis Inhibitors|uric acid]]**.
*   **Morphology:** These stones are typically smooth, yellow to brownish, hard, and multiple.
*   **Radiology:** Characteristically radiolucent, distinguishing them from radio-opaque **calcium stones**.

**4. Cysteine Stones**
*   **Incidence:** Rare.
*   **Causes:** Exclusively associated with **cysteinuria**, a hereditary inborn error of metabolism. 
*   **Pathogenesis:** Results in the precipitation of **cysteine crystals** in **acidic urine**. 
*   **Microscopy:** Urine sediment analysis reveals colorless, clear, hexagonal, highly refractile plates.

### Summary of Renal Calculi

| Type of Calculus | Frequency | Associated Causes/Conditions | Pathogenesis | Gross Appearance |
| :--- | :--- | :--- | :--- | :--- |
| **Calcium stones** | 75–80% | **Hypercalciuria**, **hypercalcemia**, **hyperoxaluria** | Supersaturation of calcium; **alkaline urinary pH** | Small, smooth or jagged **spicules** |
| **Struvite stones** | 10–15% | **Urinary infection** by urease-producing bugs (e.g., ***Proteus***) | **Alkaline urinary pH** due to **ammonia** from **urea** | Large, branching (**staghorn calculus**) |
| **Uric acid stones** | ~6% | **Gout**, high cell turnover (**leukaemia**), dehydration | **Acidic urine** (pH < 6), low urine volume | Smooth, yellow-brownish, hard, multiple; radiolucent |
| **Cysteine stones** | Rare | **Cysteinuria** (**[[Inborn errors of metabolism\|inborn error of metabolism]]**) | **Acidic urine** | Hexagonal crystals |

> **Mnemonics for Urolithiasis:**
> *To remember which stone cannot be seen on standard X-ray:*
> **U**ric acid stones are **U**nseen (Radiolucent).
> 
> *To remember the causes of calcium stones:*
> **CHHAP** - **C**alcium intake/idiopathic, **H**ypercalciuria, **H**ypercalcemia, **A**cidosis (renal tubular), **P**rimary hyperparathyroidism.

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
