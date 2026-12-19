---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 140
---

# Ovary Histology

### General Features and Functions of the Ovary

The [[ovary]] is an almond-shaped, pinkish-white paired organ responsible for producing female gametes and steroid hormones. 
*   **Dimensions**: Approximately 3 cm in length, 1.5 cm in width, and 1 cm in thickness.
*   **Functions**: 
    *   **Gametogenesis**: Production of the ova (female gametes).
    *   **Steroidogenesis**: Secretion of [[estrogens]] (promotes growth of reproductive organs and mammary glands) and [[progesterone]] (prepares internal genital organs for reproduction during each menstrual cycle).

> [!warning] Diagram Alert
> Microscopic cross-section of the ovary showing the cortex, medulla, and sequential development of ovarian follicles from primordial to Graafian follicle, corpus luteum, and corpus albicans

### Histological Architecture of the Ovary

Histologically, the ovary is divided into distinct zones from the periphery to the center:

*   **Germinal epithelium**: The outermost surface of the ovary is covered by a single layer of simple cuboidal epithelium, which is continuous with the mesothelium of the peritoneum. *Note: The term "germinal epithelium" is a misnomer, as it does not give rise to female gametes; primordial germ cells migrate from the [[yolk sac]] during fetal life*.
*   **[[Tunica albuginea]]**: A thin capsule of dense connective tissue lying just deep to the germinal epithelium. 
*   **Ovarian cortex**: The broad peripheral portion occupying most of the ovary. It contains a highly cellular connective tissue stroma (dense reticular fibers and spindle-shaped cells) and ovarian follicles in various stages of development (including [[atretic follicles]], [[corpus luteum]], and [[corpus albicans]]).
*   **Ovarian medulla**: The central portion consisting of loose fibroelastic connective tissue, large blood vessels, lymphatic vessels, and nerve fibers. It is continuous with the mesovarium and contains the hilum of ovary, through which blood vessels enter.

### Ovarian Follicles and Oogenesis

The ovarian cortex is the site of the ovarian cycle. Before birth, primordial germ cells differentiate into oogonia, which multiply and enlarge to form primary oocytes. These oocytes complete prophase of the first meiotic division and are arrested at the dictyotene (diplotene) stage by the oocyte maturation inhibitor (OMI) until puberty. 

Out of roughly 2 million primary oocytes present at birth, about 400,000 persist to puberty, and only around 400 to 500 will ovulate during a woman's reproductive life.

#### Stages of Follicular Development

| Follicle Stage | Histological Features |
| :--- | :--- |
| **[[Primordial Follicle]]** | Located just beneath the tunica albuginea. Consists of a primary oocyte surrounded by a single layer of flattened follicular cells. |
| **Primary Follicle** | The primary oocyte is covered by a single layer of cuboidal follicular cells. The oocyte begins secreting the zona pellucida, an acidophilic, PAS-positive layer rich in glycosaminoglycans and glycoproteins located between the oocyte and follicular cells. |
| **Secondary Follicle** | Multilayered structure. The primary oocyte is surrounded by the zona pellucida and proliferating [[granulosa cells]] featuring a fluid-filled cavity called the follicular antrum. The surrounding stroma differentiates into the vascular theca interna (secretes [[androgens]]) and the fibrous theca externa. |
| **[[Graafian Follicle]]** *(Mature Follicle)* | The largest follicle (10 mm or more), bulging on the surface of the ovary. Contains a secondary oocyte and the first polar body. The oocyte is surrounded by the membrana granulosa, forming the cumulus oophorus and discus proligerus, with a large antrum folliculi. Granulosa cells convert androgens from the theca interna into estrogens. |

### Post-Ovulatory Structures

After ovulation, the ruptured Graafian follicle undergoes a series of morphological changes:

1.  **Corpus Hemorrhagicum**: Immediately following ovulation, the collapsed follicle fills with blood.
2.  **Corpus Luteum**: The remaining follicular cells reorganize into a temporary endocrine gland. It contains two main cell types:
    *   **Granulosa lutein cells**: Large, centrally located cells that secrete progesterone.
    *   **Theca lutein cells**: Small, peripherally located cells that secrete estradiol (estrogens).
3.  **Corpus Albicans**: If fertilization does not occur, the corpus luteum undergoes complete autolysis. The cells become pyknotic and are replaced by a dense, white connective tissue scar called the corpus albicans, which slowly sinks deeper into the ovarian cortex and eventually disappears.

### Follicular Atresia and Specialized Ovarian Cells

*   **Atretic Follicles**: Most ovarian follicles degenerate before reaching maturity through a process called follicular atresia. This involves the apoptosis and autolysis of granulosa cells, hypertrophy of the theca interna, and phagocytosis by [[macrophages]]. A hallmark of a degenerating follicle is the thickening of the basement membrane to form a wavy, hyaline **glassy membrane**.
*   **Interstitial Glands**: Formed from cords of persistent luteal cells derived from atretic follicles. These glands produce steroid hormones, primarily [[estrogen]].
*   **Ovarian Hilar Cells**: Located in the hilum of ovary. These are homologous to the [[Leydig cells]] of the testis. They secrete androgens and contain characteristic rod-like inclusions known as **Reinke crystalloids**.

### Vascular Supply of the Ovary

The ovary is supplied by the [[ovarian artery]] (a branch of the abdominal aorta) and ovarian branches of the uterine artery. The **helicine artery** is the largest ovarian branch originating from the uterine artery. These arteries are highly tortuous and are enveloped by the venous **pampiniform plexus**, which consolidates to form the [[ovarian vein]]. 

### Clinical Anatomy

*   **Polycystic Ovary Syndrome (PCOS)**: A condition marked by the presence of numerous cysts within the ovary. Histologically, these cysts are lined by granulosa cells.
*   **Mucinous Tumor of Ovary**: Cystic tumors containing hundreds of cysts filled with mucin. 
*   **Determination of ovulation**: In cases of sterility, ovulation can be clinically assessed through repeated ultrasonography to observe the status of the ovarian follicles.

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
