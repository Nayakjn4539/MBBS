---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 521
---

# Atrioventricular Valves

### Atrioventricular (AV) Valves

The atrioventricular valves are vital anatomical structures located between the atria and the ventricles of the heart. Their primary function is to maintain a unidirectional flow of blood by preventing retrograde flow (regurgitation) from the ventricles back into the atria during ventricular contraction (systole).

> [!warning] Diagram Alert
> Cross-section of the heart showing the internal chambers, the tricuspid and mitral valves, their cusps, chordae tendineae, and papillary muscles

#### General Structure and Components
The AV valve complex is a highly coordinated apparatus consisting of several integrated structures:
*   **Fibrous Rings (Annuli):** These dense collagenous rings form the fibrous skeleton of the heart, arranged roughly in a figure-of-8. They surround the AV orifices, providing a sturdy attachment base for the valve leaflets and keeping the cardiac valves structurally competent.
*   **Cusps (Leaflets):** Thin, strong folds of endocardium enclosing a core of connective tissue. They attach at their bases to the fibrous rings, and their free margins project into the ventricular cavity.
*   **Chordae tendineae:** Strong, parachute-like fibrous strings that connect the free margins and ventricular surfaces of the valve cusps to the apices of the papillary muscles. 
*   **Papillary muscles:** Conical muscular projections arising from the inner walls of the ventricles. They contract at the onset of ventricular systole to tighten the chordae tendineae, preventing the valve cusps from everting (prolapsing) into the atria under the immense high pressure of ventricular contraction.

#### Comparison of Atrioventricular Valves

| Feature | Tricuspid valve (Right AV Valve) | Mitral valve / Bicuspid (Left AV Valve) |
| :--- | :--- | :--- |
| **Location** | Between the right atrium and right ventricle | Between the left atrium and left ventricle |
| **Orifice Size** | Larger (admits the tips of three fingers) | Smaller (admits the tips of two fingers) |
| **Number of Cusps** | Three (3) | Two (2) |
| **Names of Cusps** | Anterior (anterosuperior), Posterior (inferior), Septal | Anterior (aortic), Posterior (mural) |
| **Papillary Muscles**| Anterior, Posterior, and Septal | Anterior (superoposterior) and Posterior (inferoseptal) |

#### Detailed Anatomy of the AV Valves

**1. Tricuspid Valve**
*   Guards the right atrioventricular orifice.
*   **Cusps:**
    *   *Anterior (anterosuperior) cusp:* The largest of the three.
    *   *Posterior (inferior) cusp:* Lies along the inferior margin.
    *   *Septal cusp:* Attached to the interventricular septum.
*   **Chordae Tendineae & Papillary Muscles:** The chordae tendineae from each papillary muscle typically attach to the adjacent halves of two different cusps. The anterior papillary muscle is the largest, the posterior is smaller, and the septal papillary muscles consist of multiple small elevations.

**2. Mitral (Bicuspid) Valve**
*   Guards the left atrioventricular orifice. It is notably thicker and stronger than the tricuspid valve, adapting to the significantly higher systemic pressures generated within the left ventricle.
*   **Cusps:**
    *   *Anterior (aortic) cusp:* The larger cusp, positioned strategically between the mitral and aortic orifices.
    *   *Posterior (mural) cusp:* The smaller, scalloped cusp.
*   **Chordae Tendineae & Papillary Muscles:** The chordae tendineae attach tightly to two large papillary muscles (anterior and posterior) in the left ventricle. True mitral valve chordae are anatomically subdivided into inter-leaflet (commissural) chordae, rough zone chordae, and basal chordae. 

#### Functional & Clinical Anatomy
*   **First Heart Sound (S1):** The characteristic "lub" sound heard during clinical auscultation is produced by the closure of the atrioventricular valves at the very beginning of ventricular systole.
*   **Valvular Stenosis:** A pathological narrowing of the valve orifice (e.g., mitral stenosis), usually resulting from the abnormal fusion of the cusps. In severe mitral stenosis, the left atrium enlarges significantly and can compress the adjacent esophagus, causing difficulty in swallowing (dysphagia).
*   **Valvular Incompetence (Regurgitation):** Dilatation of the valve orifice or pathological stiffening of the cusps leads to imperfect closure. This allows a backward flow of blood into the atrium during ventricular contraction, decreasing cardiac efficiency.

#### Mnemonic
To easily remember which atrioventricular valve belongs on which side of the heart, use this simple mnemonic:
*   **LAB RAT**
    *   **L**eft **A**trium = **B**icuspid valve
    *   **R**ight **A**trium = **T**ricuspid valve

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
