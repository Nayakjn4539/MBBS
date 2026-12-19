---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 232
---

# Development of Spleen

The spleen is a highly vascular lymphoid organ that develops primarily to act as a blood filter and an essential component of the immune system. Its development involves complex interactions between varying layers of embryonic tissue and significant positional shifts driven by the development of the adjacent gastrointestinal tract. 

#### Embryological Origin
The spleen possesses a dual origin, arising from two distinct embryonic tissues:
*   **Coelomic epithelium:** Contributes to the dorsal mesogastrium mesenchyme.
*   **Angiogenic mesenchyme:** Derived from the developing mesenteric blood vessels.
*   **Timing:** Development begins during the 6th week of intrauterine life (stages 15–17). 
*   *Note:* Recent experimental studies in mouse embryos also suggest a minor contribution from [[neural crest cells]], which invade the spleen via the splenic vessels to form astrocyte-like glial cell populations.

#### Morphogenesis (Structural Formation)
The macroscopic formation of the spleen occurs through the fusion of multiple smaller independent modules:
1.  **Appearance of Spleniculi:** The organ first appears as localized thickenings of the coelomic epithelium within the left layer of the dorsal mesogastrium, near the cranial end of the developing [[stomach]]. 
2.  **Mesenchymal Proliferation:** These proliferating cells form small, separate lobular masses of splenic tissue known as spleniculi (or splenic nodules).
3.  **Fusion of Lobules:** The proliferating spleniculi project into the dorsal mesogastrium and subsequently fuse together to form a single, large lobulated mass.
4.  **Formation of Splenic Notches:** The classical notched appearance on the superior border of the adult spleen is an anatomical remnant and direct evidence of this multi-nodular, lobulated fetal development.

> [!warning] Diagram Alert
> Transverse section of the embryo showing the development of the spleen within the left layer of the dorsal mesogastrium, illustrating its relationship to the rotating stomach and the forming lesser sac

#### Histogenesis (Cellular Differentiation)
The microscopic architecture of the spleen matures progressively throughout the fetal period:
*   **Connective Tissue Framework:** The splenic capsule, connective tissue septa (trabeculae), and reticular fibers differentiate directly from the mesoderm.
*   **Cellular Segregation:** 
    *   The mesenchymal cells differentiate into lymphoblasts and various blood-forming cells, serving as a major site for hematopoiesis during fetal life.
    *   By 17 postmenstrual weeks, α-SMA-positive reticulum cells organize around the arterioles to form a reticular framework.
    *   By 24 weeks, [[T lymphocytes]] and [[B lymphocytes]] segregate into distinct territories. [[T cells]] populate the SMA-positive reticular framework (forming the periarticular lymphoid sheath), while [[B cells]] aggregate to form definitive lymphoid follicles. 

#### Positional Changes and Peritoneal Ligaments
The developing spleen is subjected to major spatial repositioning due to the growth of adjacent organs:
*   **Stomach Rotation:** As the stomach rotates and the right pleuroperitoneal canal expands toward the left, the dorsal mesogastrium undergoes extensive lengthening.
*   **Final Position:** This rotation pulls the spleen into the left hypochondrium, where it forms the left boundary of the lesser sac of peritoneum.
*   **Ligament Formation:** The presence of the spleen divides the dorsal mesogastrium into two distinct peritoneal ligaments:
    1.  **Gastrosplenic ligament:** Connects the spleen to the greater curvature of the stomach.
    2.  **Lienorenal ligament (or Splenorenal ligament):** Connects the spleen to the posterior abdominal wall and left kidney.

#### Congenital Anomalies of the Spleen

| Anomaly | Description | Embryological Basis |
| :--- | :--- | :--- |
| **Lobulated Spleen** | The spleen retains deep clefts on its surface. | Incomplete fusion of the fetal spleniculi. |
| **Accessory Spleen** | Presence of extra, fully functional splenic tissue outside the main organ. | Failure of one or more spleniculi (nodules) to fuse with the main splenic mass during the 6th week. |
| **Agenesis of Spleen** | Complete absence of the spleen. | Failure of the mesenchymal cells to condense in the dorsal mesogastrium. |
| **Situs Inversus** | The spleen is abnormally located on the right side of the abdomen. | Error in lateralization and rotation of the primitive gut tube. |
| **Splenogonadal Fusion** | Splenic tissue is physically connected to the gonad (more common in males, usually left-sided). | Abnormal connection between the developing spleen and gonad during early gestation. |

> **💡 Mnemonic for Locations of Accessory Spleen:** 
> To remember where accessory spleens are most commonly found, think of the phrase **"SPLEEN"**:
> *   **S** - [[Spermatic cord]]
> *   **P** - [[Pancreas]] (within its substance)
> *   **L** - Ligaments (Gastrosplenic ligament, Lienorenal ligament, Broad ligament of the uterus)
> *   **E** - Extra omentum ([[Greater omentum]])
> *   **E** - **E**ntrance of the spleen (Hilum of spleen)
> *   **N** - **N**ear the [[splenic artery]]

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
