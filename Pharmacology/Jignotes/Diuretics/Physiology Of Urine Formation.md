---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 635
---

# Physiology Of Urine Formation

The [[kidney]] regulates fluid volume, acid-base balance, and electrolyte content of the [[extracellular fluid]]. The functional unit of the kidney is the [[nephron]], which filters the [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] across the renal glomeruli an average of 12 times a day. Understanding the physiology of urine formation is essential for grasping the pharmacodynamics of diuretics, which increase the rate of urine flow and sodium excretion.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential anatomical segments of the nephron and the physiological processes of filtration, reabsorption, and secretion occurring at each site

#### Major Processes of Urine Formation
The formation of urine and the elimination of substances involve three distinct physiological processes:

1. **[[Measurement of GFR|Glomerular Filtration]]**
   * Blood enters the glomerulus (a tuft of capillaries) via the afferent arteriole and exits via the efferent arteriole.
   * The resulting ultrafiltrate collects in Bowman's space before entering the tubular portion of the nephron.
   * The amount of a substance entering the tubular lumen depends on the glomerular filtration rate and the extent of plasma protein binding, as only unbound substances are filtered.

2. **[[Tubular Reabsorption]]**
   * This process conditions the ultrafiltrate by reclaiming essential water, electrolytes, and non-ionized molecules back into the systemic circulation.
   * Non-ionized forms of weak acids and bases undergo net passive reabsorption, highly dependent on the pH of the tubular fluid. 

3. **[[Tubular Secretion]]**
   * This is primarily an active, carrier-mediated process that occurs predominantly in the proximal renal tubule.
   * Distinct carriers exist for transporting basic substances (e.g., [[Dopamine Precursor - Levodopa|dopamine]], [[histamine]]) and acidic substances (e.g., [[furosemide]], penicillin) into the tubular fluid.

---

#### Segmental Physiology of the Nephron
Urine formation relies on specific transport mechanisms across different segments of the nephron. These transport sites serve as the primary targets for various classes of diuretics.

| Nephron Segment | Physiological Function | Key Transporters & Hormonal Control |
| :--- | :--- | :--- |
| **[[Proximal Convoluted Tubule]] (PCT)** | Major site of bulk reabsorption of ions, water, and active tubular secretion of organic acids/bases. | Contains carrier-mediated secretory pumps. |
| **Descending Limb of Loop of Henle (DTL)** | Extracts water into the interstitial space due to the hyperosmotic renal medulla. | Water channels (passive diffusion). |
| **Thick Ascending Limb of Loop of Henle (TAL)** | Active reabsorption of sodium, potassium, and chloride. Reabsorption of [[calcium]] and [[magnesium]] also occurs here. | **Na+/K+/2Cl- co-transporter**. |
| **Early Distal Tubule** | Reabsorption of sodium and chloride. This segment is characteristically impermeable to water. | **Na+-Cl- symporter**. |
| **Late Distal Tubule & [[Collecting Duct]]** | Fine-tuning of urine composition. Active sodium reabsorption coupled with potassium and hydrogen ion exchange. Passive diffusion of water occurs here. | Regulated by **[[aldosterone]]** (promotes Na+ absorption and K+ depletion) and **[[antidiuretic hormone]]** (increases water permeability via aquaporins). |

---

#### Hormonal Regulation of Urine Volume
* **Antidiuretic Hormone (ADH):** Secreted by the posterior pituitary, ADH binds to V2 receptors on the basolateral membranes of the collecting tubules and collecting ducts. This stimulates the expression of water channels (aquaporins) on the apical membrane, making the segment permeable to water and allowing the excretion of highly concentrated urine. In the absence of ADH, the collecting duct remains impermeable to water, leading to the excretion of large volumes of dilute urine.
* **Aldosterone:** Influences the late distal tubule and collecting duct to actively exchange sodium ions for potassium and hydrogen ions, promoting sodium retention and potassium excretion.

> **Mnemonic for Nephron Segments and Diuretic Sites:**
> **P**eople **L**ove **D**iuretic **C**hemistry
> *   **P** = **Proximal tubule** (Osmotic diuretics, Carbonic anhydrase inhibitors)
> *   **L** = **[[Loop of Henle]]** (Loop diuretics)
> *   **D** = **Distal tubule** (Thiazide diuretics)
> *   **C** = **Collecting duct** (Potassium-sparing diuretics)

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
