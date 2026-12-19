---
status: pending
tags: []
subject: Physiology
topic: Image-Forming Mechanism Of Eye
up: 1415
---

# Presbyopia

Presbyopia is a physiological, age-related optical condition characterized by the progressive and irreversible loss of the eye's ability to focus on near objects due to a failure in the [[accommodation]] mechanism. It is a universal change that generally becomes clinically noticeable between 40 and 45 years of age.

#### Pathophysiology and Mechanism
*   **Normal Accommodation:** In a healthy, young eye, the crystalline lens is highly elastic. To focus on near objects, the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] contracts, which relaxes the tension on the suspensory ligaments (zonules). This allows the lens to bulge (become more convex), thereby increasing its refractive power to bring near objects into sharp focus on the [[retina]].
*   **Aging Changes:** With advancing age, the crystalline lens undergoes progressive structural changes, primarily losing its plasticity and becoming increasingly hard. 
*   **Loss of Accommodation:** Because the lens becomes rigid, it can no longer adequately increase its curvature even when the ciliary muscle contracts perfectly.
*   **Recession of the Near Point:** The [[near point of vision]] (the closest distance at which an object can be brought into clear focus) steadily recedes throughout life. It shifts from approximately 9 cm at age 10 to about 83 cm at age 60.

> [!warning] Diagram Alert
> Diagram showing the normal accommodation of the lens versus the failure of the lens to change shape in a presbyopic eye, including the focal point falling behind the retina for near objects

#### Clinical Features
*   **Difficulty with Near Work:** As the near point of vision recedes beyond the normal reading or working distance (usually around 28 cm), individuals experience difficulty reading ordinary prints, writing, or performing close-up tasks like threading a needle.
*   **Compensatory Behavior:** Patients often compensate initially by holding reading materials further away from their eyes to bring the text within their receded near point.
*   **Asthenopia (Eye Strain):** Prolonged attempts to focus on near objects can lead to visual fatigue and headaches.

#### Treatment and Correction
*   **Convex Lens:** The lost refractive power of the lens is supplemented externally by prescribing convex lenses (plus lenses) for near work.
*   **Bifocal Lenses:** Because the individual still needs their natural (or separately corrected) vision for distant objects, the correction is most often prescribed as bifocal lenses or progressive lenses. This ensures the person does not need to constantly remove their glasses when changing their focus from a near object to a distant one.

**Mnemonic:** 
To remember the correction for Presbyopia, remember the **P**s:
**P**resbyopia = **P**rogressive aging = **P**lus lens (**P**rogressive/bifocal glasses)

#### Comparison of Common Refractive Errors
| Refractive Error | Primary Defect | State of Near Point | Optical Correction |
| :--- | :--- | :--- | :--- |
| **[[Myopia]]** (Nearsightedness) | Eyeball is too long / Refractive power is too high | Normal or closer than normal | Concave lens (Biconcave) |
| **[[Hypermetropia]]** (Farsightedness) | Eyeball is too short / Refractive power is too weak | Receded | Convex lens (Biconvex) |
| **Presbyopia** | Hardening of lens / Loss of accommodation with age | Receded | Convex lens / Bifocal lenses |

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
