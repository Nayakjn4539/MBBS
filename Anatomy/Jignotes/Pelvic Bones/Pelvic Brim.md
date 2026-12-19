---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 676
---

# Pelvic Brim

The **pelvic brim** is an oblique, continuous, and curved bony ring that defines the boundary of the pelvic inlet (superior pelvic aperture). It serves as the major anatomical dividing line that separates the greater (false) pelvis superiorly from the lesser (true) pelvis inferiorly. 

#### Anatomical Boundaries (Formation)
The pelvic brim is formed by a continuous line of bony landmarks on both sides, which meet in the midline anteriorly and posteriorly. The lateral and anterior components are collectively referred to as the linea terminalis. 

Tracing the pelvic brim from posterior to anterior, it consists of the following bony structures:

| Aspect | Bony Structure | Description |
| :--- | :--- | :--- |
| **Posterior** | sacral promontory | The prominent, anteriorly projecting anterosuperior edge of the body of the first sacral vertebra (S1). |
| **Posterior** | Anterior margin of the Ala | The smooth, flared lateral wing of the sacrum extending from the promontory. |
| **Lateral** | arcuate line of the Ilium | A smooth, rounded ridge running anteroinferiorly along the inner surface of the ilium. |
| **Anterolateral** | Pectineal line (Pecten pubis) | A sharp ridge on the superior ramus of the pubis. |
| **Anterior** | Pubic crest | The thickened upper border of the pubic body. |
| **Anterior (Midline)** | Upper margin of Pubic Symphysis | The midline secondary cartilaginous joint uniting the two pubic bones. |

#### Orientation and Angles
*   **Anatomical Position:** In a normal standing posture, the anterior superior iliac spines (ASIS) and the pubic symphysis lie in the same coronal plane. 
*   **Angle of Inlet:** Because of this pelvic tilt, the plane of the pelvic brim (pelvic inlet) is not horizontal. It tilts anteroinferiorly, making an angle of **50° to 60°** with the horizontal plane.
*   **Axis of the Inlet:** The axis of the pelvic inlet is directed downwards and backwards.

> [!warning] Diagram Alert
> superior view of the articulated bony pelvis highlighting the continuous bony ring of the pelvic brim and its component parts

#### Structures Crossing the Pelvic Brim
Because the pelvic brim is the gateway between the abdominal cavity and the pelvic cavity, numerous vital structures cross it. These can be categorized as follows:

**1. Viscera and Tubes:**
*   **Ureter:** Crosses the pelvic brim near the bifurcation of the common iliac artery to enter the true pelvis.
*   **Ductus Deferens** *(in males)*: Crosses the brim passing from the deep inguinal ring toward the prostate.
*   **Round Ligament of the Uterus** *(in females)*: Crosses the brim to enter the deep inguinal ring.
*   **Sigmoid Colon:** Crosses the brim on the left side to become the continuous with the rectum.
*   **Coils of Intestine:** Terminal ileum and parts of the jejunum frequently hang down into the true pelvis across the brim.

**2. Blood Vessels:**
*   **Ovarian/Testicular Vessels:** Cross the brim to supply the gonads (ovarian vessels enter the suspensory ligament of the ovary).
*   **Internal Iliac Artery and Vein:** The common iliac vessels bifurcate near the pelvic brim, and the internal iliac vessels descend across it.
*   **Iliolumbar Artery:** Ascends outwards across the brim.
*   **Superior Rectal Vessels:** Cross the brim on the left side to supply the rectum.

**3. Nerves:**
*   **Obturator Nerve:** Descends along the lateral pelvic wall crossing the brim.
*   **Lumbosacral Trunk:** Formed by L4 and L5 roots, it crosses the pelvic brim anterior to the sacroiliac joint to join the sacral plexus.
*   **Sympathetic Trunks:** Descend across the pelvic brim to enter the lesser pelvis.
*   **Autonomic Nerve Plexuses:** Superior hypogastric plexus fibers cross the brim to form the inferior hypogastric plexuses.

**4. Ligaments:**
*   **Lateral Umbilical Ligament:** The obliterated umbilical artery crossing the brim.
*   **Median Umbilical Ligament:** The obliterated urachus ascending from the apex of the bladder.

#### Mnemonic
To easily remember the critical structures that cross the pelvic brim specifically over the **Ala of the Sacrum** (from lateral to medial):
**OILS**
*   **O** – **O**bturator nerve
*   **I** – **I**liolumbar artery
*   **L** – **L**umbosacral trunk
*   **S** – **S**ympathetic chain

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
