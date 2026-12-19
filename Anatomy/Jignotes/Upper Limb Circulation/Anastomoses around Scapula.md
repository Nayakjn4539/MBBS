---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 346
---

# Anastomoses around Scapula

### Anastomoses Around the Body of the Scapula

The arterial network around the body of the [[scapula]] provides a crucial pathway for collateral circulation between the proximal and distal segments of the upper limb arteries. This extensive anastomosis occurs within three distinct bony depressions: the subscapular fossa, the supraspinous fossa, and the infraspinous fossa. 

The primary purpose of this network is to maintain continuous blood flow to the upper limb if there is a blockage or injury in either the distal part of the subclavian artery or the proximal part of the [[axillary artery]].

> [!warning] Diagram Alert
> arterial anastomoses around the body of the scapula and over the acromion process showing connections between the subclavian and axillary arteries

**Participating Arteries:**
1. **Suprascapular artery**: A direct branch of the [[thyrocervical trunk]].
2. **Deep branch of transverse cervical artery** (also known as the dorsal scapular artery): Arises from the thyrocervical trunk (or sometimes directly from the 3rd part of the subclavian artery).
3. **Circumflex scapular artery**: A major branch of the subscapular artery, which in turn arises from the third part of the axillary artery. 

*Note: These primary arteries also establish minor anastomoses with the posterior [[intercostal arteries]] supplying the thoracic wall*.

| Artery | Origin | Artery Segment |
| :--- | :--- | :--- |
| **Suprascapular artery** | Thyrocervical trunk | 1st part of subclavian artery |
| **Deep branch of transverse cervical artery** | Thyrocervical trunk | 1st part of subclavian artery |
| **Circumflex scapular artery** | Subscapular artery | 3rd part of axillary artery |

### Anastomosis Over the Acromion Process

A second, more superior network occurs over the acromion process of the scapula. This acts as a vital bridge connecting the first part of the subclavian artery with both the second and third parts of the axillary artery.

**Participating Arteries:**
1. **Acromial branch of the thoracoacromial artery**: Arises from the second part of the axillary artery.
2. **Acromial branch of the suprascapular artery**: Arises from the first part of the subclavian artery.
3. **Acromial branch of the posterior circumflex humeral artery**: Arises from the third part of the axillary artery.

| Acromial Branch Origin | Main Artery | Artery Segment |
| :--- | :--- | :--- |
| **Thoracoacromial artery** | Axillary artery | 2nd part |
| **Suprascapular artery** | Subclavian artery | 1st part |
| **Posterior circumflex humeral artery** | Axillary artery | 3rd part |

### Clinical Anatomy and Surgical Applications

*   **Collateral Circulation**: The primary functional significance of the scapular anastomoses is to ensure survival of the upper limb during vascular compromise. If the distal subclavian artery or the proximal axillary artery is ligated or occluded by a thrombus, blood from the 1st part of the subclavian artery bypasses the blockage by flowing through the thyrocervical trunk to the scapular anastomoses, and retrogradely fills the 3rd part of the axillary artery to supply the arm. 
*   **Scapular Flap and Parascapular Flap**: The circumflex scapular artery emerges through the upper triangular space and gives off significant cutaneous branches. The superior (horizontal) branch supplies the skin overlying the spine of the scapula and is the anatomical basis for the surgically raised scapular flap. The lower branch supplies the lateral border of the scapula and forms the basis of the parascapular flap. Both flaps are utilized heavily in reconstructive surgery to replace missing tissue elsewhere in the body.

### Mnemonics for Key Relationships

When learning the relationship of the suprascapular vessels and the suprascapular nerve at the superior transverse scapular ligament (the "bridge" over the suprascapular notch), remember this phrase:

*   **"Army goes over the bridge, Navy goes under the bridge."**
    *   **Army** = suprascapular artery (passes *over* the ligament)
    *   **Navy** = suprascapular nerve (passes *under* the ligament)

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
