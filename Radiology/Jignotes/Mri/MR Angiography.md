---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 58
---

# MR Angiography

# Magnetic Resonance Angiography (MRA)

MRA is an advanced non-invasive magnetic resonance technique utilized for the high-resolution visualization and hemodynamic evaluation of the arterial and venous systems. It exploits the intrinsic movement of protons in flowing blood to generate image contrast against stationary background tissues, allowing for detailed angiographic mapping without the absolute necessity of exogenous contrast media. 

### Primary MRA Techniques and Physical Principles

**1. Time of Flight (TOF) MRA**
Also referred to as *in-flow angiography*, TOF imaging is heavily dependent on flow-related enhancement. As unsaturated (fully magnetized) protons in flowing blood enter the targeted imaging slice, they emit a paradoxically high signal compared to the stationary background tissues which have been saturated by repeated Radiofrequency (RF) pulses.
*   *Strengths:* Excellent for visualizing tortuous vessels with fast-flowing blood, such as the carotid arteries and the Circle of Willis. It does not require intravenous contrast. 
*   *Weaknesses:* Highly susceptible to signal voids caused by complex or turbulent flow, which can artificially mimic stenosis or occlusion.

**2. Phase Contrast (PC) MRA**
This technique relies on velocity-induced phase shifts to distinguish moving blood protons from stationary background tissue. 
*   *Strengths:* Exceptionally sensitive to slow flow in small caliber vessels. It provides the unique capability to determine and quantify both the velocity and the exact direction of blood flow.
*   *Weaknesses:* Generally more time-consuming to acquire compared to TOF imaging.

**3. Contrast-Enhanced MRA (CE-MRA)**
CE-MRA has virtually replaced 3D TOF for most body and peripheral applications. It involves the intravenous bolus administration of a Gadolinium-based chelate, which profoundly shortens the T1 relaxation time of the blood, generating intense intravascular signal.
*   *Strengths:* Rapid 3D data acquisition is timed so that the center of *k-space* (which dictates image contrast) is filled exactly during peak arterial enhancement. It completely overcomes the dephasing and turbulence artifacts seen in TOF, and is highly accurate for assessing regions like the renal and peripheral arteries.

*Mnemonic to remember MRA modalities:* **T-P-C** (The Perfect Circulation)
**T**ime of Flight (In-flow/Speed)
**P**hase Contrast (Velocity/Direction)
**C**ontrast-Enhanced (Gadolinium/Anatomy)

### Advantages and Disadvantages of MRA

| Category | Key Points |
| --- | --- |
| **Advantages** | • Non-invasive and avoids ionizing radiation. <br> • Highly sensitive (95%) and specific (97%) for detecting significant vascular disease. <br> • Safe alternative for patients with severe allergies to iodinated contrast media. <br> • Multi-planar capabilities allow the detection of eccentric stenoses missed on conventional digital subtraction angiography (DSA). |
| **Disadvantages** | • Contraindicated in patients with pacemakers, implantable defibrillators, and certain intracranial clips. <br> • Claustrophobia prevents completion in roughly 10% of patients. <br> • Cannot detect arterial wall calcification. <br> • Metallic artifacts preclude the accurate assessment of in-stent restenosis. |

### Image Post-Processing Strategies

Raw MRA data must be heavily processed by the radiologist to create clinically useful diagnostic images. 

*   **Maximum Intensity Projection (MIP):** This is the most widely used algorithm. It evaluates a 3D dataset by projecting only the pixels with the highest signal intensity along a given ray to form a 2D angiographic image. While favored by clinicians for its angiogram-like appearance, it lacks depth perception and can occasionally obscure non-occlusive thrombi.
*   **Volume Rendering:** Displays voxels as virtual 3D volumes based on specific Hounsfield/signal thresholds. Varying the threshold allows the radiologist to selectively highlight or hide different tissues and vascular beds.
*   **Digital Subtraction:** Subtracts a pre-contrast mask dataset from the arterial-phase post-contrast dataset. This dramatically eliminates background noise and provides superior visualization of smaller vessels.

### Systemic Clinical Applications

| Anatomical System | Primary Indications & Findings |
| --- | --- |
| **Neuroradiology** | • *Aneurysms & AVMs:* Detects berry aneurysms and arteriovenous malformations. Subtraction and volume rendering allow evaluation of the aneurysm neck without overlapping vessels. <br> • *Carotid Disease:* TOF or CE-MRA accurately diagnoses carotid artery stenosis. |
| **Cardiothoracic** | • *Aortic Dissection:* Clearly distinguishes the true lumen from the false lumen, maps the intimal flap, and identifies the entry tear. <br> • *Pulmonary Embolism:* Used primarily when patients have severe iodinated contrast allergies. |
| **Abdominal & Peripheral** | • *Renal Artery Stenosis:* 3D CE-MRA is the investigation of choice, completely replacing diagnostic catheter angiography. <br> • *Peripheral Vascular Disease:* A moving-table CE-MRA technique chases the contrast bolus down the legs, providing a seamless roadmap of the iliac, femoral, and tibial runoff vessels. |

### Common Pitfalls and Artifacts

*   **Overestimation of Stenosis:** Particularly in TOF sequences, turbulent blood flow at the site of a tight stenosis causes rapid spin dephasing. This presents as a complete signal void, leading the radiologist to overestimate the severity of the stenosis or falsely diagnose a total occlusion.
*   **Susceptibility Artifacts:** Surgical clips, orthopedic hardware, or intravascular metallic stents cause profound local magnetic field distortions, resulting in black holes (signal voids) on the image.
*   **Motion Ghosting:** Because image acquisition can take seconds to minutes, involuntary patient movements, such as respiration, cardiac pulsations, or bowel peristalsis, can cause ghosting artifacts and blur crucial vascular margins.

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
