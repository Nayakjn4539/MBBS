---
status: pending
tags: []
subject: Pharmacology
topic: Androgens And Related Drugs
up: 281
---
# Actions of Androgens

### Mechanism of Action of Androgens
[[Androgens]] exert their cellular actions by interacting with specific intracellular targets to modulate gene transcription.
*   **Receptor Binding:** Similar to [[estrogens]] and [[progestins]], androgens bind to a specific nuclear receptor located within the target cell.
*   **Active Ligands by Tissue:**
    *   In tissues such as muscle and the liver, [[testosterone]] itself directly acts as the active ligand.
    *   In other specific target tissues (e.g., prostate, [[seminal vesicles]], epididymis, and skin), testosterone must first be enzymatically metabolized into a more potent derivative.
*   **Enzymatic Conversion:** The enzyme 5Î±-reductase converts testosterone into [[dihydrotestosterone]] (DHT), which subsequently binds to the androgen receptor to exert its biological effects in these specific tissues.

> [!warning] Diagram Alert
> Flowchart depicting testosterone entering the target cell, its conversion to DHT by 5-alpha reductase in specific tissues, and the subsequent binding to the nuclear receptor to alter gene expression

### Tissue-Specific Ligand Activity
| Target Tissue | Active Ligand | Enzyme Involved in Target Tissue |
| :--- | :--- | :--- |
| Muscle | Testosterone | None |
| Liver | Testosterone | None |
| Prostate | Dihydrotestosterone (DHT) | 5Î±-reductase |
| Seminal vesicles | Dihydrotestosterone (DHT) | 5Î±-reductase |
| Epididymis | Dihydrotestosterone (DHT) | 5Î±-reductase |
| Skin | Dihydrotestosterone (DHT) | 5Î±-reductase |

### Major Pharmacological Actions
Androgens produce two primary categories of physiological and pharmacological actions:

**1. Anabolic Actions**
*   **Musculoskeletal Effects:** [[Anabolic steroids]] significantly increase lean body mass, enhance muscle strength, and improve physical endurance.
*   **Metabolic Effects:** They promote general weight gain and help reverse catabolic states.

**2. Androgenic (Virilizing) Actions**
*   **Sexual Development and Function:** They stimulate an increased libido and maintain the physiological function of male reproductive organs.
*   **Secondary Sexual Characteristics:** They are responsible for a deepening voice and increased hair growth (such as body and facial hair).
*   **Skin Effects:** Stimulation of sebaceous glands in the skin, which can lead to the development of acne.
*   **Adrenal Contribution:** Weak androgens are also physiologically secreted by the [[zona reticularis]] of the adrenal gland. [[Dehydroepiandrosterone]] (DHEA) serves as a precursor for both testosterone and [[estrogen]] and is often touted (unproven) as an anti-aging hormone.

### Therapeutic Actions (Clinical Uses)
Based on their physiological actions, androgens and their synthetic derivatives have distinct clinical applications:
*   **Hypogonadism:** Used as replacement therapy for males suffering from primary hypogonadism (due to testicular dysfunction) or secondary hypogonadism (arising from failure of the Adrenal Gland or [[pituitary gland]]). *Note: They are strictly indicated for medical conditions and not for age-related low testosterone levels.*
*   **Chronic Wasting:** Anabolic steroids are utilized to treat severe weight loss and muscle wasting associated with [[human immunodeficiency virus]] ([[HIV  AIDS\|HIV]]) infection or [[Molecualr Basis of Cancer|cancer]].
*   **Menopausal Symptoms:** Specific formulations of testosterone or its derivatives (e.g., methyltestosterone) may be combined with estrogen for women experiencing menopausal symptoms that do not respond to estrogen monotherapy.
*   **[[Endometriosis]] and Fibrocystic Breast Disease:** Treated with [[danazol]], which is a weak androgen that also exerts prominent antiestrogenic activity.
*   *(Unapproved Use)*: Misused by athletes and bodybuilders to increase muscle strength and endurance; because of this high abuse potential, they are classified as controlled substances.

### Adverse Effects of Androgen Therapy
The pharmacological actions of androgens can lead to several pronounced side effects, particularly when used in high doses or in females:
*   Weight gain
*   Acne
*   Decreased breast size (in females)
*   Deepening voice
*   Increased libido
*   Increased hair growth

> **Mnemonic for Androgen Adverse Effects in Females:**
> **"A WILD"**
> **A**cne
> **W**eight gain
> **I**ncreased libido
> **L**owered breast size (decreased breast size)
> **D**eepening voice / **D**evelopment of hair (increased hair growth)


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
