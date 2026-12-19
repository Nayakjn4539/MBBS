---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 898
---

# Aldosterone

## Source and Synthesis
* **Source:** Aldosterone is the major mineralocorticoid hormone secreted by the **[[zona glomerulosa]]** (the outermost layer) of the **[[adrenal cortex]]**.
* **Synthesis:** Like all steroid hormones, it is synthesized from **[[cholesterol]]**. 
* **Key Steps:** Cholesterol $\rightarrow$ Pregnenolone $\rightarrow$ [[Progesterone]] $\rightarrow$ 11-Deoxycorticosterone $\rightarrow$ Corticosterone $\rightarrow$ Aldosterone. 
* **Key Enzyme:** The final steps are catalyzed by **aldosterone synthase** (CYP11B2), an enzyme exclusive to the zona glomerulosa.

> [!warning] Diagram Alert
> Flowchart showing the steps of Aldosterone synthesis from Cholesterol in the zona glomerulosa

## Transport and Metabolism
* **Transport:** Aldosterone is transported in the blood mainly in a free form, with a small percentage bound to plasma proteins.
* **Metabolism:** It is degraded and inactivated primarily in the **liver**, where it is conjugated to glucuronic acid to form highly soluble derivatives (glucuronides).
* **Excretion:** The inactive conjugates are excreted by the kidneys into the urine.

## Mechanism of Action
Aldosterone acts as a classic steroid hormone with both genomic and non-genomic actions, primarily targeting the **[[principal cells]]** and **[[intercalated cells]]** of the late distal tubule and collecting duct in the kidneys.
1. **Binding:** Aldosterone diffuses across the cell membrane and binds to the intracellular/cytoplasmic **mineralocorticoid receptor (MR)**.
2. **Transcription:** The hormone-receptor complex translocates to the nucleus, where it binds to DNA and induces the transcription of specific mRNA.
3. **Protein Synthesis:** The mRNA is translated into proteins that enhance ion transport. 
4. **Target Transporters:** Aldosterone specifically upregulates:
   * **Epithelial Na+ channels (ENaC)** on the apical (luminal) membrane, increasing $Na^+$ influx into the cell.
   * **[[Na+-K+ ATPase]]** pumps on the basolateral membrane, actively extruding $Na^+$ into the interstitial fluid and bringing $K^+$ into the cell.
   * **ROMK channels** (Renal Outer Medullary Potassium channels) on the apical membrane, facilitating $K^+$ efflux into the tubular lumen.

## Physiological Actions
The primary function of aldosterone is the regulation of serum electrolytes and water metabolism, thereby maintaining **extracellular fluid (ECF) volume** and **[[blood pressure]]**.
* **Sodium Reabsorption:** It promotes active reabsorption of $Na^+$ from the tubular fluid into the blood. Because water follows $Na^+$ osmotically, this expands the ECF volume and maintains blood pressure.
* **Potassium Excretion:** It promotes the secretion of $K^+$ into the tubular lumen, acting as the body's natural regulator of $K^+$ levels to prevent life-threatening **[[hyperkalemia]]**.
* **Hydrogen Ion Excretion:** It stimulates $H^+$ secretion by the intercalated cells of the collecting duct, helping to regulate acid-base balance.

## Regulation of Secretion
The secretion of aldosterone is tightly regulated by factors linked to blood volume, blood pressure, and electrolyte concentrations:
* **Stimulatory Factors:**
  * **Hyperkalemia (High $K^+$):** An increase in ECF $K^+$ concentration is a direct and the most potent stimulus for aldosterone release.
  * **[[Renin-Angiotensin-Aldosterone System]] (RAAS):** A decrease in blood volume, blood pressure, or $Na^+$ delivery to the macula densa triggers **renin** release from the kidneys. Renin leads to the production of **[[Angiotensin|Angiotensin II]]**, which powerfully stimulates the zona glomerulosa to synthesize and secrete aldosterone.
  * **[[Hyponatremia]] (Low $Na^+$):** A decrease in ECF $Na^+$ concentration stimulates secretion.
  * **[[Adrenocorticotropic hormone]] (ACTH):** Provides a minor, "permissive" role in maintaining the basal secretory capacity of the zona glomerulosa.
* **Inhibitory Factors:**
  * **[[Atrial Natriuretic Peptide]] (ANP):** Released in response to atrial stretch (volume overload), it strongly inhibits aldosterone secretion.
  * Increased ECF volume and hypernatremia.

## Applied Physiology & Clinical Aspects

### 1. Primary Aldosteronism ([[Conn's Syndrome]])
* **Etiology:** Caused by an aldosterone-secreting adenoma of the zona glomerulosa or bilateral adrenal hyperplasia.
* **Features:**
  * **Hypertension** (due to $Na^+$ and water retention).
  * **[[Hypokalemia]]** (excessive $K^+$ loss), which can occasionally lead to muscle weakness or paralysis.
  * Mild **[[metabolic alkalosis]]** (excessive $H^+$ loss).
  * Characterized by **low plasma renin activity** due to negative feedback from the high blood pressure and expanded ECF volume.

### 2. [[Secondary Hyperaldosteronism]]
* **Etiology:** Occurs when high aldosterone is secondary to an overactive RAAS (i.e., **high plasma renin activity**).
* **Causes:** Heart failure, liver cirrhosis, nephrosis, or renal artery stenosis (which decreases renal perfusion, thus chronically stimulating renin release).

### 3. Hypoaldosteronism
* Seen in **[[adrenocortical hypofunction - Addison's disease|Addison's disease]]** (Primary Adrenal Insufficiency), where there is destruction of the adrenal cortex, leading to a loss of both glucocorticoids and mineralocorticoids.
* **Features:** Severe contraction of ECF volume, hypotension, circulatory hypovolemia, **hyperkalemic acidosis**, and hyponatremia.

### 4. Apparent Mineralocorticoid Excess (AME)
* **Mechanism:** [[Cortisol]] can bind to mineralocorticoid receptors with high affinity. Normally, renal epithelial cells express **11Î²-hydroxysteroid dehydrogenase type 2 (11Î²-HSD2)**, an enzyme that converts active cortisol to inactive cortisone, protecting the MR from cortisol.
* **Pathophysiology:** In AME, a congenital absence or inhibition of 11Î²-HSD2 allows high levels of cortisol to activate the MR. 
* **Clinical Picture:** Patients present with symptoms of hyperaldosteronism (hypertension, hypokalemia), but blood tests show **low aldosterone and low renin levels**.

### 5. [[Aldosterone Escape]] Phenomenon
* **Definition:** A protective mechanism preventing infinite fluid retention and severe edema in states of prolonged mineralocorticoid excess.
* **Mechanism:** Initial $Na^+$ and water retention causes ECF volume expansion and hypertension. This volume expansion stretches the cardiac atria, triggering the release of **Atrial Natriuretic Peptide (ANP)** and causing pressure natriuresis. The kidneys eventually "escape" the $Na^+$-retaining effects of aldosterone, leading to increased $Na^+$ excretion that balances intake, preventing massive edema.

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
