---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 421
---
# Sternum

### Overview of the Sternum

The sternum (breastbone) is a dagger-shaped flat bone that forms the anterior median part of the thoracic skeleton. It protects the vital structures of the thoracic cavity, primarily the [[heart]] and the great [[blood vessels]]. 

*   **Length:** Approximately 17 cm long; it is generally longer in males than in females.
*   **Shape:** It resembles a short sword and is functionally divided into three parts: the handle (manubrium), the blade (body of sternum), and the point (xiphoid process).

> [!warning] Diagram Alert
> Anterior and posterior views of the sternum showing the manubrium, body, xiphoid process, and muscular attachment sites

---

### Parts of the Sternum

#### 1. Manubrium Sterni
The manubrium is the quadrilateral-shaped, thickest, and strongest part of the sternum.
*   **Borders:**
    *   **Superior border:** Features a prominent central depression called the suprasternal notch (or jugular notch). On either side of this notch are the clavicular notches for articulation with the clavicles.
    *   **Lateral borders:** Articulate with the 1st costal cartilage and the upper half of the 2nd costal cartilage.
    *   **Inferior border:** Articulates with the body of sternum to form the [[manubriosternal joint]].
*   **Muscular Attachments:** 
    *   *Anterior surface:* Gives origin to the [[pectoralis major]] and the sternal head of the [[sternocleidomastoid]].
    *   *Posterior surface:* Gives origin to the sternohyoid and sternothyroid muscles.

#### 2. Body of Sternum
The body of sternum is longer, narrower, and thinner than the manubrium. It is widest near its lower end.
*   **Features:** The anterior surface is nearly flat, directed forwards and slightly upwards, and is marked by three transverse ridges representing the lines of fusion of four sternebrae (embryological segments of the sternum).
*   **Articulations:** The lateral borders articulate with the lower half of the 2nd costal cartilage, the entire 3rd to 6th costal cartilages, and the upper half of the 7th costal cartilage.
*   **Muscular Attachments:**
    *   *Anterior surface:* Gives origin to the pectoralis major.
    *   *Posterior surface:* Gives origin to the transversus thoracis muscle.

#### 3. Xiphoid Process (Xiphisternum)
The xiphoid process is the smallest and most inferior part of the sternum.
*   **Features:** It varies greatly in morphology (it may be bifid, perforated, or deflected). It is cartilaginous in youth and ossifies in adulthood. 
*   **Muscular Attachments:** Gives attachment to the [[linea alba]] at its apex, the [[rectus abdominis]] anteriorly, and the [[diaphragm]] posteriorly.

---

### The Sternal Angle (Angle of Louis)

The sternal angle is a prominent transverse ridge felt about 5 cm below the jugular notch. It marks the manubriosternal joint and is the most important clinical landmark in the thorax for rib counting. It lies at the level of the [[intervertebral disc]] between the T4 and T5 [[thoracic vertebrae]]. 

**Key Anatomical Events at the Sternal Angle:**
1.  The 2nd costal cartilage articulates here, serving as the starting point for counting ribs.
2.  It marks the horizontal plane separating the [[superior mediastinum]] from the [[inferior mediastinum]].
3.  The ascending [[aorta]] ends, the [[arch of aorta]] begins and ends, and the descending [[thoracic aorta]] begins.
4.  The [[trachea]] bifurcates into the right and left principal bronchi.
5.  The [[azygos vein]] arches over the root of the right [[lung]] to open into the [[superior vena cava]].
6.  The [[thoracic duct]] crosses from the right to the left side of the vertebral column.
7.  It marks the upper limit of the base of the heart and the location of the cardiac plexuses.

> **Mnemonic for events at the Sternal Angle:**
> **A TART**
> **A**rch of Aorta (starts & ends)
> **T**rachea (bifurcates)
> **A**zygos vein (arches over the right lung root)
> **R**ib 2 (articulates)
> **T**horacic duct (crosses to the left)

---

### Joints of the Sternum

| Joint | Articulating Parts | Type of Joint |
| :--- | :--- | :--- |
| **[[Sternoclavicular joint]]** | Manubrium & Medial end of [[clavicle]] | Saddle type of synovial joint |
| **First Sternocostal joint** | Manubrium & 1st Costal cartilage | Primary cartilaginous joint (synchondrosis) |
| **2nd–7th Sternocostal joints** | Sternum & 2nd-7th Costal cartilages | Plane type of synovial joint |
| **Manubriosternal joint** | Manubrium & Body of sternum | Secondary cartilaginous joint (symphysis) |
| **Xiphisternal joint** | Body of sternum & Xiphoid process | Primary cartilaginous joint (synchondrosis) |

---

### Clinical Anatomy

*   **Sternal Puncture (Bone Marrow Biopsy):** The upper part of the manubrium contains [[cancellous bone]] with active red [[bone marrow]]. It is a favored site for aspirating bone marrow to diagnose hematological disorders (like anemia or [[leukemia]]). A thick needle is pierced through the anterior compact plate to access the marrow.
*   **Ectopia Cordis:** A rare congenital anomaly caused by the non-fusion of the right and left sternal plates during embryonic development. This leaves the heart entirely uncovered on the surface of the chest.
*   **Pectus Excavatum (Funnel Chest):** A developmental defect where the lower part of the sternum and attached ribs are abnormally drawn inward. It is primarily caused by an abnormally short central tendon of the diaphragm.
*   **Pectus Carinatum (Pigeon Breast):** An anomaly where the upper part of the sternum and associated costal cartilages project excessively forward.
*   **Sternal Fractures:** Because the sternum is supported by the elastic costal cartilages, fractures are less common but can occur due to direct trauma (e.g., steering wheel impact during motor vehicle accidents) or indirect violence.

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
