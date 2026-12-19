---
status: pending
tags: []
subject: Physiology
topic: Image-Forming Mechanism Of Eye
up: 1413
---

# Hypermetropia

### Hypermetropia (Farsightedness)

Hypermetropia, also commonly referred to as hyperopia or farsightedness, is a common refractive error of the eye where the optical image-forming mechanism fails to converge light rays properly on the [[retina]]. 

> [!warning] Diagram Alert
> light rays focusing behind the retina in a short eyeball and correction with a convex lens

#### Pathophysiology and Mechanisms
In a normal eye (emmetropia), parallel light rays from distant objects are brought to a sharp focus exactly on the retina when the [[Uveal Tract#Ciliary Muscle|ciliary muscle]] is completely relaxed. In hypermetropia, the refractive system is misaligned due to two primary anatomical or functional defects:
*   **Decreased Axial Length:** The eyeball is anatomically shorter than normal along its anteroposterior axis.
*   **Weak Refractive Power:** The lens system of the eye (primarily the [[cornea]] and crystalline lens) is too weak to bend incoming light sufficiently.

As a result, parallel rays of light from distant objects are brought to a theoretical focus *behind* the retina, causing the image falling on the retina to be blurred.

#### Compensatory Mechanisms ([[Accommodation]])
To compensate for the weak refractive power or short eyeball, the eye employs its natural focusing mechanism:
*   **Ciliary Muscle Contraction:** The individual relies on sustained accommodation to increase the curvature and refractive power of the crystalline lens.
*   **Distant Vision:** By accommodating, the hypermetropic eye can often bring distant objects into sharp focus on the retina.
*   **Near Vision:** Viewing close objects requires even greater refractive power. Because a portion of the accommodative capacity is already being used just to see distant objects clearly, the eye may lack sufficient residual accommodative reserve to focus near objects, making close work extremely difficult.

#### Clinical Features and Complications
Because of the continuous need for accommodation, patients with uncorrected hypermetropia frequently experience the following symptoms:
*   **Asthenopia (Eye Strain):** The prolonged muscular effort required to keep the ciliary muscle contracted is highly tiring.
*   **Headaches:** Often frontal or brow aches exacerbated by prolonged near work (e.g., reading, threading a needle).
*   **Blurred Vision:** Particularly pronounced when looking at close objects, or when the ciliary muscle eventually fatigues.
*   **[[Strabismus]]:** The sustained accommodation triggers an associated reflex convergence of the visual axes. Over time, this intense and prolonged convergence effort can lead to an inward turning of the eye (convergent strabismus or esotropia).

#### Optical Correction
The primary goal in managing hypermetropia is to artificially increase the refractive power of the eye, allowing the ciliary muscle to relax during distant vision.
*   **Convex Lenses:** The defect is corrected by placing a biconvex lens (a "plus" lens) in front of the eye.
*   **Mechanism of Action:** The convex lens causes parallel light rays to converge *before* they strike the cornea. This aids the natural lens system, effectively shortening the focal distance so that the image is focused exactly on the retina.

#### Summary Table: Hypermetropia 

| Feature | Description |
| :--- | :--- |
| **Primary Defect** | Eyeball is too short or lens system is too weak. |
| **Focal Point** | Behind the retina. |
| **Natural Compensation** | Sustained accommodation (contraction of ciliary muscle). |
| **Major Symptoms** | Difficulty seeing near objects, headaches, eye fatigue. |
| **Potential Complication** | Convergent strabismus (due to over-convergence). |
| **Optical Correction** | Convex lenses (+ power). |

> **Mnemonic:** 
> **H**yper people are **P**ositive and **C**onvex.
> (**H**ypermetropia is corrected with **P**ositive / **C**onvex lenses). 
> *(Contrast with Myopia: **M**y **N**egative **C**ave -> **M**yopia uses **N**egative / **C**oncave lenses).*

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
