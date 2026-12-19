---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1010
---
# Seminal Vesicles

### Functional Anatomy of the Seminal Vesicles

The seminal vesicles are a pair of highly convoluted, tubular accessory sex glands in the male reproductive system. 

*   **Location:** Situated posterior to the [[urinary bladder]] and closely associated with the [[prostate gland]].
*   **Ductal Connection:** The excretory duct of each [[seminal vesicle]] joins with the terminal ampulla of the corresponding vas deferens to form the ejaculatory duct.
*   **Drainage:** The ejaculatory duct penetrates the prostate gland and empties its contents into the prostatic urethra.

> [!warning] Diagram Alert
> A gross anatomical diagram of the male reproductive tract highlighting the seminal vesicles, vas deferens, ejaculatory duct, prostate gland, and prostatic urethra

---

### Characteristics of Seminal Vesicular Secretion

The seminal vesicles do not store sperm; rather, they secrete a specialized fluid that is crucial for sperm survival and function.

*   **Volume Contribution:** The seminal vesicular fluid contributes approximately **60% of the total volume** of semen.
*   **Physical Properties:** The fluid is thick, viscid, and distinctly **alkaline**. It has a yellowish appearance due to the high concentration of flavins.
*   **Timing of Secretion:** During [[ejaculation]], the seminal vesicles empty their contents last. This bulk of fluid serves to wash the spermatozoa out of the ejaculatory duct and [[urethra]].

### Composition and Functions of Seminal Fluid

The secretory epithelial cells of the seminal vesicles produce a complex mixture of nutrients and bioactive molecules.

| Component | Key Physiological Function |
| :--- | :--- |
| **[[Fructose]]** (1.5 - 6.5 mg/mL) | Acts as the primary metabolic energy source for spermatozoa to support flagellar motility in the female reproductive tract. |
| **[[Prostaglandins]]** | 1. React with cervical mucus, making it more receptive to sperm movement.<br>2. Induce reverse peristaltic contractions in the [[uterus]] and [[fallopian tubes]] (during coitus), propelling sperm toward the ovum. |
| **[[Fibrinogen]] / Semenogelins** | Induces immediate coagulation of semen after ejaculation. This weak fibrin coagulum holds the semen in the deeper regions of the vagina/cervix to prevent backflow. |
| **[[Vitamin C\|Ascorbic Acid]] (Vitamin C)** | Acts as a potent antioxidant, protecting sperm DNA from oxidative stress. |
| **Other Components** | Includes [[potassium]], citric acid, [[amino acids]], phosphorylcholine, and ergothioneine which aid in maintaining optimal pH, osmolarity, and nourishment. |

**Mnemonic to remember the major secretions of the Seminal Vesicles:**
**"F**luid **F**or **P**rocreation"
*   **F**ructose
*   **F**ibrinogen
*   **P**rostaglandins

---

### Role in Emission and Ejaculation

The discharge of seminal vesicular fluid is a critical component of the [[male sexual act]], governed entirely by the [[autonomic nervous system]].

*   **[[Emission]]:** Triggered by intense sexual stimulation, sympathetic impulses (originating from T12 to L2 segments of the spinal cord) pass through the hypogastric nerve plexuses and pelvic sympathetic nerve plexuses.
*   **Muscular Contraction:** Sympathetic stimulation causes intense peristaltic contractions of the muscular coat of the seminal vesicles (along with the vas deferens and prostate gland).
*   **Fluid Expulsion:** The contents are forced into the internal urethra where they mix with prostatic fluid and sperm to form semen.

---

### Applied Physiology and Clinical Significance

#### 1. [[Semen Analysis]] (Seminogram)
*   **Fructose Content:** The normal fructose content of semen ranges from 2 to 7 mg/mL. 
*   **Clinical Marker:** The complete absence of fructose in a semen sample strongly indicates either a bilateral ejaculatory duct obstruction or the congenital absence of seminal vesicles (frequently associated with cystic fibrosis gene mutations). 

#### 2. Liquefaction of Coagulated Semen
*   The fibrinogen secreted by the seminal vesicles creates a coagulum upon interacting with clotting enzymes from the prostate gland. 
*   Within 10 to 30 minutes, fibrinolysin (and prostate-specific antigen) from the prostate dissolves this clot, allowing the spermatozoa to become highly motile. Failure of liquefaction can be a cause of male infertility.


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
