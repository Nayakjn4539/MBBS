---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 13
---

# Half Value Layer

# Half Value Layer (HVL)

The Half Value Layer (HVL), also commonly referred to as Half Value Thickness (HVT), is a fundamental concept in radiological physics. It is defined as the exact thickness of a specific absorbing material required to reduce the intensity of an incident radiation beam to exactly one-half (50%) of its original value. 

*   **Indicator of Beam Quality:** HVL is primarily used as an indirect measure of the penetrating power, or *quality*, of a radiation beam.
*   **Measurement Conditions:** True HVL is measured under *narrow beam geometry* conditions. This ensures that scattered photons generated within the attenuator are not counted by the detector, providing an accurate measurement of primary beam attenuation.
*   **Standard Materials:** In diagnostic X-ray, Aluminum (Al) and Copper (Cu) are the standard reference materials used to specify HVL. HVL is always stated alongside the applied peak kilovoltage (kVp) and the inherent/added filtration of the X-ray tube.

## The Mathematical Core of HVL

The calculation of HVL depends heavily on the **linear attenuation coefficient (µ)** of the absorbing material. The linear attenuation coefficient represents the fraction of photons removed from a monochromatic beam per unit thickness. 

The formula connecting these two values is:
**HVL = 0.693 / µ**

*Note:* The constant **0.693** is the natural logarithm of 2 (ln 2), mathematically representing the halving of an exponentially decaying quantity. 

## Exponential Beam Attenuation and Transmission

Radiation attenuation follows an exponential decay curve. This means radiation intensity never truly reaches zero; it simply continues to halve. If an attenuator has a thickness equivalent to *n* number of HVLs, the reduction of the beam intensity follows the relation **(1/2)ⁿ**.

| Number of HVLs (*n*) | Remaining Transmission (%) | Clinical Implications & Explanations |
| --- | --- | --- |
| 0 | 100.0% | Unattenuated primary beam striking the absorber. |
| 1 | 50.0% | Beam intensity is halved once. Standard definition of 1 HVL. |
| 2 | 25.0% | Beam intensity is halved twice (50% of 50%). |
| 3 | 12.5% | <br><ul><li>Shows exponential decay in action.</li><li>Important threshold for calculating required occupational shielding.</li></ul> |
| 4 | 6.25% | Progressive exponential decrease. |
| 5 | 3.12% | Significant attenuation achieved. |
| 6 | 1.56% | Highly attenuated beam, nearly negligible for primary exposure. |

## Tenth Value Layer (TVL) vs. HVL

While HVL describes the thickness needed to reduce radiation by 50%, the **Tenth Value Layer (TVL)** is the thickness of a material required to attenuate an X-ray beam by 90%, leaving only 10% of the original intensity. 

*   **Primary Application:** TVL is extensively used in the calculation of room barriers and shielding (such as determining the required thickness of lead, brick, or concrete walls for X-ray rooms).
*   **Conversion Formula:** **TVL = 3.32 × HVL**.

**Mnemonic to remember the conversion:** 
> **T**o **V**anquish **L**eakage (TVL), you need **3.32 H**eavy **V**ault **L**ayers (HVL). 

## Typical HVL Values Across Modalities

Different imaging modalities utilize different beam energies, drastically altering their respective HVLs.

1.  **General Diagnostic Radiology:** 
    *   For the diagnostic energy range, the HVL for human soft tissue is typically **2.5 to 3.0 cm**.
2.  **Mammography:** 
    *   Because mammography requires very low-energy (soft) X-rays to maximize soft-tissue contrast, its HVL is extremely thin. It is typically **0.3 to 0.4 mm of Aluminum (Al)**. 
    *   This value increases as the kVp is increased, and is also influenced by the thickness of the compression paddle used during the exam.
3.  **Diagnostic Ultrasound:** 
    *   Though non-ionizing, acoustic energy also undergoes attenuation governed by HVL. In soft tissue, ultrasound attenuation varies linearly with frequency. For a 1 MHz ultrasound wave, the HVL in soft tissue is exactly **3 cm**.

## The "Beam Hardening" Effect and HVL

An essential clinical caveat regarding HVL stems from the fact that diagnostic X-ray beams are *polychromatic* (they consist of a wide spectrum of different photon energies rather than a single energy level).

*   **Preferential Absorption:** As the polychromatic beam traverses the first HVL of an absorber, the lower-energy (soft) photons are preferentially absorbed.
*   **Hardening:** The surviving beam now consists of a higher average energy, meaning it is more penetrating. This phenomenon is known as **beam hardening**.
*   **The Second HVL:** Because the beam becomes "harder" after passing through the first layer, the *second* HVL (the thickness of material required to halve the *remaining* 50% of the beam) will always be numerically **greater** than the first HVL.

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
