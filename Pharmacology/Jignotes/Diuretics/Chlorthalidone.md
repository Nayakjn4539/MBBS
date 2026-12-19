---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 646
---
# Chlorthalidone

**Chlorthalidone** is a **thiazide-like diuretic** primarily utilized in the management of **[[Systemic hypertension|hypertension]]** and **[[edema]]**. Although it lacks the classic benzothiadiazine chemical structure, it shares the exact same pharmacological profile and mechanism of action as standard **[[thiazide diuretics]]** (e.g., **[[hydrochlorothiazide]]**).

#### Mechanism of Action
* **Site of Action**: Acts primarily on the **early distal convoluted tubule** (**DCT**) of the **[[nephron]]**.
* **Target Receptor**: Inhibits the **Na+-Cl- symporter** (cotransporter) located at the luminal membrane.
* **Primary Effect**: Blocks the reabsorption of **[[sodium]]** and **chloride**, increasing their excretion in the **urine** along with **water**. 
* **Secondary Effect**: Enhances **calcium reabsorption** in the distal tubule, leading to decreased **calcium excretion** (**hypocalciuria**).

> [!warning] Diagram Alert
> Illustration of the nephron highlighting the early distal convoluted tubule and the Na+-Cl- symporter being blocked by Chlorthalidone

#### Pharmacokinetics & Distinct Features
* **Duration of Action**: **Chlorthalidone** is distinctly known for being **long-acting**. It has a significantly longer half-life and duration of action compared to **hydrochlorothiazide**.
* **Clinical Impact**: Because of its prolonged half-life, it provides smoother, sustained **[[blood pressure]]** control over a 24-hour period, making it highly effective and often preferred for chronic **hypertension** management.

#### Clinical Indications
| Indication | Clinical Rationale / Notes |
| :--- | :--- |
| **Hypertension** | Used as a first-line agent or add-on therapy. It effectively lowers **blood pressure** and reduces the risk of cardiovascular events. |
| **Edema** | Indicated for fluid overload states associated with **[[Heart failure\|congestive heart failure]]** (**CHF**), **[[Primary Biliary Cirrhosis\|liver cirrhosis]]**, **[[chronic kidney disease]]** (**[[Chronic Kidney Disease\|CKD]]**), and *[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]]**. |
| **Calcium nephrolithiasis** | Prevents recurrent **renal calcium stones** by decreasing urinary **calcium excretion**. |
| **[[Nephrogenic diabetes insipidus]]** | Paradoxically reduces **urine volume** in these patients by inducing a mild state of **volume depletion**, which secondarily increases proximal **sodium** and **water** reabsorption. |

#### Adverse Effects
The adverse effect profile of **Chlorthalidone** mirrors that of other **thiazides**. It typically causes the depletion of certain **[[Normal maintenance fluid and electrolyte requirements|electrolytes]]** while causing the retention of metabolic products.

* **[[Hypokalemia]]**: Increased delivery of **sodium** to the **[[collecting duct]]** enhances **potassium secretion**, potentially leading to dangerous arrhythmias.
* **[[Hyponatremia]]**: Results from chronic **sodium loss** and free **water retention**.
* **[[Metabolic alkalosis]]**: Associated with volume contraction and the urinary loss of **[[potassium]]** and **[[Chemical acid-base buffer systems|hydrogen ions]]**.
* **[[Gout and Hyperuricemia|Hyperuricemia]]**: Decreases **uric acid excretion**, which can precipitate acute **gout** attacks in susceptible individuals.
* **[[Diabetes Mellitus|Hyperglycemia]]**: Impairs **glucose tolerance** and decreases **insulin release**; must be used with caution in patients with **diabetes mellitus**.
* **[[Hypercalcemia]]**: Arises due to increased tubular calcium reabsorption.
* **[[Hyperlipidemia]]**: May mildly elevate **serum cholesterol** and **[[Low-Density Lipoproteins\|low-density lipoprotein]]** (**[[Low Density Lipoprotein|LDL]]**) levels.
* **[[Erectile dysfunction]]** / **Impotence**: A notable and commonly tested adverse effect in male patients that may affect medication compliance.

#### Mnemonic for Adverse Effects of Thiazide/Thiazide-like Diuretics
Remember **"hyperGLUC"** and **"hypoNK"** to recall the metabolic and electrolyte disturbances:
* **Hyper** **G**lycemia
* **Hyper** **L**ipidemia
* **Hyper** **U**ricemia
* **Hyper** **C**alcemia
* **Hypo** **N**atremia
* **Hypo** **K**alemia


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
