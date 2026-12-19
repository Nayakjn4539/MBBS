---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 224
---
# Derivatives of Midgut

### Boundaries and Blood Supply of the Midgut

The midgut forms a significant portion of the human gastrointestinal tract during embryonic development. 
*   **Extent:** The epithelium of the midgut extends from the [[ampulla of Vater]] (distal to the major duodenal papilla) in the [[duodenum]] to the junction of the right two-thirds and the left one-third of the [[transverse colon]].
*   **Blood Supply:** The definitive artery supplying all midgut derivatives is the [[superior mesenteric artery]]. 

### The Primary Midgut Loop

During development, the midgut elongates rapidly to form a U-shaped midgut loop (or primary intestinal loop) which is suspended from the posterior abdominal wall by a short mesentery. 

*   **Anterior Communication:** The apex of the loop communicates freely with the [[yolk sac]] through a narrow tube called the vitellointestinal duct.
*   **Axis of Rotation:** The superior mesenteric artery courses through the center of this mesentery to the apex of the loop, dividing the midgut loop into two distinct segments:
    1.  **Prearterial segment** (cranial portion)
    2.  **Postarterial segment** (caudal portion)

> [!warning] Diagram Alert
> formation and rotation of the primary midgut loop around the superior mesenteric artery

### Derivatives of the Midgut

The endoderm of the midgut gives rise exclusively to the epithelial lining and secretory glands of the following structures, while the surrounding splanchnic mesoderm forms the smooth muscle, connective tissue, and peritoneum. 

#### Derivatives of the Prearterial (Cranial) Segment
| Structure | Anatomical Details |
| :--- | :--- |
| **Duodenum** | The descending (second) part distal to the major duodenal papilla, along with the entire horizontal (third) and ascending (fourth) parts. |
| **Jejunum** | Forms the entirety of the [[jejunum]]. |
| **Ileum** | Forms the majority of the [[ileum]], excluding the terminal portion. |

#### Derivatives of the Postarterial (Caudal) Segment
| Structure | Anatomical Details |
| :--- | :--- |
| **Terminal Ileum** | The distal-most portion of the ileum. |
| **Cecum** | Develops from the cecal bud which arises from the postarterial segment. |
| **Appendix** | The distal narrow portion of the cecal bud forms the vermiform appendix. |
| **Ascending Colon** | Forms the entirety of the [[ascending colon]]. |
| **Transverse Colon** | Forms the proximal or right two-thirds of the transverse colon. |

> ***Mnemonic for Midgut Derivatives:*** 
> **D**on't **J**ump **I**n **C**old **A**nd **A**ngry **T**ides
> **D**istal Duodenum, **J**ejunum, **I**leum, **C**ecum, **A**ppendix, **A**scending colon, **T**ransverse colon (right 2/3).

### Embryological Events: Midgut Rotation

Due to the rapid elongation of the midgut loop and the massive growth of the fetal liver, the abdominal cavity temporarily lacks sufficient space, resulting in key morphogenetic movements:
*   **Physiological Umbilical Hernia:** The midgut loop herniates out of the abdominal cavity into the extraembryonic coelom at the umbilicus.
*   **Total Rotation:** The midgut loop undergoes a total rotation of 270 degrees counterclockwise around the axis of the superior mesenteric artery. 
    *   *First 90 degrees:* Occurs during the herniation into the umbilical cord.
    *   *Final 180 degrees:* Occurs as the intestinal loops return to the abdominal cavity. 

### Clinical Correlates & Congenital Anomalies 

*   **[[Meckel's diverticulum]] (Diverticulum ilei):** This is a persistent proximal remnant of the vitellointestinal duct presenting as an outpouching on the antimesenteric border of the ileum. 
    *   *Rule of 2s:* It occurs in about 2% of the population, is typically 2 inches long, and is located approximately 2 feet proximal to the ileocecal junction. It may contain ectopic gastric or pancreatic tissue leading to ulceration and symptoms mimicking appendicitis.
*   **Exomphalos / Omphalocele:** Failure of the midgut loop to return into the abdominal cavity, leaving coils of intestine outside the body, covered by the amnion.
*   **Errors of Rotation:**
    *   *Non-rotation:* The initial 90-degree rotation occurs, but the subsequent 180-degree rotation fails. This results in the small intestine lying entirely on the right side of the abdomen, and the large intestine on the left.
    *   *Reversed rotation:* The midgut loop rotates clockwise instead of counterclockwise. As a result, the duodenum lies anterior to the superior mesenteric artery, and the transverse colon lies posterior to it, which can cause obstruction. 
*   **Vitellointestinal fistula:** Complete persistence of the vitellointestinal duct, resulting in a patent communication between the ileum and the umbilicus, leading to fecal discharge at the umbilicus.

---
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
