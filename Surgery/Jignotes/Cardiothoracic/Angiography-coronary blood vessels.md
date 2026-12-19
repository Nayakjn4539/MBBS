---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 205
---
# Angiography-coronary blood vessels

# Angiography: Coronary Blood Vessels

Coronary angiography is the medical imaging technique used to visualize the inside, or lumen, of blood vessels and organs of the body, with particular interest in the coronary arteries, chambers of the [[heart]], and great vessels. It remains the "Gold Standard" for defining coronary anatomy and diagnosing coronary artery disease (CAD).

### Types of Coronary Angiography

#### 1. Invasive Coronary Angiography (Catheter-based)
This involves the selective injection of radio-opaque contrast medium directly into the coronary arteries via a catheter inserted through a peripheral artery.

*   **Indications:**
    *   **Diagnostic:** To determine the presence, extent, and severity of [[atherosclerosis]] and stenosis in patients with angina or [[Myocardial Infarction)|myocardial infarction]].
    *   **Therapeutic:** Often combined with percutaneous coronary intervention (PCI) such as angioplasty or stenting.
    *   **Pre-operative:** Assessment prior to valvular heart surgery or coronary artery bypass grafting (CABG).

#### 2. CT Coronary Angiography (CTCA)
A non-invasive technique using advanced [[Computed Tomographyscan|computed tomography]] scanners to visualize coronary vessels.
*   **Mechanism:** Uses multiplanar reformatted images and 3D volume rendering.
*   **Utility:** Excellent for ruling out CAD in patients with low-to-intermediate risk. It can visualize both calcified and non-calcified plaques.
*   **Limitation:** Heavy calcification can cause "blooming artifacts," making estimation of stenosis severity difficult.

#### 3. MR Angiography (MRA)
*   **Mechanism:** Uses [[magnetic resonance imaging]] signals. Can be performed with or without contrast (gadolinium).
*   **Utility:** Useful for defining anatomy in [[congenital heart disease]] or aortic abnormalities. It avoids [[Radiation Carcinogenesis#Ionizing Radiation|ionizing radiation]].

---

### Invasive Angiography: The Procedure

**The Seldinger Technique**
This is the fundamental method for gaining vascular access, described originally for peripheral vessels but applied to cardiac catheterization.

> [!warning] Diagram Alert
> step-by-step illustration of the Seldinger technique showing needle insertion, guidewire passage, and catheter placement

1.  **Access Site:** The femoral artery is classically used (retrograde approach). The radial artery is also a common access site (though femoral is detailed in the sources).
2.  **Cannulation:** The vessel is punctured with a needle; a guidewire is passed through the needle; the needle is removed, and a catheter (typically 5 French/1.7 mm) is threaded over the wire.
3.  **Contrast Injection:** Water-soluble iodine dye (e.g., Sodium diatrizoate) is injected.
    *   **Free Flush:** Contrast injected into the aortic root to visualize the main branches/ostia.
    *   **Selective Angiography:** The catheter tip is manipulated into the ostium of a specific coronary artery.
4.  **Imaging:** Fluoroscopic X-ray images are captured dynamically.

### Adjuncts to Angiography
Standard angiography provides a 2D "luminogram" (shadow of the lumen). To assess the *functional* significance or internal structure of a stenosis, adjuncts are used.

| Modality | Mechanism | Clinical Utility |
| :--- | :--- | :--- |
| **Fractional Flow Reserve (FFR)** | A **pressure wire** with a sensor is passed distal to a stenosis. [[Adenosine]] is infused to induce maximal hyperemia. | Calculates the ratio of distal pressure to proximal pressure. **FFR < 0.75** signifies ischemia-causing stenosis warranting intervention. |
| **Intravascular Ultrasound (IVUS)** | A catheter with a miniature ultrasound probe is inserted into the artery. | Provides cross-sectional views of the vessel wall. Helps characterize plaque (calcified vs. soft) and vessel size. |

> [!warning] Diagram Alert
> Comparison of a standard angiogram view vs. an IVUS cross-section of an atheromatous plaque

### Findings and Interpretation

*   **Stenosis:** Narrowing of the vessel lumen.
    *   **Critical Stenosis:** Usually defined as >70% diameter reduction (or >50% for the left main stem).
    *   **Distal Run-off:** The quality of the vessel and flow distal to the blockage. "Spider leg" collaterals or "inverted tree" appearance suggests chronic obstruction with collateralization.
*   **Anatomy:** Identification of the Left Anterior Descending (LAD), Circumflex (LCx), and Right Coronary Artery (RCA).
*   **Thrombus:** Filling defects within the vessel, indicating acute occlusion or clot burden.

### Complications

Although generally safe, it is an invasive procedure with risks.

**Mnemonic: "BAD CRAMP"**
*   **B**leeding/Hematoma at the puncture site.
*   **A**rrythmias.
*   **D**issection of the vessel wall.
*   **C**ontrast-induced [[Diabetic Nephropathy|nephropathy]] (toxic to kidneys).
*   **R**eaction to contrast ([[anaphylaxis]] in ~4%).
*   **A**thero-embolism (causing conditions like Blue Toe Syndrome).
*   **M**yocardial Infarction.
*   **P**seudoaneurysm formation.

### Contrast Media Safety
*   **Types:** Low-osmolality contrast media (LOCM) or iso-osmolar media are safer than older ionic media.
*   **Risk Mitigation:**
    *   Check renal function ([[Routine urine analysis|creatinine]]) prior to procedure.
    *   Hydration status must be optimized.
    *   **Allergy:** Pre-medication with steroids (at least 6 hours prior) for high-risk patients to reduce anaphylactoid reactions.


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
