---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1135
---
# Styloglossus

### Styloglossus Muscle

The **styloglossus** is one of the paired extrinsic muscles of the [[tongue]]. It acts as a key anatomical landmark in the upper neck and is an integral component of the styloid apparatus. 

#### Attachments, Innervation, and Action
| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the anterior and lateral surfaces of the tip of the styloid process and the adjacent stylohyoid ligament. |
| **Insertion** | Passes downwards and forwards to insert into the sides of the tongue, where its fibers interdigitate with the hyoglossus muscle. |
| **Nerve Supply** | Supplied by the [[Hypoglossal nerve]] (Cranial Nerve XII). |
| **Action** | **Retraction** of the tongue (pulls the tongue backwards and upwards into the mouth) and helps make the dorsal surface of the tongue convex. |

#### Topographical Relations
Understanding the course of the styloglossus is crucial for navigating the complex spaces of the head and neck:
*   **Vascular Relations:** As it descends from the styloid process, the styloglossus muscle passes critically **between the external and internal carotid arteries**.
*   **Muscular Relations:** In the submandibular region, it lies **superficial** to the hyoglossus muscle along with the lingual nerve, submandibular ganglion, and hypoglossal nerve.

#### Embryological Development
Like the vast majority of the tongue musculature (except the palatoglossus), the styloglossus muscle develops from the **occipital myotomes**. This embryological origin explains its motor innervation by the hypoglossal nerve, which is the nerve of the occipital myotomes.

#### The Styloid Apparatus
The styloglossus forms part of the styloid apparatus, which includes three muscles and two ligaments attached to the styloid process:
1.  **Styloglossus** (Innervated by CN XII)
2.  **Stylohyoid** (Innervated by CN VII)
3.  **Stylopharyngeus** (Innervated by CN IX)
4.  **Stylohyoid ligament** 
5.  **Stylomandibular ligament**

> [!warning] Diagram Alert
> Lateral view of the neck showing the styloid process, its attached muscles (styloid apparatus), and their insertions onto the tongue, hyoid bone, and pharynx

**Mnemonic!**
To easily remember the distinct nerve supply of the three muscles originating from the styloid process, use the phrase **"9, 7, 12 for the Pharynx, Hyoid, and Tongue"**:
*   Stylo**pharyngeus** = CN **9** (Glossopharyngeal nerve)
*   Stylo**hyoid** = CN **7** (Facial nerve)
*   Stylo**glossus** = CN **12** (Hypoglossal nerve)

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
