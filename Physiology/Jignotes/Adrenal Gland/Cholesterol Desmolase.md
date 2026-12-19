---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 896
---

# Cholesterol Desmolase

### **Overview of Cholesterol Desmolase**
Cholesterol desmolase (also known as cytochrome P450 side-chain cleavage enzyme, P450scc, or CYP11A1) is the critical, rate-limiting enzyme responsible for the very first step of [[steroidogenesis]]. It is essential for the production of all steroid hormones in the [[adrenal cortex]] and the gonads. 

### **Biochemical Function and Location**
*   **Reaction:** It catalyzes the conversion of [[cholesterol]] into pregnenolone. 
*   **Intracellular Location:** The enzyme is located on the inner membrane of the [[mitochondria]].
*   **Mechanism:** Free cholesterol is shuttled into the mitochondria (facilitated by the [[StAR protein]]), where cholesterol desmolase cleaves the side chain of the cholesterol molecule to generate the 21-carbon precursor, pregnenolone. Pregnenolone then serves as the universal precursor for [[mineralocorticoids]], [[glucocorticoids]], and [[androgens]].

> [!warning] Diagram Alert
> A flowchart showing the conversion of cholesterol to pregnenolone catalyzed by cholesterol desmolase inside the inner mitochondrial membrane, indicating the positive stimulation by ACTH

### **Regulation of Cholesterol Desmolase**
The activity of cholesterol desmolase is tightly regulated by specific tropic hormones depending on the zone of the adrenal cortex:
*   **In the [[Zona Fasciculata]] and [[Zona Reticularis]]:** 
    *   Stimulated by [[Adrenocorticotropic hormone]] (ACTH). 
    *   ACTH binds to a [[G Proteins|G-protein coupled receptor]] on the cell membrane, activating adenylate cyclase and increasing intracellular [[Adenylyl Cyclase-cAMP System\|cAMP]]. 
    *   Elevated cAMP activates protein kinase A (PKA), which stimulates cholesterol desmolase and enhances the shuttling of cholesterol into the mitochondria.
*   **In the [[Zona Glomerulosa]]:** 
    *   Stimulated primarily by [[Angiotensin|Angiotensin II]] and high extracellular potassium levels.

### **Clinical Significance: Cholesterol Desmolase Deficiency**
*(Note: Detailed clinical manifestations of this specific deficiency are drawn from general medical knowledge outside the provided sources; independent verification is recommended).*

A genetic defect in the gene encoding cholesterol desmolase causes a rare and fatal (if untreated) form of [[congenital adrenal hyperplasia]] known as **Congenital Lipoid Adrenal Hyperplasia**. Because this enzyme mediates the first step of steroidogenesis, its deficiency halts the production of **all** downstream [[steroid hormones]]. 

| **Hormone Pathway Blocked** | **Pathophysiological Consequence** | **Clinical Presentation** |
| :--- | :--- | :--- |
| **Mineralocorticoids** (e.g., [[Aldosterone]]) | Inability to retain [[sodium]] or excrete [[potassium]] and [[Chemical acid-base buffer systems\|hydrogen ions]]. | Severe salt wasting, [[hyponatremia]], [[hyperkalemia]], hypovolemia, and fatal [[Postural Hypotension\|hypotension]]. |
| **Glucocorticoids** (e.g., [[Cortisol]]) | Loss of normal metabolic and stress responses. | Severe [[Hypoglycemia in neonate\|hypoglycemia]], lethargy, shock, and inability to cope with physical stress. |
| **[[Adrenal Hormones#Adrenal Androgens\|Adrenal Androgens]] & Gonadal Steroids** | Failure to synthesize [[testosterone]] and [[estrogen]] during embryogenesis. | **XY Males:** Present with phenotypic female external genitalia (due to lack of virilization in utero). <br>**XX Females:** Normal female internal and external genitalia but delayed or absent puberty. |

*In addition, the inability to convert cholesterol leads to massive intracellular lipid accumulation, causing enlarged, lipoid-filled [[Adrenal Glands - Anatomy and Physiology|adrenal glands]] that eventually undergo cellular damage.*

### **Mnemonic**
To remember the function and deficiency of Cholesterol Desmolase:
*   **DES**molase **DES**troys the side chain of cholesterol to make **PREG**nenolone, so the adrenal gland can get **PREG**nant with all other steroid hormones!
*   **Deficiency:** Think **"ALL DOWN"** â€” because it is step #1, aldosterone, cortisol, and androgens are all completely eliminated.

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
