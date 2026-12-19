---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 358
---

# renal anatomy and Physiology

### Renal Anatomy

The human [[kidney]] is an essential organ responsible for filtration, excretion, and homeostasis, comprising approximately one million functional units known as nephrons. Each [[nephron]] is composed of a glomerulus and a renal tubule.

#### The Glomerulus
The glomerulus consists of a tuft of capillaries and a central region of mesangium. Blood enters these capillaries via the afferent arteriole and exits through the efferent arteriole. 

The filtration barrier of the capillary wall is highly specialized and determines solute filtration based on molecular size, shape, and electrical charge. It consists of three primary layers:
1. **Fenestrated endothelium**: Contains slit pores allowing plasma components to pass.
2. **Glomerular basement membrane (GBM)**: Formed by type IV collagen, laminin, and heparan sulfate proteoglycan.
3. **Podocytes**: Foot processes of the visceral epithelial cells.

> **Mnemonic:** To remember the layers of the glomerular filtration barrier, think **EBP** (Every Body Pees):
> **E**ndothelium (fenestrated)
> **B**asement membrane 
> **P**odocytes

#### The Renal Tubule
The filtered fluid travels from the Bowman space into the tubular system, which is divided into sequential segments:
*   **Proximal tubule**: Consists of an initial convoluted portion followed by a straight segment.
*   **[[Loop of Henle]]**: Includes the descending and ascending limbs.
*   **Distal tubule**: The early part of this tubule ascends from the medulla back to the cortex.
*   **[[Collecting Duct|Collecting ducts]]**: Six to eight distal tubules converge to form these ducts, which ultimately drain into the renal pelvis.

> [!warning] Diagram Alert
> anatomy of a single nephron showing the glomerulus, proximal tubule, loop of Henle, distal tubule, and collecting duct

#### Juxtaglomerular Apparatus (JGA)
The [[juxtaglomerular apparatus]] is a specialized structure located where the early distal tubule lies adjacent to the glomerulus of its own nephron. It plays a critical role in systemic blood pressure regulation, electrolyte homeostasis, and [[tubuloglomerular feedback]].

**Components of the JGA:**
*   **Macula densa**: Denser cells of the distal tubule that are in direct contact with the afferent arteriole.
*   **Afferent arteriole and efferent arteriole**: The smooth muscle cells of the afferent arteriole contain prominent cytoplasmic granules that are the primary site of renin activity. 
*   **Lacis cells**: Extraglomerular mesangial cells located between the arterioles and the macula densa.

---

### Renal Physiology

#### Glomerular Filtration
Glomerular filtration is driven by the higher hydrostatic pressure present within the afferent arterioles. While the filtrate initially contains all substances that diffuse across the filtration barrier, the bulk of this volume is reabsorbed into the [[peritubular capillaries]], leaving only about 0.5% to be excreted as urine. Small quantities of [[Protein|protein]] that manage to pass the barrier are reabsorbed in the proximal tubule. 

The glomerular filtration rate (GFR) is heavily regulated by tubuloglomerular feedback governed by the JGA; increased chloride delivery to the macula densa triggers the renin–angiotensin–aldosterone pathway, influencing sodium handling.

#### Tubular Reabsorption and Secretion
*   **Proximal Tubule**: Reabsorbs approximately 80% of the glomerular filtrate. About 65% of [[sodium]] is reabsorbed here via active transport systems, which is dependent on the parallel transport of bicarbonate, chloride, [[amino acids]], and [[glucose]]. [[Potassium]] is completely reabsorbed in this segment. Solvent drag during water transport also promotes the reabsorption of permeable solutes.
*   **Distal Tubules and Collecting Ducts**: These segments are responsible for urinary acidification, urine concentration, and fine-tuning sodium balance. Under the regulation of [[aldosterone]], the distal tubules exchange potassium ions or [[Chemical acid-base buffer systems|hydrogen ions]] for sodium. Water absorption in the collecting tubules is mediated by [[antidiuretic hormone]] (ADH) through the insertion of [[aquaporins]] (water channels) on the luminal surface.

#### Renal Acidification and Acid-Base Balance
The kidneys maintain plasma bicarbonate levels between 22–26 mEq/L by reabsorbing filtered bicarbonate and regenerating it through the excretion of titratable acid and [[ammonia]].
*   **Proximal Mechanism**: Reabsorbs 85–90% of filtered bicarbonate. Filtered HCO3– combines with secreted H+ to form H2CO3, which rapidly dissociates into H2O and CO2 (catalyzed by carbonic anhydrase). CO2 diffuses into the cell to regenerate bicarbonate for systemic absorption.
*   **Distal Mechanism**: The remaining bicarbonate is reabsorbed here. The distal nephron actively secretes H+ to generate a steep pH gradient. Secreted H+ binds with urinary buffers like sodium hydrogen phosphate (Na2HPO4) and ammonia (NH3) to form NaH2PO4 and ammonium (NH4+), respectively, ensuring acid is safely excreted.

> [!warning] Diagram Alert
> cellular mechanisms of tubular reabsorption of bicarbonate and excretion of hydrogen ions in the proximal and distal tubules

---

### Development of Renal Structure and Function

#### Structural Development
*   **Ascent**: The fetal kidneys originate in the pelvis as lobulated structures and ascend to their normal anatomical position between 6 and 9 weeks of gestation. 
*   **Amniotic Fluid**: Beyond 16 weeks, amniotic volume is principally dependent on fetal urine production.

#### Functional Maturation
*   **Filtration**: Glomerular filtration initiates between 5–9 weeks of gestation. The fetal kidney receives 2–4% of [[cardiac output]], which surges to 15–18% in the neonate.
*   **Glomerular Filtration Rate (GFR)**: GFR is physiologically low at birth (15–20 mL/min/1.73 m2 in term infants) but rapidly increases to 35–45 mL/min/1.73 m2 by 2 weeks and 75–80 mL/min/1.73 m2 by 2 months of age.
*   **Tubular Function**: Begins around 14 weeks of gestation, but postnatal maturation is delayed compared to GFR. Neonates have a limited ability to reabsorb sodium and bicarbonate and impaired hydrogen ion excretion.
*   **Urine Osmolality**: Newborns have a severely limited capacity to concentrate urine (maximum 700–800 mOsm/kg compared to 1200–1400 mOsm/kg in older children). This is largely due to decreased production and excretion of urea (as growing babies utilize protein for growth rather than catabolism), leading to a relatively hyposmolar [[medullary interstitium]].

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
