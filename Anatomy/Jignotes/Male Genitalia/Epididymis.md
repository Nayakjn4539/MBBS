---
status: pending
tags: []
subject: Anatomy
topic: Male Genitalia
up: 726
---

# Epididymis

### Gross Anatomy and Location
The epididymis is a firm, crescent-shaped structure situated along the posterior and slightly lateral surface of the [[Testis]]. It acts as an essential component of the male reproductive duct system, serving as a highly convoluted reservoir connecting the testis to the Ductus deferens. 

*   **Coverings**: It is completely enveloped by the tunica vaginalis (continuous with that covering the testis).
*   **Sinus of the Epididymis**: A deep groove located on the lateral aspect, formed by the invagination of the visceral layer of the tunica vaginalis, which distinctly separates the medial surface of the epididymis from the testis.

> [!warning] Diagram Alert
> Sagittal section of the testis and epididymis illustrating the head, body, tail, and sinus of the epididymis

### Anatomical Parts
The epididymis is anatomically and functionally divided into three main regions:

1.  **Head (Caput)**: The enlarged, superior portion capping the upper pole of the testis. It receives 8 to 15 highly coiled *efferent ductules* (vasa efferentia) emerging from the rete testis.
2.  **Body (Corpus)**: The intermediate portion. The multiple efferent ductules converge to form a single, highly convoluted duct known as the *duct of the epididymis*.
3.  **Tail (Cauda)**: The inferior, narrower pole. At its lowest point, the convoluted duct of the epididymis straightens and becomes continuous with the Ductus deferens.

### Microscopic Anatomy (Histology)
The epididymal duct is an extremely long, coiled tube (measuring approximately 3 to 6 meters when uncoiled) neatly packed into a small space. 

*   **Epithelium**: The lumen is lined by **pseudostratified columnar epithelium** featuring characteristic non-motile surface microvilli called *stereocilia*. 
*   **Muscular Coat**: The ducts are surrounded by connective tissue and a thin coat of circularly arranged smooth muscle fibers. The smooth muscle thickness increases toward the tail to aid in the powerful peristaltic propulsion of sperms during ejaculation.

#### Cellular Composition of the Epididymal Epithelium
| Cell Type | Morphological Features | Key Function |
| :--- | :--- | :--- |
| **Principal Cells** | Tall columnar cells extending from the basal lamina to the lumen; bear prominent stereocilia. | Absorption of fluid and secretion of decapacitation factors. |
| **Basal Cells** | Small, round cells located near the basement membrane; do not reach the lumen. | Serve as stem cells to replenish the principal cells. |
| **Halo Cells** | Few, small intraepithelial cells found dispersed in the epithelium. | Intraepithelial lymphocytes providing local immune defense. |

### Functions
The epididymis is far more than a passive conduit; it is a highly active physiological environment:
*   **Maturation & Motility**: It is the principal site where Spermatozoa mature and acquire their progressive motility.
*   **Storage**: Acts as the primary reservoir for mature sperm, particularly in the tail region.
*   **Absorption**: The stereocilia actively absorb excess fluid secreted by the seminiferous tubules of the testis, concentrating the sperm.
*   **Secretion**: Secretes surface-associated *decapacitation factor* (a glycoprotein) that coats the spermatozoa, preventing premature activation (capacitation) until they reach the female reproductive tract.
*   **Phagocytosis**: Removes residual bodies, cellular debris, and defective spermatozoa.

> **Mnemonic:** For the functions of the Epididymis, remember **SAMP**!
> **S**torage
> **A**bsorption
> **M**aturation/Motility
> **P**hagocytosis

### Embryology
*   **Development**: The epididymis develops exclusively from the highly coiled cranial part of the Mesonephric duct (Wolffian duct) under the influence of testosterone.
*   **Appendix of the Epididymis**: A small, rounded, pedunculated vestigial remnant often attached to the head of the epididymis. It represents the extreme cranial end of the mesonephric duct and can occasionally form cysts.

### Clinical Anatomy
*   **Epididymal Cysts**: Fluid-filled, benign cysts that can arise from the epididymal tubules anywhere in the head, body, or tail.
*   **Spermatoceles**: Specific types of retention cysts containing sperm, essentially representing aneurysms of the efferent ductules located specifically at the *head* of the epididymis. 
*   **Epididymitis**: Inflammation of the epididymis, often secondary to urinary tract infections, prostatitis, or sexually transmitted infections.
*   **Epididymal Non-fusion**: A congenital anomaly where the epididymis fails to fuse properly with the testis, commonly associated with cryptorchidism (undescended testis).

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
