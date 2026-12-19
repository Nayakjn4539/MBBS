---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 242
---

# Brachytherapy

# Brachytherapy: Core Concepts & Clinical Applications

**Brachytherapy** (derived from the Greek *brachys*, meaning short) is a specialized modality of radiation oncology where radioactive sources are placed directly within or in extremely close proximity to the target tumor volume. 

*Principle of Action*: By keeping the distance between the radiation source and the tumor to an absolute minimum, brachytherapy allows for the delivery of a maximum, concentrated radiation dose to the diseased neoplastic tissue. Crucially, the radiation dose falls off extremely rapidly with distance, which effectively spares the adjacent, normal, radiosensitive structures from radiation-induced damage.

## Classification Based on Source Placement (Applicators)

Brachytherapy is broadly categorized into three primary techniques based on how the applicators and radioactive sources are anatomically positioned.

### 1. Interstitial Brachytherapy
*   **Mechanism**: Empty metallic shells, needles, or seeds (applicators) are inserted directly into the parenchymal tissue of the tumor and its immediate margins. The radioactive isotopes are subsequently introduced into these applicators, commonly via an automated process known as **remote afterloading**.
*   **Clinical Applications**: This technique is most frequently utilized for the treatment of **prostate cancer** and **breast tumors**. 
*   **Radiological Appearance**: In permanent prostate seed brachytherapy, multiple tiny radioactive seeds are permanently implanted into the prostate gland; these appear as very dense, radiopaque punctate foci on plain pelvic radiographs and CT scans.

### 2. Intracavitary Brachytherapy
*   **Mechanism**: The radioactive source is safely positioned inside a naturally occurring body cavity that lies immediately adjacent to the tumor.
*   **Characteristics**: The applicators emit radiation with relatively low tissue penetration depth. This effectively treats the mucosal or luminal tumor extent while preventing the radiation from reaching deeper collateral structures.
*   **Clinical Applications**: The hallmark application is the treatment of **gynecological malignancies**, particularly **carcinoma of the cervix** and uterine malignancies.

### 3. Surface / Mould Brachytherapy
*   **Mechanism**: The radiation applicator is fashioned as a mould and placed directly on the external surface of the body, overlying the targeted lesion.
*   **Clinical Applications**: Highly effective for superficial and epithelial malignancies. Common indications include **squamous cell carcinomas of the skin/nail bed**, **penile tumors**, and select **ocular malignancies**.

## Types of Implants: Temporary vs. Permanent

Depending on the half-life of the isotope and the clinical goal, brachytherapy implants are divided into two temporal categories:

1.  **Temporary Implants**: These utilize *long-lived* radioisotopes. The radioactive sources are placed inside the applicators for a specified time (often just a few minutes in High Dose Rate (HDR) brachytherapy) and then completely removed from the patient once the required dose is delivered.
2.  **Permanent Implants**: These rely on *short-lived* radioisotopes. The radioactive seeds are permanently implanted into the organ (like the prostate). Because the isotopes have a short half-life, they lose their radioactivity relatively quickly and safely remain inert in the patient's body for the rest of their life.

## Brachytherapy Radioisotopes

Various radioactive isotopes are selected based on their specific half-lives, emission profiles, and intended tissue targets.

| Isotope | Half-Life | Clinical Notes & Application Type |
|---|---|---|
| **Cobalt-60 (Co-60)** | 5.26 years | <ul><li>Used extensively for both teletherapy and brachytherapy</li></ul> |
| **Cesium-137 (Cs-137)** | 30 years | <ul><li>Commonly used in temporary implants</li></ul> |
| **Iridium-192 (Ir-192)** | 74.2 days | <ul><li>The standard isotope for temporary interstitial and intracavitary implants</li></ul> |
| **Iodine-125 (I-125)** | 60.2 days | <ul><li>Used in permanent implants</li><br><li>Widely used for prostate seed brachytherapy</li></ul> |
| **Palladium-103 (Pd-103)** | 17 days | <ul><li>Used in permanent implants</li><br><li>Alternative option for prostate cancer brachytherapy</li></ul> |
| **Gold-198 (Au-198)** | 2.7 days | <ul><li>Used in permanent implants</li></ul> |
| **Radium-226 (Ra-226)** | 1622 years | <ul><li>Historically the first isotope used for brachytherapy</li><br><li>Now largely obsolete due to significant radiation safety hazards</li></ul> |

*Additional isotopes occasionally utilized include Radon-222, Cesium-131, Tantalum, Yttrium, and Californium*.

## Advantages of Brachytherapy

*   **Maximum Targeted Dose**: Ensures that the highest possible fraction of radiation goes directly to the diseased tissue, overcoming the resistance of some hypoxic tumor cores.
*   **Superior Normal Tissue Sparing**: Poses a significantly lower radiation hazard to the surrounding normal, healthy tissues due to the strict localization of the source.
*   **Minimally Invasive Profile**: Unlike radical surgical resection, brachytherapy can often be delivered percutaneously or through natural body orifices, ensuring faster recovery and fewer procedural morbidities.

## High-Yield Mnemonic

To easily recall the core brachytherapy techniques and their classic indications, remember **P.C.S. - Placement Controls Spread**:
*   **P**rostate = **P**enetrating (*Interstitial*)
*   **C**ervix = **C**avitary (*Intracavitary*)
*   **S**kin/Superficial = **S**urface (*Mould*)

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
