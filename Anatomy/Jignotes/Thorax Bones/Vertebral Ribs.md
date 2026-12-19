---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 427
---

# Vertebral Ribs

### Vertebral Ribs (Floating Ribs)

The 11th and 12th pairs of [[ribs]] are anatomically designated as vertebral ribs, widely known as floating ribs. They are a subcategory of the false ribs. 

#### Classification and Nomenclature
* **Based on Articulation:** They are classified as false ribs because their anterior cartilaginous ends do not articulate with the [[sternum]]. They are specifically called floating ribs because their anterior ends are completely free and do not even attach to the higher costal cartilages to form the costal margin. 
* **Based on Morphology:** They are classified as [[atypical ribs]]. The atypical ribs in the human thoracic cage include the 1st, 2nd, 10th, 11th, and 12th ribs. 

> [!warning] Diagram Alert
> Posterior and lateral view of the thoracic cage highlighting the 11th and 12th vertebral ribs and their free anterior ends

#### Morphological Features
The vertebral ribs possess unique anatomical characteristics that distinguish them from typical ribs. Because the 11th and 12th [[thoracic vertebrae]] display atypical features (having complete circular facets on their vertebral bodies and lacking facets on their transverse processes), their corresponding ribs adapt accordingly:
* **Head:** Bears only a single, large articular facet that articulates with the complete circular facet on the body of its numerically corresponding vertebra.
* **Neck and Tubercle:** Both the neck and the tubercle are completely absent. 
* **Transverse Articulation:** Because there is no tubercle, they do not articulate with the transverse process of the vertebrae, meaning there is no [[costotransverse joint]].
* **Anterior End:** Tapered and capped by a small tip of costal cartilage, ending freely in the lateral abdominal musculature.

#### Differences Between the 11th and 12th Ribs
While both are floating ribs, they have subtle differences to distinguish them:
* **11th Rib:** Contains a slight angle and a very shallow costal groove. 
* **12th Rib:** Much shorter, lacks an angle, and the costal groove is entirely absent.

| Feature | [[Typical Ribs]] (3rd-9th) | 11th Rib | 12th Rib |
| :--- | :--- | :--- | :--- |
| **Head Facets** | Two demifacets | Single facet | Single facet |
| **Neck & Tubercle** | Present | Absent | Absent |
| **Costotransverse Joint** | Present | Absent | Absent |
| **Angle** | Prominent | Slight | Absent |
| **Costal Groove** | Deep and well-defined | Shallow | Absent |

#### Clinical Anatomy and Surgical Importance
* **Surgical Landmark:** The 12th rib is of immense surgical importance during posterior approaches to the [[kidney]] (e.g., nephrectomy). 
* **Surgical Pitfall:** The lower border of the [[pleura]] lies between the 12th rib and the [[diaphragm]]. If the 12th rib is congenitally short or absent, the 11th rib might be erroneously mistaken for the 12th. Resecting or operating blindly below the 11th rib in such cases greatly increases the risk of accidentally opening the pleural cavity, leading to a [[pneumothorax]].

> **Mnemonic for Atypical Ribs:**
> *To remember which ribs are atypical, remember:* **"The First Two and the Last Three" (1, 2, and 10, 11, 12)**. 
> *To remember the floating ribs:* **"Floating at Eleven and Twelve, like hands on a clock at midnight."**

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
