---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 283
---

# Natural Androgens

**Overview**
The principal natural androgens synthesized in the body include [[testosterone]], [[dihydrotestosterone]] (DHT), and [[dehydroepiandrosterone]] (DHEA). They are primarily secreted by the testes in males, with smaller amounts produced by the [[zona reticularis]] of the [[adrenal cortex]] and the [[ovaries]] in females. 

**Mechanism of Action**
*   **Intracellular Binding:** Like estrogens and progestins, androgens diffuse across the cell membrane and bind to a specific nuclear receptor (the androgen receptor) within the target cell.
*   **Tissue-Specific Ligands:**
    *   In the skeletal muscle and liver, testosterone acts directly as the active ligand.
    *   In other tissues, such as the [[prostate gland]], [[seminal vesicles]], epididymis, and skin, testosterone must be converted by the enzyme 5Î±-reductase into DHT. DHT then binds to the androgen receptor with a much higher affinity.

> [!warning] Diagram Alert
> flowchart showing the conversion of testosterone to DHT by 5 alpha reductase and their binding to the nuclear androgen receptor to alter gene transcription

**Therapeutic Uses**
*   **Hypogonadism:** Used as androgen replacement therapy for males with primary hypogonadism (caused by testicular dysfunction) or secondary hypogonadism (due to failure of the Adrenal Gland or [[pituitary gland]]). *Note: Replacement is indicated for medical conditions, not for normal, age-related low testosterone.*
*   **Chronic Wasting:** Used to treat [[Kwashiorkor\|muscle wasting]] and severe weight loss associated with [[human immunodeficiency virus]] ([[HIV  AIDS\|HIV]]) or [[Molecualr Basis of Cancer|cancer]].
*   **Menopausal symptoms:** Rarely used in combination with [[estrogen]] for women who are unresponsive to estrogen therapy alone.
*   **[[Endometriosis]] and Fibrocystic breast disease:** Weak androgens like [[danazol]] are utilized for these specific conditions.

**Characteristics of Major Natural Androgens**

| Androgen | Source | Clinical Significance |
| :--- | :--- | :--- |
| **Testosterone** | Testes (Leydig cells) | The primary circulating androgen; acts systemically and serves as a prohormone for DHT and estrogen. |
| **Dihydrotestosterone** | Peripheral tissues (via 5Î±-reductase) | Highly potent active metabolite; responsible for external virilization and prostate growth. |
| **Dehydroepiandrosterone** | Adrenal cortex | A weak precursor to both testosterone and estrogen; classified as a controlled substance due to potential misuse as a "performance enhancer." |

**Adverse Effects**
The administration of exogenous androgens can lead to a variety of systemic side effects depending on the patient's sex and age.
*   **In Males:** [[Gynecomastia]] (due to peripheral conversion of excess testosterone to estrogen), decreased testicular size and infertility (due to negative feedback inhibiting gonadotropin release), and increased risk of prostatic hypertrophy.
*   **In Females:** Virilization (deepening of the voice, [[hirsutism]], enlargement of the clitoris), decreased breast size, and menstrual irregularities. 
*   **General Effects:** Weight gain, acne, increased libido, increased hair growth, and altered lipid profiles (reduced [[High Density Lipoprotein|high-density lipoprotein]]).

**Mnemonic for Adverse Effects of Androgens**
Remember **A B C D E F G**:
*   **A**cne / **A**lopecia (male pattern baldness)
*   **B**lood lipid changes (decreased HDL)
*   **C**litoromegaly (in females)
*   **D**eepening of voice
*   **E**dema (fluid retention) 
*   **F**ertility decrease (testicular atrophy from negative feedback)
*   **G**ynecomastia (in males)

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
