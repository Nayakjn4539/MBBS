---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Mesentry
up: 284
---


# Malrotation of Intestine and Mesentery

### Definition
**Malrotation** is a congenital anomaly resulting from the failure of the midgut to undergo normal rotation and fixation during embryonic development. This anatomical variance predisposes the patient to acute [[Intestinal Obstruction in neonate|intestinal obstruction]] and life-threatening midgut volvulus.

### Embryological Basis
To understand the pathology, one must recall the normal physiological rotation:
1.  **Herniation (Week 6):** The rapidly growing midgut herniates into the umbilical cord.
2.  **Rotation (Week 10):** The intestine rotates **270 degrees counter-clockwise** around the axis of the superior mesenteric artery (SMA).
3.  **Return and Fixation:** The bowel returns to the abdominal cavity. The duodenojejunal flexure (DJ flexure) becomes fixed to the left of the midline (at the Ligament of Treitz), and the caecum becomes fixed in the right iliac fossa. The mesentery obtains a broad base of attachment diagonally across the posterior abdominal wall.

In **Malrotation**, this process is arrested or incomplete.

> [!warning] Diagram Alert
> Show normal rotation (broad mesenteric base) vs. Malrotation (narrow mesenteric base with caecum in upper abdomen)

---

### Pathological Anatomy
The anatomical defects in malrotation lead to two primary surgical problems:

#### 1. Narrow Mesenteric Base (Predisposes to Volvulus)
*   Because the bowel does not rotate fully, the mesentery does not fuse broadly to the posterior abdominal wall.
*   The entire midgut (from duodenojejunal junction to mid-transverse colon) is suspended by a narrow stalk (pedicle) containing the superior mesenteric artery and vein.
*   This narrow base acts like a pivot point, allowing the bowel to twist (**Volvulus**), cutting off the blood supply.

#### 2. Ladd’s Bands (Predisposes to Obstruction)
*   The caecum remains high in the abdomen (subhepatic or in the epigastrium) instead of descending to the right iliac fossa.
*   Peritoneal bands, known as **Ladd's bands**, run from the abnormally placed caecum across the [[Parts of GI System|duodenum]] to the retroperitoneum/liver.
*   These bands compress the duodenum (usually the second or third part), causing extrinsic duodenal obstruction.

---

### Clinical Presentation

#### 1. Acute Presentation (Neonates)
This is a surgical emergency. The classic presentation is:
*   **Bilious Vomiting:** Green vomiting in a newborn is *malrotation with volvulus until proven otherwise*.
*   **Abdominal Distension:** Initially upper abdomen, but may become generalized if gangrene sets in.
*   **Rectal Bleeding:** "Red currant jelly" stools indicate mucosal ischemia and sloughing (late sign of intestinal ischemia).
*   **Shock:** Tachycardia, hypovolemia, and acidosis due to bowel infarction.

#### 2. Chronic/Subacute Presentation (Older Children/Adults)
*   **Intermittent Volvulus:** Recurrent episodes of colicky [[Chronic abdominal pain|abdominal pain]] and vomiting.
*   **Failure to Thrive:** Due to chronic malabsorption or poor feeding.
*   **Vague Symptoms:** Often misdiagnosed as "cyclic vomiting" or "abdominal migraine".

**Note:** Malrotation is often associated with other congenital anomalies like exomphalos, gastroschisis, and congenital diaphragmatic hernia. [Bailey & Love]

---

### Diagnostic Investigations

| Modality | Findings | Significance |
| :--- | :--- | :--- |
| **Upper GI Contrast Study** | **Misplaced DJ Flexure**: The DJ junction is located to the *right* of the midline (normally to the left).<br>**Corkscrew Appearance**: Spiral appearance of the distal duodenum/proximal jejunum indicating midgut volvulus. | **Gold Standard** for diagnosis. |
| **Plain X-ray Abdomen** | May show a **Double Bubble sign** (if duodenal obstruction is complete) or gasless abdomen. Often non-specific. | Useful for initial screening but cannot rule out malrotation. |
| **Ultrasound** | **Whirlpool Sign**: Swirling pattern of the mesentery and SMV around the SMA.<br>**Inversion of Vessels**: SMA is on the right of the SMV (normally SMA is to the left). | Operator dependent but non-invasive. |
| **CT Scan** | Inversion of SMA/SMV relationship. Whirlpool sign in mesentery. | Used more commonly in adults or incidental findings. |

> [!warning] Diagram Alert
> Tracing of an Upper GI contrast study showing the "Corkscrew sign" of midgut volvulus

---

### Management

**Initial Resuscitation:**
*   Nasogastric decompression.
*   Fluid resuscitation (Correction of electrolyte imbalance and acidosis).
*   Broad-spectrum antibiotics (if ischemia is suspected).

**Surgical Management: Ladd's Procedure**
This is the definitive treatment. It can be performed open (Laparotomy) or laparoscopically (if no volvulus/ischemia).

**Steps of Ladd's Procedure:**
1.  **Untwist the Volvulus:** The bowel is usually twisted *clockwise*. It must be untwisted **counter-clockwise**.
2.  **Divide Ladd's Bands:** The peritoneal bands crossing the duodenum are divided to relieve the obstruction and mobilize the straightening of the duodenum.
3.  **Widen the Mesentery:** The adhesions between loops of bowel are divided to broaden the base of the mesentery, preventing recurrent twist.
4.  **Appendicectomy:** The appendix is removed. Since the caecum will be placed in the left upper quadrant/non-anatomical position, diagnosing future appendicitis would be difficult.
5.  **Positioning:** The small bowel is placed on the **right** side of the abdomen, and the large bowel (colon) is placed on the **left** side.

**Mnemonic for Ladd's Procedure Steps:**
**"Turn Back, Cut Bands, Broaden Base, Take Appendix"**
*   **Turn Back:** Untwist volvulus (counter-clockwise).
*   **Cut Bands:** Divide Ladd's bands.
*   **Broaden Base:** Widen the mesentery.
*   **Take Appendix:** Perform appendicectomy.

---

### Complications

#### Pre-operative
*   **Bowel Infarction:** Necrosis of the entire midgut requiring massive resection.
*   **Short Bowel Syndrome:** If extensive resection is required due to gangrene.

#### Post-operative
*   **Adhesive Intestinal Obstruction:** Most common long-term complication.
*   **Recurrent Volvulus:** Rare if the mesentery is adequately widened.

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
