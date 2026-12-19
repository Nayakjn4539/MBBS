---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 739
---

# Clitoris

### Definition and Location
The clitoris is an erectile organ of the female reproductive system, situated in the anterior part of the pudendal cleft. It is homologous to the male penis but differs primarily in that it is significantly smaller and is not traversed by the urethra.

### Morphological Parts and Structure
The clitoris consists of a root, a body, and a glans. It is composed of highly vascular erectile tissue, but notably lacks a corpus spongiosum.

*   **Body:** The body of the clitoris can be palpated through the skin and is made up of two [[corpora cavernosa]]. These cylindrical masses of erectile tissue are enclosed within a dense fibrous sheath and are partially separated by an incomplete fibrous pectiniform septum.
*   **Root and Crura:** Each corpus cavernosum diverges proximally to form a crus (plural: crura). The crura attach the clitoris to the corresponding ischiopubic rami. Each crus is covered by the ischiocavernosus muscle.
*   **Glans Clitoris:** The free, down-turned end of the body is capped by the glans clitoridis, a small, round tubercle of spongy erectile tissue. It is exposed between the anterior ends of the labia minora and possesses a highly sensitive epithelium that plays a crucial role in sexual responses. The glans is connected to the bulbs of the vestibule by thin bands of erectile tissue called the pars intermedia.
*   **Prepuce and Frenulum:** The anterior portion of the labia minora bifurcates to enclose the clitoris; the upper layer passes over the clitoris to form the prepuce, while the lower layer passes beneath it to form the frenulum.

### Ligamentous Support
The clitoris is anchored in place by a suspensory ligament composed of dense fibrous tissue that attaches superiorly to the pubic symphysis.

> [!warning] Diagram Alert
> Sagittal and superficial view of the female external genitalia highlighting the root, body, crura, and glans of the clitoris

### Blood Supply
The arterial supply and venous drainage of the clitoris are extensive to support its erectile function. 
*   **Arterial Supply:** Branches of the [[internal pudendal artery]] supply the erectile tissues. 
    *   The deep arteries of the clitoris traverse and supply the corpora cavernosa.
    *   The dorsal arteries of the clitoris supply the glans, prepuce, and the skin/fascia of the body.
*   **Venous Drainage:** 
    *   The deep dorsal veins drain the clitoris into the internal pudendal vein.
    *   The superficial dorsal veins drain into the external pudendal and long saphenous veins.

> **Mnemonic for Arterial Supply:**
> **D**eep feeds the **C**ore (Deep artery $\rightarrow$ Corpora cavernosa).
> **D**orsal feeds the **G**uard (Dorsal artery $\rightarrow$ Glans and prepuce).

### Nerve Supply
The clitoris receives both somatic and autonomic innervation, making it a highly sensitive structure.
*   **Somatic Innervation:** The dorsal nerve of the clitoris, a terminal branch of the [[pudendal nerve]] (S2-S4), supplies the skin, body, and glans of the clitoris.
*   **Autonomic Innervation:** Parasympathetic fibers (S2-S4) travel via the pelvic splanchnic nerves to the cavernous nerves of the clitoris. These fibers are responsible for the vasodilation of erectile tissues, resulting in engorgement and erection.

### Embryological Development
The clitoris develops from the embryonic genital tubercle, a midline mesenchymal swelling situated between the urogenital membrane and the anterior abdominal wall.
*   During early fetal development, the genital tubercle elongates to form a cylindrical structure, which eventually becomes the clitoris.
*   The absence of high levels of androgens (like testosterone) in female fetuses prevents the fusion of the urogenital folds, allowing the clitoris to remain distinct from the urethral opening.

### Clinical Anatomy
*   **Clitoromegaly (Enlarged Clitoris):** In cases of female pseudohermaphroditism, an excess of androgens produced by the fetal suprarenal gland (congenital adrenal hyperplasia) can cause the clitoris to enlarge significantly, occasionally leading to the child being misidentified as male.
*   **Congenital Absence:** Complete congenital absence of the clitoris is an extremely rare anomaly.
*   **Vulnerability to Trauma:** The intimate relationship of the nerves of the clitoris and external genitalia makes them susceptible to trauma and inflammation, potentially leading to chronic pain syndromes such as vulvodynia or dyspareunia.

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
