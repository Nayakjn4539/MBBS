---
status: pending
tags: []
subject: Ophthalmology
topic: Surgical Equipments
up: 292
---

# Bowman’s Discission Needle

### **Introduction**
**Bowman’s Discission Needle** is a fine, knife-needle surgical instrument primarily used in ophthalmic surgeries involving the lens capsule. While its primary use in congenital cataract surgery has become largely obsolete due to modern techniques, it holds historical significance and is occasionally relevant for specific membranous opacities.

> [!warning] Diagram Alert
> A diagram showing a slender instrument with a small, flat, spear-shaped cutting tip (lanceolate) on a handle, distinct from a wire probe.

### **Uses and Indications**

The instrument is designed for **Discission** (cutting or rupturing) of intraocular structures.

**1. Management of Congenital Cataract (Historical)**
*   **Procedure:** **Needling** or **Discission**.
*   **Mechanism:** The needle was introduced into the Anterior Chamber to rupture the anterior capsule of the lens. This allowed the aqueous humour to come into contact with the lens matter, causing it to absorb.
*   **Current Status:** This procedure is now considered **obsolete** because of high rates of complications and the development of better techniques.
*   **Modern Replacement:** Childhood cataracts are now managed via Extracapsular Cataract Extraction (ECCE) techniques involving **anterior capsulorrhexis** followed by **lens aspiration** or **lensectomy** using automated vitrectors.

**2. Management of After-Cataract (Secondary Cataract)**
*   **Condition:** Opacification of the posterior capsule following cataract surgery (Posterior Capsule Opacification - PCO).
*   **Procedure:** Surgical **Capsulotomy** or **Membranectomy**.
*   **Use:** If the after-cataract forms a dense membrane or if Nd:YAG Laser is unavailable/failed, a surgical discission is performed using a cystitome or a knife-needle (like Bowman's or Zeigler's knife) to cut the opaque membrane and restore the visual axis.

### **Clinical Implications**

*   **Complications of Discission/Needling:** The use of needle-knives for discission carried risks that led to its obsolescence for primary cataracts:
    *   **Secondary Glaucoma:** Due to rapid swelling of lens matter or inflammation.
    *   **Iridocyclitis:** Inflammation of the iris and ciliary body.
    *   **Multiple Surgeries:** Often required multiple sittings to achieve clear vision.

### **Important Distinction**

Students often confuse **Bowman’s Needle** with **Bowman’s Probes**. These are distinct instruments used for entirely different anatomical systems.

| Feature | Bowman’s Discission Needle | Bowman’s Lacrimal Probe |
| :--- | :--- | :--- |
| **Type** | Cutting Instrument (Knife-needle) | Blunt Wire Probe |
| **Site** | [[Lens]] / Anterior Chamber | [[Ophthalmology/Jignotes/Anatomy And Physiology/Lacrimal Apparatus\|Lacrimal Apparatus]] (Punctum/Canaliculus/NLD) |
| **Use** | Cutting capsule/membranes (Discission) | Probing the Nasolacrimal Duct for congenital blockage, |
| **Image** | Sharp, lanceolate tip | Blunt rounded ends, varying thickness (Size 0-8) |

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
