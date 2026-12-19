---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1168
---
# Arytenoid Cartilage

The arytenoid cartilages are a pair of small, pyramid-shaped cartilages located at the posterior aspect of the larynx. They play a critical role in phonation and the sphincteric function of the larynx by providing attachment sites for the intrinsic laryngeal muscles and the vocal ligaments.

#### Gross Anatomical Features
Each arytenoid cartilage is pyramidal in shape and consists of an apex, a base, two major processes, and three surfaces. 

*   **Apex:** The pointed superior end. It articulates with the small, nodule-like corniculate cartilage.
*   **Base:** The concave inferior surface. It articulates with the sloping superior border of the Cricoid cartilage lamina to form the synovial cricoarytenoid joint.
*   **Vocal Process:** Projects anteriorly. It provides the posterior attachment site for the Vocal ligament (true vocal cord). 
*   **Muscular Process:** Projects laterally and backward. It serves as a vital lever for the attachment of the intrinsic muscles that move the vocal folds. 
*   **Surfaces:** 
    *   *Posterior surface:* Smooth and concave; covered by the transverse arytenoid muscle.
    *   *Anterolateral surface:* Convex and rough; provides attachment for the thyroarytenoid and vocalis muscles.
    *   *Medial surface:* Flat and smooth; forms the cartilaginous part of the glottis and is covered by laryngeal mucosa.

> [!warning] Diagram Alert
> posterior and lateral view of the arytenoid cartilage showing its processes and muscle attachments

#### Histological Composition
The arytenoid cartilage exhibits a dual histological makeup:
*   **Main Body:** Composed of **hyaline cartilage**, which is prone to calcification and ossification as a person ages.
*   **Apex and Vocal Process:** Composed of **elastic cartilage**, which does not calcify and provides necessary resilience and flexibility for vocal cord movement.

#### Embryological Development
The arytenoid cartilages (along with the cricoid, thyroid, and corniculate cartilages) develop from the mesenchyme of the **4th and 6th** Pharyngeal arch. The intrinsic muscles attaching to them are derived from the 6th arch and are therefore innervated by the recurrent laryngeal nerve (a branch of the vagus nerve).

#### Muscle Attachments and Actions
The arytenoid cartilage acts as a mechanical lever. Movement of the arytenoids directly translates to the opening (abduction), closing (adduction), tensing, or relaxing of the vocal folds. 

| Muscle | Attachment on Arytenoid | Action on Vocal Folds |
| :--- | :--- | :--- |
| **Posterior cricoarytenoid muscle** | Posterior surface of the muscular process | **Abducts** (opens the rima glottidis) |
| **Lateral cricoarytenoid** | Anterior surface of the muscular process | **Adducts** (closes the rima glottidis) |
| **Transverse & Oblique arytenoids** | Posterior surface of both arytenoids | **Adducts** (closes the intercartilaginous part) |
| **Thyroarytenoid** | Anterolateral surface | Relaxes / decreases tension |
| **Vocalis** | Lateral surface of the vocal process | Fine-tunes tension / local adjustments |

> **Mnemonic for Vocal Cord Abduction:**
> **PCA** = **P**ulls **C**ords **A**part. 
> The **P**osterior **C**rico**A**rytenoid is the *only* muscle that abducts the vocal cords. Damage to its nerve supply (recurrent laryngeal nerve) leaves the cords adducted.

#### Associated Ligaments and Membranes
*   **Vocal Ligament:** The thickened upper free margin of the cricothyroid membrane. It extends from the junction of the thyroid laminae anteriorly to the vocal process of the arytenoid posteriorly. 
*   **Vestibular Ligament (False Vocal Cord):** The thickened inferior free margin of the quadrangular membrane. It attaches just above the vocal process on the anterolateral surface.

#### Clinical Anatomy
*   **Cricoarytenoid Arthritis:** Because the cricoarytenoid joint is a true synovial joint, it can be involved in systemic inflammatory diseases like Rheumatoid Arthritis (RA). This can lead to joint fixation, presenting with hoarseness, stridor, or severe airway obstruction if the vocal cords become locked in an adducted position.
*   **Intubation Injury:** Prolonged endotracheal intubation can cause pressure necrosis, granuloma formation, or scarring at the vocal process of the arytenoid cartilages, leading to subsequent voice changes or airway compromise.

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
