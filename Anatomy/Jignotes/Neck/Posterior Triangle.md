---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1093
---
# Posterior Triangle

### Boundaries of the Posterior Triangle

The posterior triangle of the neck is a pyramidal space situated on the lateral aspect of the neck, posterior to the sternocleidomastoid muscle. 

*   **Anterior boundary:** Posterior border of the sternocleidomastoid muscle.
*   **Posterior boundary:** Anterior border of the trapezius muscle.
*   **Inferior boundary (Base):** Middle one-third of the clavicle.
*   **Apex:** Formed at the superior nuchal line of the occipital bone, where the sternocleidomastoid and trapezius muscles meet.

> [!warning] Diagram Alert
> boundaries and subdivisions of the posterior triangle of the neck

### Roof and Floor

**Roof**
The roof is formed by the investing layer of deep cervical fascia extending between the sternocleidomastoid and trapezius muscles. Structures piercing or lying within the superficial fascia over the roof include:
*   Platysma muscle.
*   External jugular vein and posterior external jugular vein.
*   Cutaneous branches of the cervical plexus (lesser occipital, great auricular, transverse cervical, and supraclavicular nerves).

**Floor**
The floor is formed by the Prevertebral fascia which overlies the muscles of the posterior neck. From superior to inferior, the muscular floor consists of:
1.  Splenius capitis.
2.  Levator scapulae.
3.  Scalenus posterior.
4.  Scalenus medius.
5.  Scalenus anterior.

### Subdivisions

The posterior triangle is subdivided by the inferior belly of the omohyoid muscle into two unequal triangles.

| Triangle | Location & Features | Key Contents |
| :--- | :--- | :--- |
| **Occipital Triangle** | The larger, upper subdivision. Bounded by the sternocleidomastoid, trapezius, and inferior belly of the omohyoid. | Spinal accessory nerve, cutaneous branches of the cervical plexus, transverse cervical vessels, and occipital lymph nodes. |
| **Supraclavicular (Subclavian) Triangle** | The smaller, lower subdivision. Bounded by the clavicle, inferior belly of omohyoid, and sternocleidomastoid. | Trunks of the Brachial plexus, third part of the Subclavian artery, subclavian vein, and suprascapular vessels. |

### Contents of the Posterior Triangle

The posterior triangle serves as a major conduit for neurovascular structures passing from the neck to the upper limb and back.

#### Nerves
*   **Spinal Accessory Nerve (CN XI):** Emerges just above the middle of the posterior border of the sternocleidomastoid, crosses the triangle obliquely downwards and laterally, and disappears deep to the anterior border of the trapezius to supply it. It divides the posterior triangle into upper (level Va) and lower (level Vb) lymphatic levels.
*   **Cervical Plexus Branches:** Four cutaneous branches emerge near the middle of the posterior border of the sternocleidomastoid: Lesser occipital (C2), Great auricular (C2, C3), Transverse cutaneous nerve of the neck (C2, C3), and Supraclavicular nerves (C3, C4). 
*   **Brachial Plexus:** Roots and trunks (upper, middle, and lower) emerge between the scalenus anterior and scalenus medius muscles to enter the supraclavicular triangle.
*   **Other Nerves:** Nerve to subclavius, suprascapular nerve, dorsal scapular nerve, long thoracic nerve, and phrenic nerve.

#### Blood Vessels
*   **Arteries:** 
    *   Third part of the subclavian artery (passes deep to the scalenus anterior).
    *   Transverse cervical artery and suprascapular artery (branches of the thyrocervical trunk).
    *   Occipital artery (at the apex of the triangle).
*   **Veins:** 
    *   External jugular vein (empties into the subclavian vein).
    *   Transverse cervical, suprascapular, and subclavian veins.

#### Lymphatics
*   **Supraclavicular Lymph Nodes:** Found predominantly in the supraclavicular triangle, they are part of the deep cervical chain.

### Clinical Anatomy

*   **Accessory Nerve Injury:** The spinal accessory nerve lies extremely superficial within the roof of the posterior triangle. It is highly vulnerable to iatrogenic damage during surgical procedures, notably during the biopsy of enlarged cervical lymph nodes. Injury leads to paralysis of the trapezius muscle, resulting in a drooping shoulder and an inability to shrug the shoulder against resistance.
*   **Air Embolism:** The external jugular vein pierces the investing layer of the deep cervical fascia. If the vein is lacerated (e.g., in a knife wound), the investing fascia prevents the cut ends from retracting and closing. This allows negative intrathoracic pressure to suck air into the venous system, causing a potentially fatal air embolism.
*   **Subclavian Artery Compression:** The third part of the subclavian artery may be compressed in the lower angle of the triangle between the clavicle and the first rib, particularly by a cervical rib or hypertrophied scalenus anterior muscle (Scalenus Anterior Syndrome). This results in a weakened radial pulse and ischemic symptoms in the upper limb.
*   **Supraclavicular Lymph Node Enlargement:** Enlargement of these nodes is a common clinical presentation in the posterior triangle. It is classically associated with metastatic spread from malignancies of the breast, lungs, or gastrointestinal tract (Virchow's node, Troisier's sign), as well as tuberculosis or Hodgkin's lymphoma. 

### Mnemonics
*To remember the cutaneous branches of the cervical plexus emerging into the posterior triangle, use the mnemonic **GLAST**:*
*   **G**reat auricular nerve
*   **L**esser occipital nerve
*   **A**ccessory nerve (pops out between L and S)
*   **S**upraclavicular nerves
*   **T**ransverse cervical nerve.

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
