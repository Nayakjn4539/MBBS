---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 160
---

# Blastocyst

### Formation of the Blastocyst

The transformation from a [[morula]] to a blastocyst is a critical milestone in early embryogenesis. This transition typically occurs between the 4th and 5th day after [[fertilization]], when the conceptus is at the 32 to 64 cell stage. 

As the cleaving morula travels through the uterine tube towards the uterine cavity, fluid begins to pass into the morula. This fluid accumulation partially separates the inner mass of cells from the outer layer of cells, resulting in a fluid-filled cystic structure known as the blastocyst.

> [!warning] Diagram Alert
> cross section of a blastocyst showing the outer trophoblast layer, inner cell mass at the embryonic pole, and the fluid-filled blastocoele cavity

### Structural Components

The blastocyst exhibits distinct structural and functional specialization of its blastomeres. It consists of three primary components:

*   **[[Trophoblast]] (Outer Cell Mass):** A flattened outer layer of cells that completely surrounds the cyst. This layer is responsible for providing nutrition to the developing embryo and eventually forms the fetal component of the [[placenta]].
*   **Embryoblast (Inner Cell Mass):** A cluster of cells eccentrically attached to the inner side of the trophoblast. This mass gives rise to the embryo proper.
*   **Blastocoele (Blastocystic Cavity):** The fluid-filled central cavity that forms as uterine fluid infiltrates the morula.

Based on the attachment of the embryoblast, the blastocyst is divided into two poles:
1.  **Embryonic pole (Animal pole):** The side of the blastocyst where the inner cell mass is attached to the trophoblast.
2.  **Abembryonic pole:** The side directly opposite to the embryonic pole.

### Subdivisions of the Trophoblast

Prior to [[implantation]], the trophoblast is anatomically categorized into two distinct regions based on its relationship with the embryoblast:
*   **Polar trophoblast:** The specific portion of the trophoblast making direct contact with the embryoblast (comprising approximately 30 cells).
*   **Mural trophoblast:** The remainder of the trophoblast lining the wall of the blastocoele (comprising approximately 69 cells).

| Feature | Embryoblast | Trophoblast |
| :--- | :--- | :--- |
| **Alternative Name** | Inner cell mass | Outer cell mass |
| **Location** | Eccentrically attached inside the cavity | Peripheral layer forming the cyst wall |
| **Cell Morphology** | Round/polygonal cells | Flattened cells |
| **Primary Fate** | Forms the embryo proper | Forms the placenta and fetal membranes |

### Hatching of the Blastocyst

During its journey through the uterine tube, the cleaving zygote is protected by a glycoprotein shell called the zona pellucida. This shell prevents the premature adhesion of the blastocyst to the walls of the uterine tube. 

*   **Process:** Around the 4th day, the zona pellucida begins to thin out.
*   **Completion:** By the 5th to 6th day, the zona pellucida completely disappears (dissolved by trypsin-like enzymes), a process clinically termed as "hatching".
*   **Significance:** Hatching exposes the trophoblast cells, allowing them to stick to the uterine epithelium, thereby initiating implantation.

### Implantation

Once hatched, the blastocyst undergoes implantation, which is the process of attachment and embedding into the uterine endometrium.

*   **Timing:** Begins on the 6th or 7th day after fertilization.
*   **Orientation:** The blastocyst attaches to the endometrium specifically at its embryonic pole, where the polar trophoblast makes contact with the columnar uterine epithelium.
*   **Type:** Humans undergo **interstitial implantation**, meaning the blastocyst burrows deeply and becomes completely embedded within the substance of the endometrium (which is then termed the [[decidua]]).
*   **Normal Site:** The normal site for implantation is the upper uterine segment (often the posterior wall).

### Timeline of Early Blastocyst Events

| Days Post-Fertilization | Developmental Event |
| :--- | :--- |
| **Day 3** | Formation of the 16-cell morula |
| **Day 4 - 5** | Fluid enters the morula; formation of the blastocyst |
| **Day 5** | Thinning and disappearance of the zona pellucida (Hatching) |
| **Day 6 - 7** | Adhesion of the blastocyst to the uterine endometrium (Start of implantation) |
| **Day 12** | Complete embedding of the blastocyst into the endometrium |

*Data synthesized from.*

### Clinical Pathology: Abnormal Blastocyst Development

**[[Hydatidiform Mole]]** 
This is an abnormal blastocyst where there is excessive proliferation of the trophoblast (the tissue that normally forms the placenta), but little to no embryonic tissue develops. 
*   **Pathogenesis:** Often results from the fertilization of an oocyte lacking a functional nucleus. The paternal chromosomes duplicate to maintain a diploid state, driving uncontrolled trophoblastic growth.
*   **Clinical Presentation:** Secretes abnormally high levels of [[human chorionic gonadotropin]] (hCG) and can develop into benign ([[invasive mole]]) or malignant ([[choriocarcinoma]]) tumors.

**[[Ectopic Pregnancy]]**
If the blastocyst fails to reach the uterine cavity and hatches prematurely, it may implant in abnormal sites. The most common site for an ectopic pregnancy is the ampulla of the uterine tube (tubal implantation).

> **Mnemonic for Blastocyst Components:**
> Remember **"BITE"** to recall the structure of the blastocyst:
> *   **B** - **Blastocoele** (the fluid cavity)
> *   **I** - **Inner cell mass** (forms the embryo)
> *   **T** - **Trophoblast** (forms the placenta)
> *   **E** - **Embryonic pole** (the site of attachment)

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
