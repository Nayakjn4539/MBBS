---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 810
---

# Peripheral Conversion of Hormones

**Definition and Significance**
Peripheral conversion refers to the enzymatic transformation of a circulating Functional Organization Of The Human Body And Control Of Internal Environment into a more active, less active, or entirely different hormone within peripheral target tissues, rather than within the primary endocrine gland where it was synthesized. 
*   **Equation for Total Production:** The total production of a specific hormone equals the direct glandular secretion plus the peripheral conversion of a precursor into that hormone.
*   **Purpose:** It allows for local tissue-specific regulation of hormone activity, prolongs the circulating half-life of hormone precursors, and provides a mechanism to prevent inappropriate activation of certain receptors.

**Categories of Peripheral Conversion**
1.  **Activation of a Prohormone:** Conversion to a highly active form (e.g., the conversion of [[vitamin D]] to 1,25-dihydroxyvitamin D).
2.  **Reversible Activation/Inactivation:** Toggling a hormone between active and inactive states to protect specific receptors or localize effects (e.g., [[cortisol]] to cortisone).
3.  **Class Switching:** Changing a hormone from one functional class to another (e.g., [[testosterone]] to [[estrogen]]).

> [!warning] Diagram Alert
> flow chart showing a central endocrine gland secreting a precursor hormone into the blood which travels to a peripheral tissue where an enzyme converts it into an active hormone that acts on a local receptor

### Major Examples of Peripheral Conversion

#### 1. [[Thyroid Hormones]]
The [[thyroid gland]] predominantly secretes [[thyroxine]] (T4), which is relatively inactive. The majority of the biologically active hormone, [[triiodothyronine]] (T3), is formed by deiodination in peripheral tissues.
*   **Enzymes Involved:** Deiodinase enzymes.
*   **Process:** Removal of an iodine atom from the outer ring of T4 yields active T3, while removal of an iodine from the inner ring yields inactive reverse T3 (rT3).
*   **Location:** This conversion occurs extensively in the liver, kidneys, and within target cells like astrocytes in the brain (which utilize D2 activity to convert T4 to T3 locally).

#### 2. [[Glucocorticoids]] (Cortisol vs. Cortisone)
This conversion is essential to prevent cortisol from overwhelming the mineralocorticoid receptor (MR) in the kidneys, which has an equal affinity for both cortisol and [[aldosterone]].
*   **Enzymes Involved:** 11beta-hydroxysteroid dehydrogenase (11Î²-HSD).
*   **Type 2 (11Î²-HSD2):** Found in the kidneys, this enzyme converts active cortisol to inactive cortisone, protecting the MR so that only aldosterone can bind.
*   **Type 1 (11Î²-HSD1):** Found in glucocorticoid target cells such as adipose tissue and liver, this enzyme reversibly converts inactive cortisone back into active cortisol to amplify local glucocorticoid effects.

#### 3. Sex Steroids (Androgens to Estrogens)
Testosterone, a primary androgen, frequently acts as a circulating precursor for other highly active sex steroids in peripheral tissues.
*   **Conversion to Estrogen:** Mediated by the enzyme aromatase, converting testosterone into [[Cholesterol to steroid hormones|estradiol]].
*   **Conversion to [[Dihydrotestosterone]] (DHT):** Mediated by the enzyme 5-alpha reductase, which converts testosterone into the much more potent androgen DHT. This is a critical step in target tissues like the [[prostate gland]] and skin, and a deficiency in this enzyme leads to ambiguous genitalia in males.

#### 4. Vitamin D Activation
[[Cholecalciferol]] undergoes sequential hydroxylations to become biologically active.
*   **Final Conversion:** In the kidneys, the enzyme 1-alpha-hydroxylase converts precursor molecules into the fully active 1,25-dihydroxyvitamin D (Calcitriol).

### Summary Table of Peripheral Conversions

| Precursor Hormone | Peripheral Enzyme | Active/Resulting Hormone | Primary Location of Conversion |
| :--- | :--- | :--- | :--- |
| Thyroxine (T4) | Deiodinase | Triiodothyronine (T3) | Liver, Kidneys, Brain |
| Cortisol | 11beta-hydroxysteroid dehydrogenase type 2 | Cortisone (Inactive) | Kidneys |
| Cortisone | 11beta-hydroxysteroid dehydrogenase type 1 | Cortisol (Active) | Liver, Adipose tissue |
| Testosterone | 5-alpha reductase | Dihydrotestosterone (DHT) | Prostate gland, Skin |
| Testosterone | Aromatase | Estradiol | Adipose tissue, Brain |

### Memory Aid / Mnemonic

**"T-C-T-V"** (To Convert The Variables)
*   **T** - **T**hyroid (T4 -> T3 via Deiodinase)
*   **C** - **C**ortisol (Cortisol <-> Cortisone via 11Î²-HSD)
*   **T** - **T**estosterone (Testosterone -> DHT/Estrogen via 5Î±-reductase/Aromatase)
*   **V** - **V**itamin D (25-OH-D -> 1,25-OH-D via 1-alpha-hydroxylase)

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
