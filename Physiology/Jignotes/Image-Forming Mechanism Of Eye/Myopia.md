---
status: pending
tags: []
subject: Physiology
topic: Image-Forming Mechanism Of Eye
up: 1412
---

# Myopia

### Myopia (Nearsightedness)

Myopia is a common refractive error of the eye in which parallel light rays from a distant object are brought to a focus *in front of* the [[retina]] when the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] is completely relaxed. Because the focal point falls short of the retina, distant objects appear blurred, whereas near objects can be seen clearly. 

#### Pathophysiology and Causes
In a normal (emmetropic) eye, the refractive power of the [[cornea]] and [[lens]] perfectly matches the anteroposterior length of the eyeball. In myopia, there is a mismatch, typically due to one of two primary reasons:

1. **Axial Myopia:** The anteroposterior length of the eyeball is abnormally long. This is the most common cause.
2. **Refractive Myopia (or Curvature Myopia):** The refractive power of the cornea or the crystalline lens is too strong (excessive curvature), causing light to bend too sharply. 

Even with the complete relaxation of the ciliary muscle (which normally flattens the lens to reduce refractive power for distant vision), the refractive power remains too great, and the image converges before reaching the photoreceptors of the retina. 

> [!warning] Diagram Alert
> ray diagram showing parallel light rays entering a myopic eye and intersecting in front of the retina followed by a second diagram showing correction with a biconcave lens shifting the focal point onto the retina

#### Clinical Presentation
* **Distant Vision:** Significantly blurred. The patient often squints to create a pinhole effect, which temporarily increases the depth of focus.
* **Near Vision:** Generally normal and clear. Since light rays from near objects are naturally diverging when they hit the cornea, the excessive refractive power of the myopic eye is able to bring them to a perfect focus on the retina. 
* **Near Point:** The [[near point of vision]] is often closer to the eye than in a normal individual.

#### Optical Correction
To correct myopia, the excessive converging power of the eye must be neutralized. 

* **Type of Lens Used:** Biconcave lens (also known as a diverging lens or "minus" lens).
* **Mechanism of Correction:** Placing a biconcave lens in front of the eye causes the incoming parallel light rays to diverge slightly before they strike the cornea. This added divergence compensates for the excessive converging power of the myopic eye, effectively pushing the focal point further back until it falls exactly on the retina.

#### Summary of Myopic Features

| Feature | Characteristic in Myopia |
| :--- | :--- |
| **Primary Optical Defect** | Light rays focus *in front of* the retina |
| **Axial Length** | Eyeball is typically too long |
| **Refractive Power** | Too strong relative to axial length |
| **Distant Vision** | Blurred |
| **Near Vision** | Clear |
| **Corrective Lens** | Biconcave lens (Minus lens) |

**Mnemonic for Myopia Correction:**
> ***"MY Cave is Near"***
> **MY**opia requires a bi**CAVE** (biconcave) lens, and the person is **NEAR**sighted.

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
