---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 253
---

# Development of Lymphatic Systems

### Embryological Origins and Molecular Regulation

The development of the lymphatic system begins around the end of the 5th week of embryonic life, shortly after the cardiovascular system begins to form.

*   **Origin**: The lymphatic vessels are predominantly formed from lymphatic endothelial cells that bud off from the endothelium of early veins (specifically the cardinal veins) as well as arising *de novo* from local [[mesenchyme]].
*   **Molecular Regulation**: The specification of lymphatic endothelial cells is heavily dependent on the expression of the transcription factor **PROX1** (Prospero homeobox protein 1). Disruption of PROX1 leads to a complete failure of lymphatic vessel development. Other critical molecular markers include **VEGFR3** (Vascular endothelial growth factor receptor 3) and **angiopoietin 1**.

---

### The Six Primary Lymph Sacs

The initial manifestation of the lymphatic system is the development of endothelium-lined spaces called lymph sacs. There are six primary lymph sacs that develop in the embryo:

| Lymph Sac | Quantity | Anatomical Location |
| :--- | :--- | :--- |
| **Jugular lymph sacs** | 2 (Paired) | Located at the junction of the subclavian veins and the anterior cardinal veins (or precardinal veins). |
| **Posterior lymph sacs** (or **iliac lymph sacs**) | 2 (Paired) | Located near the bifurcation of the common iliac veins. |
| **Retroperitoneal lymph sac** | 1 (Unpaired) | Located in the root of the [[mesentery]] on the posterior abdominal wall, near the developing suprarenal glands. |
| **[[Cisterna chyli]]** | 1 (Unpaired) | Located in the midline, opposite the 3rd and 4th lumbar vertebrae, just caudal to the retroperitoneal lymph sac. |

> [!warning] Diagram Alert
> Illustration showing the anatomical locations of the six primary lymph sacs in a developing human embryo in relation to the cardinal venous system

***Mnemonic to remember the 6 primary lymph sacs:***
**"2 JUGS and 2 POSTS hold a RETRO CHALICE"**
*   **2 JUGS**: Paired **Jugular** lymph sacs
*   **2 POSTS**: Paired **Posterior** (Iliac) lymph sacs
*   **RETRO**: Unpaired **Retroperitoneal** lymph sac
*   **CHALICE**: Unpaired Cisterna **Chyli**

---

### Development of the Main Lymphatic Channels

The primary lymph sacs are subsequently connected by a network of newly sprouting lymphatic vessels. The most clinically significant of these are the right and left longitudinal channels that connect the cisterna chyli to the jugular lymph sacs. 

These two channels eventually form a large transverse anastomosis across the midline, paving the way for the formation of the major adult lymphatic ducts:

1.  **[[Thoracic duct]]**: The largest lymphatic vessel in the body is formed by the fusion of three distinct embryonic segments:
    *   The caudal portion of the *right* longitudinal channel.
    *   The transverse midline anastomosis.
    *   The cranial portion of the *left* longitudinal channel.
2.  **Right lymphatic duct**: This structure is derived simply from the cranial portion of the *right* longitudinal channel.

> [!warning] Diagram Alert
> Flowchart depicting the fusion of the right and left longitudinal lymphatic channels and the midline anastomosis to form the adult thoracic duct and right lymphatic duct

---

### Development of Lymph Nodes

With the exception of the cisterna chyli (which remains a dilated sac), the primary lymph sacs and early lymphatic plexuses are eventually transformed into [[lymph nodes]].

*   **Mesenchymal Invasion**: The early lymph sacs are invaded by strands of surrounding [[connective tissue]] (mesenchyme), which breaks the sacs up into a network of lymphatic channels.
*   **Sinus Formation**: The outermost portion of the original lymph sac remains as the continuous subcapsular sinus of the future lymph node. 
*   **Lymphocyte Infiltration**: The mesenchymal stroma is infiltrated by immature [[lymphocytes]] derived originally from hematopoietic stem cells in the [[yolk sac]], fetal liver, and later the [[bone marrow]].
*   **Compartmentalization**: By the 10th week of post-fertilization development, the [[lymph node]] differentiates morphologically into distinct medullary and cortical compartments.

---

### Development of Associated Lymphoid Organs

#### The Spleen
*   **Origin**: Develops from a condensation of mesenchymal cells within the dorsal mesogastrium during the 5th week of intrauterine life.
*   **Morphogenesis**: Initially forms as multiple lobulated masses of tissue known as spleniculi. These small lobules later fuse to form a single, unified [[spleen]]. 
*   *Note*: The characteristic notches on the superior border of the adult spleen are embryological remnants of this lobulated development.

#### The Thymus
*   **Origin**: Primarily derived from the endoderm of the third pharyngeal pouch (which forms the ventral wing).
*   **Morphogenesis**: The endodermal epithelium forms the epithelioreticular cells and the unique Hassall's corpuscles. This endodermal framework is subsequently invaded by vascular mesoderm and bone-marrow-derived lymphoblasts (thymocytes), giving the organ its characteristic lobulated appearance. 

#### The Palatine Tonsils
*   **Origin**: Develop from the endoderm of the second pharyngeal pouch.
*   **Morphogenesis**: The epithelial lining proliferates to form solid cords that later canalize into tonsillar crypts. Around the 3rd to 5th month of development, the surrounding mesoderm is infiltrated by lymphatic tissue to finalize the structure of the [[palatine tonsil]].

#### Gut-Associated Lymphoid Tissue (GALT)
*   Aggregations of lymphoid tissue, such as Peyer's patches, begin to appear in the lamina propria of the gut around weeks 14-16. The overlying endoderm interacts with the lymphoid mesenchyme to form specialized transport cells called M cells.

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
