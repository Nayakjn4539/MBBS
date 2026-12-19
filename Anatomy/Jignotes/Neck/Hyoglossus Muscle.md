---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1108
---
# Hyoglossus Muscle

The hyoglossus is an extrinsic muscle of the tongue and forms the third muscular plane of the suprahyoid muscles (along with the geniohyoid). It is a flat, quadrilateral muscle that plays a major role in tongue movement and serves as a vital topographical landmark in the neck for locating various neurovascular structures. 

#### Attachments, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the whole length of the greater cornua and the lateral part of the body of the hyoid bone. |
| **Insertion** | The fibers run upwards and forwards to insert into the side of the tongue, situated between the styloglossus and the inferior longitudinal muscle of the tongue. |
| **Nerve Supply** | Motor innervation is provided entirely by the [[Hypoglossal nerve]] (CN XII). |
| **Actions** | • Depresses the tongue.<br>• Makes the dorsal surface of the tongue convex.<br>• Retracts the protruded tongue. |

#### Anatomical Relations

The hyoglossus is considered a key muscular landmark in the submandibular region. Understanding its superficial and deep relations is highly tested in examinations.

| Aspect | Related Structures |
| :--- | :--- |
| **Superficial (Lateral) Relations** | • Styloglossus muscle<br>• Lingual nerve<br>• Submandibular ganglion<br>• Deep part of the [[submandibular gland]]<br>• Submandibular duct (Wharton's duct)<br>• Hypoglossal nerve (CN XII)<br>• Venae comitantes hypoglossi |
| **Deep (Medial) Relations** | • Inferior longitudinal muscle of the tongue<br>• Genioglossus muscle<br>• Middle constrictor of the pharynx<br>• Glossopharyngeal nerve (CN IX)<br>• Stylohyoid ligament<br>• lingual artery |

#### Structures Passing Deep to the Posterior Border
At the posterior border of the hyoglossus, three important structures pass deep to the muscle. From *above downwards*, these are:
1. Glossopharyngeal nerve (CN IX)
2. Stylohyoid ligament
3. Lingual artery

*Mnemonic to remember structures passing deep to the posterior border (top to bottom):* 
**G**ood **S**tudents **L**earn! 
(**G**lossopharyngeal nerve, **S**tylohyoid ligament, **L**ingual artery).

> [!warning] Diagram Alert
> coronal and lateral views showing the superficial and deep relations of the hyoglossus muscle in the submandibular region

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
