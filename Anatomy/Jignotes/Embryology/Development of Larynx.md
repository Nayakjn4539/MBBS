---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 234
---

# Development of Larynx

#### Embryological Origins
The larynx develops from multiple embryological primordia during the 4th to 6th weeks of intrauterine life. 
*   **Lining Epithelium and Glands:** Derived from the endoderm of the cranial-most part of the laryngotracheal tube (which arises from the respiratory diverticulum).
*   **Cartilages and Muscles:** Derived from the splanchnopleuric mesoderm and [[neural crest cells]] migrating into the 4th pharyngeal arch and 6th pharyngeal arch.

#### Development of the Laryngeal Inlet
The opening that connects the developing [[pharynx]] with the laryngotracheal tube undergoes a series of morphological changes:
1.  **Slit-like stage:** Initially, the opening forms a simple sagittal slit known as the inlet of larynx or furcula of His. It is bounded cranially by the caudal part of the hypobranchial eminence and laterally by two arytenoid swellings.
2.  **U-shaped stage:** Rapid proliferation of the mesenchyme in the arytenoid swellings pushes them upwards and forwards, converting the slit into a U-shaped opening.
3.  **T-shaped stage:** Continued proliferation of the 4th pharyngeal arch and 6th pharyngeal arch mesenchyme transforms the opening into a T-shape. The horizontal limb lies caudal to the hypobranchial eminence, and the vertical limb descends between the arytenoid swellings.

> [!warning] Diagram Alert
> Flowchart illustrating the transformation of the laryngeal inlet from slit-like to U-shaped to T-shaped with the surrounding hypobranchial eminence and arytenoid swellings

#### Development of Laryngeal Cartilages
The cartilaginous framework of the larynx is formed by the condensation and chondrification of mesenchyme from the pharyngeal arches. 

| Embryological Source | Cartilage Derivatives |
| :--- | :--- |
| **4th pharyngeal arch** | [[Epiglottis]] (from the hypobranchial eminence), [[Thyroid cartilage]], Cuneiform cartilages |
| **6th pharyngeal arch** | Cricoid cartilage, Arytenoid cartilages, Corniculate cartilages |

*Mnemonic for Cartilage Origins:*
*   **4th Arch = ETC** (Epiglottis, Thyroid, [[Cuneiform]])
*   **6th Arch = ACC** (Arytenoid, Cricoid, Corniculate)

#### Development of Laryngeal Muscles and Innervation
The muscles of the larynx develop from branchial mesoderm and drag their respective arch nerve supply with them.

| Embryological Source | Muscle Derivatives | Motor Innervation |
| :--- | :--- | :--- |
| **4th pharyngeal arch** | Cricothyroid muscle | External laryngeal nerve (branch of the superior laryngeal nerve) |
| **6th pharyngeal arch** | All other intrinsic muscles of larynx | Recurrent laryngeal nerve (branch of the [[vagus nerve]]) |

**Sensory Innervation:**
The vocal folds serve as the embryological boundary between the territories of the 4th and 6th pharyngeal arches.
*   **Mucosa above the vocal folds:** Supplied by the internal laryngeal nerve (from the 4th arch).
*   **Mucosa below the vocal folds:** Supplied by the recurrent laryngeal nerve (from the 6th arch).

#### Formation of the Laryngeal Cavity
*   **Occlusion:** During early development, the laryngeal epithelium proliferates rapidly, completely occluding the laryngeal lumen.
*   **Recanalization:** By the 10th week, vacuolation and recanalization occur to restore the lumen. 
*   **Ventricle Formation:** The recanalization process creates two lateral recesses known as the ventricles of larynx. 
*   **Vocal Cords:** The tissue folds bounding these recesses differentiate into an upper pair of vestibular folds (false vocal cords) and a lower pair of vocal folds (true vocal cords).

#### Congenital Anomalies of the Larynx
*   **Laryngeal atresia and [[Laryngeal stenosis]]:** Occurs due to the failure of complete recanalization of the laryngeal lumen. It causes severe airway obstruction at birth.
*   **Laryngeal web:** A milder form of incomplete recanalization leaving a membranous web, typically bridging across the vocal folds.
*   **Laryngocele:** An abnormal enlargement of the laryngeal saccule. It may extend beyond the larynx and present as a visible, compressible neck swelling.
*   **Laryngoptosis:** A condition where the larynx rests abnormally low in the neck, sometimes positioned entirely behind the [[sternum]].
*   **Laryngo-tracheo-oesophageal cleft:** Failure of fusion of the posterior cricoid lamina and abnormal development of the tracheoesophageal septum, creating a posterior sagittal communication between the larynx and the pharynx.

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
