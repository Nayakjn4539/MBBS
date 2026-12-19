---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 466
---
# Arch of Aorta

### Anatomy of the Arch of Aorta

The arch of aorta is the continuation of the [[ascending aorta]] and is a critical cardiovascular structure located entirely within the [[superior mediastinum]]. It arches over the root of the [[left lung]] and distributes oxygenated blood to the head, neck, and upper limbs.

#### Beginning, Course, and Termination
*   **Beginning:** It commences behind the upper border of the second right sternochondral joint.
*   **Course:** It travels upwards, backwards, and to the left, crossing the left side of the bifurcation of trachea. From there, it passes downwards behind the left bronchus and lies on the left side of the body of the fourth thoracic vertebra (T4).
*   **Termination:** It ends at the lower border of the body of the fourth thoracic vertebra, where it becomes continuous with the descending thoracic aorta. 
*   **Topographical Note:** The beginning and the end of the arch of aorta lie at the exact same horizontal level, corresponding to the sternal angle.

#### Relations of the Arch of Aorta
Because of its curved orientation within the tightly packed superior mediastinum, the arch of aorta has multiple vital relationships.

| Aspect | Related Structures |
| :--- | :--- |
| **Anterior and to the left** | Left lung and [[pleura]], left phrenic nerve, left lower cervical cardiac branch of the vagus nerve, left superior cervical cardiac branch of the [[sympathetic trunk]], and left vagus nerve. The left superior intercostal vein ascends obliquely across it. |
| **Posterior and to the right** | [[Trachea]], [[deep cardiac plexus]], left recurrent laryngeal nerve, esophagus, [[thoracic duct]], and the vertebral column. |
| **Superior** | Its three major branches (brachiocephalic trunk, left common carotid artery, left subclavian artery). These branches are crossed anteriorly by the left brachiocephalic vein. |
| **Inferior** | Bifurcation of the [[pulmonary trunk]], left main bronchus, ligamentum arteriosum, [[superficial cardiac plexus]], and the left recurrent laryngeal nerve hooking around the ligamentum arteriosum. |

> [!warning] Diagram Alert
> A schematic drawing showing the Arch of Aorta, its three major branches, and its anterior/posterior relations within the superior mediastinum

#### Branches
The arch of aorta typically gives rise to three large branches from its superior convexity (from right to left):
1.  **Brachiocephalic trunk**: The first branch, which ascends and divides into the right common carotid artery and right subclavian artery, supplying the right side of the head, neck, and brain.
2.  **Left common carotid artery**: Supplies the left side of the head, neck, and brain.
3.  **Left subclavian artery**: Supplies the left upper limb.

> **Mnemonic to remember the branches of the Arch of Aorta:**
> *"Know your **ABC'S**"*
> **A**ortic arch gives rise to:
> **B**rachiocephalic trunk
> **C**ommon Carotid (Left)
> **S**ubclavian (Left)

#### Embryological Development
*   **Derivatives:** The arch of aorta develops from the left aortic sac, the left 4th aortic arch, and the left dorsal aorta.
*   **Nerve correlation:** During development, the recurrent laryngeal nerve hooks around the distal part of the 6th arch artery; on the left side, this persists as the ligamentum arteriosum, causing the left recurrent laryngeal nerve to loop inferiorly under the aortic arch.

#### Surface Marking and Radiological Anatomy
*   **Surface Marking:** The arch of aorta lies behind the lower half of the manubrium sterni. Its upper convex border is marked by a line that begins at the right end of the sternal angle, arches upwards and to the left through the center of the manubrium, and ends at the sternal end of the left second costal cartilage.
*   **Radiology:** On a posteroanterior (PA) chest radiograph, the arch is visualized as a distinct projection beyond the left margin of the mediastinal shadow, referred to clinically as the **aortic knuckle**. The aortic knuckle becomes more prominent in old age.

#### Clinical Anatomy
*   **Aortic Arch Aneurysm**: A localized dilatation of the arch of aorta can press upon the surrounding structures, causing mediastinal syndrome. If the enlarging aneurysm compresses the left recurrent laryngeal nerve, it will lead to paralysis of left vocal cord, presenting clinically as hoarseness (dysphonia). Compression of the trachea and esophagus causes dyspnea and [[dysphagia]], respectively.
*   **[[Aortic Dissection]]**: An extremely serious condition where the wall of the aorta splits longitudinally between the intima and media, creating a false lumen. If the dissection involves the arch of aorta (classified as Stanford Type A or DeBakey Type I/II), blood flow to the coronary arteries and cerebral arteries may be severely disrupted, necessitating emergency surgical repair.
*   **Double Aortic Arch**: A congenital anomaly where the right dorsal aorta persists, resulting in a vascular ring that surrounds the trachea and esophagus. This compresses these foregut derivatives, producing symptoms of dyspnea and dysphagia.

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
