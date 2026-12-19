---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 566
---

# Umbilicus

#### Anatomical Definition and Composition
The umbilicus is a normal fibrous cicatrix (scar) in the anterior abdominal wall that forms from the remnants of the root of the umbilical cord. It consists of the skin, a fibrous layer representing the fusion of the round ligament of the liver, the median umbilical ligament, and the two medial umbilical ligaments, the transversalis fascia, the umbilical fascia surrounding the urachal remnant, and the parietal peritoneum. 

#### Position
*   In healthy adults, the umbilicus normally lies in the anterior median line at the level of the intervertebral disc between the third and fourth lumbar (L3-L4) vertebrae.
*   The position of the umbilicus is highly variable; it tends to be situated at a more inferior level in infants, in men, in obese individuals with a pendulous abdomen, and with advancing age.

#### Embryological Significance
The umbilicus represents a critical developmental junction where multiple embryonic tissues and physiological systems converge. 
*   It is the meeting point of the four folds of the embryonic plate: the head fold, the tail fold, and the two lateral folds.
*   It serves as the meeting point for three major embryonic systems:
    1.  **Digestive System:** Represented by the Vitellointestinal duct, which provides a communication between the midgut and the extraembryonic part of the yolk sac.
    2.  **Excretory System:** Represented by the Urachus, which develops from the allantoic diverticulum and connects the apex of the primitive urinary bladder to the umbilicus.
    3.  **Vascular System:** Represented by the umbilical vessels, which consist of two tortuous umbilical arteries and a single umbilical vein that are embedded in a mucoid connective tissue known as Wharton's jelly.

> [!warning] Diagram Alert
> A sagittal and transverse cross-sectional view of the fetal abdomen showing the structures passing through the umbilicus during fetal life, including the vitellointestinal duct, urachus, and umbilical vessels.

#### Anatomical Significance
The umbilicus acts as a major anatomical landmark defining the venous, lymphatic, and nervous territories of the anterior abdominal wall.

*   **The Watershed Line:** With reference to lymphatic and venous drainage, the horizontal plane of the umbilicus acts as a strict physiological "watershed". 
    *   *Above the umbilicus:* Venous blood and lymph fluid flow upwards, ultimately draining towards the axillary veins and axillary lymph nodes.
    *   *Below the umbilicus:* Venous blood and lymph fluid flow downwards, draining towards the femoral veins and superficial inguinal lymph nodes. 
    *   These fluids do not normally cross the transverse umbilical plane in healthy individuals.
*   **Portosystemic Anastomoses:** The umbilicus is one of the crucial sites in the body where the tributaries of the portal vein (paraumbilical veins running along the ligamentum teres) anatomose with the systemic veins (superior and inferior epigastric veins).
*   **Sensory Innervation:** The skin immediately surrounding the umbilicus is consistently supplied by the T10 spinal segment via the tenth intercostal nerve.

#### Clinical Significance
Because of its complex embryology and vascular relationships, the umbilicus is a focal point for various clinical conditions and developmental anomalies.

**1. Congenital Anomalies:**
| Anomaly | Embryological Basis | Clinical Presentation |
| :--- | :--- | :--- |
| **Faecal Fistula** | Persistence of a completely patent vitellointestinal duct connecting the ileum to the surface. | Discharge of faecal matter (meconium) directly from the umbilicus. |
| **Raspberry Red Tumour** | Remnants of the vitellointestinal duct mucosa retained at the umbilicus. | A cherry-red or raspberry-like mucosal mass presenting at the umbilicus. |
| **Urinary Fistula** | Persistence of a patent urachus forming a completely open channel to the bladder. | Continuous or intermittent discharge of urine from the umbilicus. |
| **Congenital Umbilical Hernia** | Defect in the closure of the muscular layer and skin of the anterior abdominal wall around the umbilical ring. | Protrusion of intra-abdominal contents covered by peritoneum through the umbilical ring. |
| **Exomphalos (Omphalocele)** | Failure of the physiological midgut loop to return to the abdominal cavity from the extraembryonic coelom. | Intestinal loops remain outside the abdomen inside the umbilical cord, covered *only* by the amnion. |

**2. Caput medusae and [[Portal hypertension]]:**
In cases of portal obstruction (such as liver cirrhosis), the normally closed portocaval anastomoses at the umbilicus open up to bypass the liver. The increased pressure causes the paraumbilical veins to massively dilate and radiate outwards from the umbilicus, resembling the head of the mythical Medusa. 

**3. Referred Pain of Appendicitis:**
The visceral peritoneum of the vermiform appendix is innervated by the lesser splanchnic nerve, which carries afferent pain fibers to the T10 segment of the spinal cord. Since somatic sensory fibers from the skin around the umbilicus also travel to the T10 segment, the brain interprets the early visceral pain of appendicitis as somatic pain arising from the umbilical region.

**4. Surgical Access:**
The umbilicus is a natural scar where all layers of the anterior abdominal wall fuse, making it the thinnest part of the abdomen. Because of this, it is the most common and preferred site for the initial port placement and access to the peritoneal cavity during laparoscopic surgeries.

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
