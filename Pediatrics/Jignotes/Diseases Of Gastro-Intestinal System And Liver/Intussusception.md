---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 259
---

# Intussusception

**Definition**
Intussusception is a pediatric surgical emergency characterized by the invagination (telescoping) of a proximal segment of the bowel (the intussusceptum) into the lumen of the adjacent distal bowel segment (the intussuscipiens). This leads to mechanical [[Intestinal Obstruction in neonate|intestinal obstruction]] and potential vascular compromise of the affected bowel.

**Epidemiology**
*   The highest incidence is seen in infants between **6 to 9 months of age**.
*   **Ileocolic intussusception** is the most common anatomical variant, accounting for approximately 90% of all cases.

**Aetiology and Pathogenesis**
The exact cause depends on the age of the patient:
*   **Idiopathic (Most Common)**: In the majority of young infants, no specific pathological lead point is found. It is often preceded by a viral infection (like gastroenteritis or upper respiratory tract infection) which causes lymphoid hyperplasia of the Peyer's patches in the terminal ileum, acting as a lead point.
*   **Identifiable Lead Points**: More commonly seen in older children. Structural abnormalities act as a traction point that gets pulled forward by peristalsis. Common lead points include:
    *   [[Meckel's diverticulum]]
    *   Intestinal polyps (e.g., seen in [[Peutz-Jeghers syndrome]])
    *   [[Lymphoma]]
    *   Submucosal hemorrhage or edema (classically associated with [[Henoch-Schönlein purpura]] / IgA vasculitis)
    *   Heavy [[Ascaris lumbricoides]] infestation (worm bolus)
    *   [[Cystic fibrosis]] (inspissated meconium)

**Clinical Features**
The clinical presentation can be dramatic and occasionally confusing, sometimes mimicking gastroenteritis or even meningitis due to altered sensorium. 
*   **Colicky Abdominal Pain**: The infant presents with sudden, severe, episodic bouts of screaming and crying, often drawing the legs up to the abdomen. The infant may appear completely well and playful between the painful episodes.
*   **Pallor and Lethargy**: Transient extreme pallor and a distant, obtunded appearance commonly follow the painful bouts.
*   **Vomiting**: Initially non-bilious, reflecting reflex vomiting, but can progress to bilious vomiting as intestinal obstruction sets in.
*   **Redcurrant Jelly Stools**: The passage of bloody stool mixed with mucus. This is a classic, albeit later, sign indicating venous congestion and bowel ischemia.
*   **Sausage-Shaped Mass**: A palpable, tender, sausage-shaped lump may be felt in the upper abdomen (often right upper quadrant), while the right lower quadrant may feel peculiarly empty (Dance's sign).
*   **Rectal Examination**: May reveal blood on the examining finger or, occasionally, the apex of the intussusceptum feeling like a cervix-like mass.
*   **Systemic Toxicity**: Fever and prostration usually appear around 24 hours after the onset, signifying transmural bacterial migration across the congested serosa.

**Investigations and Diagnosis**
*   **Ultrasound of the Abdomen**: This is the investigation of choice. 
    *   *Transverse/Axial view*: Reveals the characteristic **target sign** (alternating hypoechoic and hyperechoic concentric rings representing the layers of the bowel).
    *   *Longitudinal view*: Reveals the **pseudokidney sign**.
*   **Plain Abdominal X-ray**: May be normal in about 25% of cases. It can show an absence of bowel gas in the right lower quadrant, a soft tissue mass, and dilated loops of small bowel with air-fluid levels indicative of obstruction.
*   **Contrast Enema (Barium/Water-soluble)**: Historically used for diagnosis, it may show the intussusception as an **inverted cap** or a **claw sign** due to the obstruction of the retrograde progression of contrast.

> [!warning] Diagram Alert
> ultrasound image showing the transverse target sign and longitudinal pseudokidney sign characteristic of intussusception

**Management**
Management depends on the clinical stability of the child and the duration of symptoms.

*   **Conservative / Non-Operative Management**:
    *   **Pneumatic or Hydrostatic Reduction**: If there are no signs of peritonitis or perforation, reduction by an air contrast enema or liquid contrast enema under fluoroscopic or ultrasound guidance is the initial treatment of choice. This should ideally be performed in a pediatric surgical center.
    *   *Signs of successful reduction*: Free flow of air/contrast into the cecum and widespread reflux into the terminal ileum, disappearance of the abdominal mass, and clinical improvement of the infant.

*   **Surgical Management**:
    *   Indicated in cases of:
        *   Failed hydrostatic/pneumatic reduction (occurs in about 25% of cases).
        *   Clinical or radiological evidence of bowel perforation or [[peritonitis]].
        *   Severe shock or toxicity.
        *   Recurrence of intussusception (occurs in 4-10% of cases).
        *   Suspicion of a pathological lead point (especially in older children).
    *   *Procedure*: Manual operative reduction (milking the bowel backwards). If the bowel is irreducible, necrotic, or gangrenous, bowel resection with primary anastomosis is performed.

**Complications**
*   Bowel ischemia, necrosis, and [[gangrene]] due to vascular occlusion.
*   Bowel perforation leading to severe peritonitis.
*   [[Septic shock]] and severe dehydration.

**Prognosis**
The prognosis is generally excellent if diagnosed and treated early. However, it is invariably fatal if left unreduced due to the progression to bowel gangrene, perforation, and sepsis.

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
