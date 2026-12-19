---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 225
---

# Midgut Rotation

The development of the midgut involves rapid elongation, herniation outside the abdominal cavity, a complex 270-degree counterclockwise rotation, and an eventual orderly return into the abdomen. 

#### Formation of the Midgut Loop
Due to the rapid growth of the [[liver]] and the rapid elongation of the primitive gut tube, the abdominal cavity temporarily becomes too small to accommodate the developing intestines. This results in the herniation of the midgut into the extraembryonic coelom of the [[umbilical cord]] during the 6th week of intrauterine life, a phenomenon known as the [[physiological umbilical hernia]].

The herniated midgut forms a U-shaped midgut loop. 
*   **Axis of Rotation:** The [[superior mesenteric artery]] forms the central axis around which the rotation occurs.
*   **Communication:** The apex of the loop communicates with the [[yolk sac]] via the narrow vitellointestinal duct.

The superior mesenteric artery divides the midgut loop into two segments:
1.  **Prearterial segment (Proximal/Cranial limb):** Lies cranial to the artery. 
2.  **Postarterial segment (Distal/Caudal limb):** Lies caudal to the artery and features a small swelling called the cecal bud.

| Segment of Midgut Loop | Embryological Derivatives |
| :--- | :--- |
| **Prearterial segment** | Distal half of the [[duodenum]] (below the major duodenal papilla), [[jejunum]], and the majority of the [[ileum]]. |
| **Postarterial segment** | Terminal portion of the ileum, cecum, vermiform appendix, [[ascending colon]], and the right two-thirds of the [[transverse colon]]. |

> [!warning] Diagram Alert
> normal stages of midgut rotation around the superior mesenteric artery axis

#### Stages of Midgut Rotation
The entire process involves a **total rotation of 270 degrees in a counterclockwise (anticlockwise) direction**, as viewed from the ventral aspect. This is typically divided into three 90-degree stages:

*   **First Stage (During Herniation):** 
    *   Occurs while the midgut loop is herniating into the umbilical cord.
    *   The loop rotates **90° counterclockwise**.
    *   **Result:** The prearterial segment moves to the right side, and the postarterial segment moves to the left side. The loop now lies in a horizontal plane.
*   **Second Stage (During Return):**
    *   Occurs during the 10th week of development when the intestines rapidly return to the abdominal cavity. 
    *   The return is facilitated by the regression of the mesonephros (primitive kidney), the expansion of the abdominal cavity, and the decreased growth rate of the liver.
    *   The loop undergoes another **90° counterclockwise rotation**.
    *   **Result:** The prearterial segment (coils of jejunum and ileum) returns first. It slips behind the superior mesenteric artery and settles in the left half of the abdominal cavity. 
*   **Third Stage (Final Positioning):**
    *   The postarterial segment is the last to return to the abdomen, simultaneously rotating a final **90° counterclockwise**.
    *   **Result:** The transverse colon crosses *anterior* to the superior mesenteric artery. The cecum initially settles just below the liver (subhepatic cecum) but subsequently descends into the right iliac fossa. This elongation shapes the ascending colon and accurately positions the vermiform appendix.

#### Fixation of the Gut
Following the return and rotation of the gut, certain segments of the intestines lose their free [[mesentery]] and fuse with the posterior abdominal wall (becoming retroperitoneal structures).
*   The duodenum, ascending colon, and [[descending colon]] become fixed to the posterior abdominal wall.
*   The jejunum, ileum, transverse colon, and [[sigmoid colon]] retain their mesenteries and remain mobile.

#### Congenital Anomalies of Midgut Rotation
Errors in rotation or the failure of the midgut to return to the abdominal cavity lead to severe developmental defects.

1. **Omphalocele (Exomphalos)**
   *   Failure of the physiological umbilical hernia to return to the abdominal cavity.
   *   The intestinal loops (and sometimes the liver) remain outside the abdomen, covered by a translucent sac composed of [[amnion]] and peritoneum.
   *   *Note:* Distinct from gastroschisis, where bowel herniates through an abdominal wall defect (usually to the right of the umbilicus) without a membranous covering.

2. **Nonrotation of the Midgut**
   *   The initial 90° rotation occurs, but the subsequent 180° rotation fails.
   *   **Presentation:** The small intestine lies entirely on the right side of the abdomen, and the large intestine lies entirely on the left. It is generally asymptomatic but can complicate surgical diagnoses.

3. **Reversed Rotation**
   *   The initial 90° counterclockwise rotation is normal, but the subsequent 180° rotation occurs in a **clockwise** direction.
   *   **Presentation:** The transverse colon passes *behind* the superior mesenteric artery, while the duodenum crosses *in front* of it. The SMA may compress the transverse colon, leading to bowel obstruction.

4. **Mixed Rotation and [[Malrotation]]**
   *   Incomplete 3rd stage of rotation. 
   *   The cecum remains in a subpyloric or subhepatic position. 
   *   **Complication:** Abnormal peritoneal bands called Ladd's bands extend from the undescended cecum across the duodenum to the posterior abdominal wall, compressing the duodenum and causing bilious vomiting.

5. **[[Volvulus]]**
   *   Abnormal rotation leaves the midgut suspended by a narrow mesenteric base. The mobile bowel is prone to twisting around the superior mesenteric artery, causing life-threatening ischemia and necrosis.

> [!warning] Diagram Alert
> anatomical variations in midgut malrotation including reversed rotation and nonrotation

#### Remnants of the Vitellointestinal Duct
Failure of the vitellointestinal duct to obliterate completely can lead to various anomalies, the most common being **[[Meckel's diverticulum]]** (Diverticulum ilei). 

> **Mnemonic for Meckel's diverticulum: The "Rule of 2s"**
> *   Occurs in **2%** of the population.
> *   Is **2 inches** long.
> *   Located **2 feet** proximal to the [[ileocecal valve]].
> *   Presents with **2 types of ectopic tissue** (gastric and pancreatic).
> *   Often symptomatic by **2 years** of age.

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
