---
status: pending
tags: []
  [
    CongenitalAdrenalHyperplasia,
    AdrenogenitalSyndrome,
    AdrenalCortex,
    Cortisol,
    Aldosterone,
    Androgens,
    ACTH,
    21BetaHydroxylase,
    11BetaHydroxylase,
    17AlphaHydroxylase,
  ]
subject: Physiology
topic: Adrenal Gland
up: 914
---

# Congenital Adrenal Hyperplasia

### **Congenital Adrenal Hyperplasia (CAH) / Adrenogenital Syndrome**

**Congenital Adrenal Hyperplasia** represents a family of autosomal recessive disorders characterized by a deficiency in one of the key enzymes required for [[Cholesterol to steroid hormones#Adrenal Steroidogenesis|adrenal steroidogenesis]] within the [[adrenal cortex]].

#### **Pathophysiology**

- **Enzyme Blockade:** A genetic defect leads to the absence or reduced function of a specific enzyme in the steroid synthesis pathway.
- **Loss of Negative Feedback:** The lack of end-product [[cortisol]] eliminates the negative feedback on the Adrenal Gland and anterior pituitary.
- **ACTH Hypersecretion:** The pituitary hypersecretes [[Adrenocorticotropic hormone]] (ACTH), leading to continuous stimulation and bilateral adrenal hyperplasia.
- **Precursor Shunting:** Accumulated intermediate precursors are shunted into alternative, unblocked metabolic pathways (typically resulting in the overproduction of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] or upstream [[mineralocorticoids]]).

> [!warning] Diagram Alert
> flowchart of adrenal steroidogenesis showing the pathways for aldosterone, cortisol, and adrenal androgens, highlighting the enzyme blocks for 21-hydroxylase, 11-hydroxylase, and 17-hydroxylase

---

### **Major Enzyme Deficiencies**

#### **1. 21Î²-hydroxylase deficiency**

_Accounts for ~90% of all CAH cases._

- **Defect:** Inability to convert [[progesterone]] to 11-deoxycorticosterone (DOC) and 17-hydroxyprogesterone to 11-deoxycortisol.
- **[[Glucocorticoids]]:** Decreased cortisol.
- **Mineralocorticoids:** Decreased [[aldosterone]]. This results in the **salt-losing form** of CAH, characterized by low [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]], [[Postural Hypotension\|hypotension]], [[hyponatremia]], and [[hyperkalemia]]. Renin secretion is highly elevated due to hypovolemia.
- **[[Androgens]]:** Excessively increased. Causes profound virilization (e.g., [[ambiguous genitalia]] in newborn females, [[precocious puberty]] in males, and [[hirsutism]]).

#### **2. 11Î²-hydroxylase deficiency**

- **Defect:** Inability to convert 11-deoxycorticosterone to corticosterone, and 11-deoxycortisol to cortisol.
- **Glucocorticoids:** Decreased cortisol.
- **Mineralocorticoids:** Decreased aldosterone, but massive accumulation of upstream 11-deoxycorticosterone (DOC). Because DOC is a potent weak mineralocorticoid, it causes severe Na+ retention, leading to [[Systemic hypertension|hypertension]] and [[hypokalemia]]. Renin is suppressed.
- **Androgens:** Excessively increased. Causes virilization similar to 21Î²-hydroxylase deficiency.

#### **3. 17Î±-hydroxylase deficiency**

- **Defect:** Inability to synthesize 17-hydroxyprogesterone and 17-hydroxypregnenolone, blocking the cortisol and androgen pathways entirely.
- **Glucocorticoids:** Decreased cortisol.
- **Mineralocorticoids:** Increased. The entire pathway is shunted leftward, producing excess aldosterone and DOC. Leads to hypertension and hypokalemia.
- **Androgens:** Decreased or absent.
  - **XY Males:** Present with ambiguous genitalia or phenotypic female characteristics (pseudohermaphroditism).
  - **XX Females:** Present with [[primary amenorrhea]] and lack of secondary sexual characteristics.

#### **4. 3Î²-hydroxysteroid dehydrogenase deficiency** _(Rare)_

- **Defect:** Blockade early in the pathway (converting pregnenolone to progesterone), affecting all three zones of the adrenal cortex.
- **Effects:** Severe salt wasting, hypotension, and fatal in infancy if severe. Accumulation of [[dehydroepiandrosterone]] (DHEA) leads to mild virilization in females but insufficient androgenization in males (ambiguous genitalia).

---

### **Comparative Table of CAH Variants**

| Enzyme Deficiency    | [[Blood Pressure]]       | Sex Steroids (Virilization) | Electrolytes     | Renin Levels |
| :------------------- | :----------------------- | :-------------------------- | :--------------- | :----------- |
| **21Î²-hydroxylase** | Decreased (Hypotension)  | Increased                   | High K+, Low Na+ | Elevated     |
| **11Î²-hydroxylase** | Increased (Hypertension) | Increased                   | Low K+, High Na+ | Suppressed   |
| **17Î±-hydroxylase** | Increased (Hypertension) | Decreased                   | Low K+, High Na+ | Suppressed   |

---

### **Diagnostic Features**

- **Elevated ACTH**: Present in all forms due to absent cortisol feedback.
- **Elevated 17-hydroxyprogesterone**: The hallmark biochemical marker for 21Î²-hydroxylase deficiency screening in newborns.
- **Urine testing**: Increased 17-ketosteroids (androgen metabolites) in 21-OH and 11-OH deficiencies.

---

### **Management & Treatment**

- **Glucocorticoid replacement (e.g., [[hydrocortisone]]):** Serves two purposesâ€”replaces the deficient physiological cortisol and acts as a negative feedback inhibitor on the anterior pituitary to suppress ACTH drive, halting the overproduction of toxic intermediate metabolites.
- **Mineralocorticoid replacement (e.g., fludrocortisone):** Required specifically for the salt-losing forms (e.g., 21Î²-hydroxylase deficiency) to restore Na+ and K+ balance.
- **Surgical intervention:** Reconstructive surgery may be indicated for females presenting with severe ambiguous genitalia.

---

> **Mnemonic for CAH Enzymes:**
> The **"Rule of 1s"**
>
> - If the enzyme starts with a **1** (11 or 17), it causes **Hypertension**.
> - If the enzyme ends with a **1** (21 or 11), it causes **Virilization**.
>
> _Therefore:_
>
> - **21** = Virilization, _no_ Hypertension (salt wasting/hypotension)
> - **11** = Virilization _and_ Hypertension
> - **17** = _No_ Virilization, Hypertension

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
