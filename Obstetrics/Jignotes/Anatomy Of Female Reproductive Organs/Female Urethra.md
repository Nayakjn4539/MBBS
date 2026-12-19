---
status: Done
tags: []
subject: Obstetrics
topic: Anatomy Of Female Reproductive Organs
up: 6
---
# Female Urethra
### Anatomy of the Female Urethra
The female urethra is a relatively short, tubular fibromuscular structure that serves as the terminal portion of the female [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]].
#### Extent, Location, and Dimensions
*   **Origin:** The urethra begins proximally at the bladder neck.
*   **Termination:** It extends distally to the external urethral meatus, which opens into the vulvar vestibule approximately 2.5 cm below the clitoris.
*   **Dimensions:** It measures approximately 4 cm in length and has a diameter of roughly 6 mm. 
#### Anatomical Relations
*   **Anterior Relations:** The female urethra and the bladder neck lie closely approximated to the anterior aspect of the anterior vaginal wall and just posterior to the pubic symphysis.
*   **Posterior Relations:** 
    *   The upper half of the urethra is separated from the anterior vaginal wall by a layer of loose areolar tissue.
    *   The lower half is firmly embedded within the wall of the [[vagina]].

#### Glands and Associated Structures
The mucosal lining of the female urethra contains numerous invaginations and glandular structures:
*   **Paraurethral glands:** These are numerous tubular glands that open directly into the urethral lumen via small ducts.
*   **Skene’s ducts (Skene's glands):** These represent the two largest paraurethral glands. Their openings are located either on the posterior urethral wall just inside the external urethral meatus or directly into the vestibule.
*   **Clinical Significance:** These glands are common sites for harboring recurrent genitourinary infections. Occasionally, they can also serve as the primary site for the development of a benign adenoma or malignant changes.

#### Sphincter Mechanism and Pelvic Support
Maintenance of normal urethral closure relies on an intricate balance of intrinsic anatomical factors and extrinsic muscular support.
1. **Sphincter urethrae membranaceae:** As the urethra pierces the deep perineal pouch, it is surrounded by this circular muscle, which acts primarily as an external sphincter.
2. **Levator ani muscle:** The striated muscle fibers of the levator ani, specifically the pubovaginalis and pubourethralis fibers, encircle the lower one-third of the urethra and form a supportive sling. Contraction of these fibers kinks and narrows the urethra, reinforcing closure during sudden increases in intra-abdominal pressure.
3. **Deep transverse perinei muscles:** Located just above the perineal membrane, these muscles actively aid the bladder muscles in closing the urethra.
4. **Endopelvic fascia:** Provides lateral fascial attachments to the pelvic sidewalls, forming a supportive hammock directly beneath the urethra.

#### Neuromuscular Control and Receptors
The physiological function and continence of the female urethra are heavily dependent on complex innervation from both somatic and autonomic pathways:

| Nervous System Component | Spinal Segments | Receptors/Targets | Primary Function |
| :--- | :--- | :--- | :--- |
| **Sympathetic System** | T11 to L2/L3 | Alpha-adrenergic receptors in the [[urethra]] and bladder neck | Increases urethral tone and promotes active urethral closure. |
| **Parasympathetic System** | S2 to S4 | Detrusor muscle and internal sphincter | Causes muscular relaxation of the sphincters and contraction of the bladder during voiding. |
| **Somatic System** | S2 to S4 via the pudendal nerve | Striated urethral sphincter and levator ani | Provides voluntary control of the extrinsic sphincter and pelvic floor musculature. |

*Mnemonic for Urethral Innervation & Continence:*
**S**ympathetics **S**tore (contract the urethra via alpha-receptors) and **P**arasympathetics **P**ee (relax the urethra sphincter).

#### Clinical Implications in Obstetrics and Gynecology
*   **Catheterization Risks:** During obstetric care and labor, a simple rubber catheter or silicone Foley catheter is used rather than a metal catheter to prevent severe trauma to the highly vascular and soft tissue of the female urethra.
*   **Urinary Tract Infections:** Because the female urethra is exceptionally short (only ~4 cm) and is anatomically situated in close proximity to the vagina and anus, women are significantly more prone to ascending urinary tract infections compared to men.
*   **Stress Urinary Incontinence:** Loss of structural support (such as detachment of the endopelvic fascia or muscular weakness of the levator ani) causes anatomic hypermobility of the urethra and bladder neck, frequently leading to urine leakage during coughing, sneezing, or bearing down.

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
