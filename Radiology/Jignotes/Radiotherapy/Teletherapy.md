---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 240
---

# Teletherapy

# Teletherapy (External Beam Radiotherapy)

Teletherapy, commonly referred to as External Beam Radiotherapy (EBRT), is the most frequently utilized mode of radiotherapy in clinical practice. The defining characteristic of this treatment is that the radiation source is located at a distance from the patient's body, delivering generated energy particles directly to the target tissue. 

## Equipment and Radiation Sources

Teletherapy is delivered via two primary types of machines, depending on how the radiation is generated:

### 1. Radioisotope Machines
These machines utilize the natural decay of radioactive isotopes to emit high-energy gamma rays. 
*   **Cobalt-60 (Co-60):** This is the most common radioisotope historically used in EBRT. It emits highly penetrating gamma rays. *Note for students:* The naturally occurring, non-radioactive form is Cobalt-59, which is converted to Co-60.
*   **Cesium-137 (Cs-137):** Another radioactive isotope utilized for teletherapy setups.
*   **Drawbacks:** A major limitation of radioisotope machines like the Cobalt-60 is that manual handling exposes department staff to radiation risks. Additionally, these machines do not allow for easy beam intensity modulation.

### 2. Linear Accelerators (LINAC)
LINACs are currently the best and most preferred source for teletherapy.
*   **Mechanism:** They function as modified, heavy-duty X-ray tubes. Electrons from a source are highly accelerated to hit a target, generating precise, high-energy X-rays (photons) or electron beams.
*   **Advantages:** Unlike Cobalt-60 machines, LINACs do not use inherently radioactive elements, making them perfectly safe for staff when powered off. They also allow for very easy and precise modulation of the radiation beam intensity.
*   **Alternative Particles:** Advanced teletherapy can also utilize neutrons and protons to target tumors.

## Types of External Beam Therapy

Teletherapy can be classified based on the voltage and beam intensity applied:
1.  **Orthovoltage Therapy (Deep X-ray therapy):** Operates between 200 and 400 kV.
2.  **Supervoltage Therapy**.
3.  **Megavoltage Therapy:** Operates at much higher energies, between 2 and 8 million volts (MeV).

### Why Megavoltage is Preferred Over Orthovoltage
Megavoltage therapy has largely replaced orthovoltage therapy due to several critical dosimetric advantages. 

*Easy to remember Mnemonic:* **S P A C E**
*   **S**kin-sparing effect: In orthovoltage, the maximum dose is received by the skin surface, causing severe burns. In megavoltage, the maximum dose is delivered at a distance beneath the skin, effectively sparing the superficial layers.
*   **P**enetration: Megavoltage offers significantly greater penetration of the radiation beam, successfully reaching deep-seated tumors.
*   **A**bsorption: It provides better differential absorption in tissues, ensuring a greater concentration of energy directly within the target volume.
*   **C**ollimation: It allows for improved beam collimation, resulting in sharper focus on the tumor.
*   **E**xtremely low scatter: Scatter radiation is kept to a minimum, preserving surrounding healthy tissues.

## Beam Energy and Clinical Applications

The choice between using X-rays (photons) and Electron beams, as well as selecting the exact energy level (MeV), is dictated by the depth and type of the tumor. 

| Beam Type & Energy | Characteristics & Penetration | Common Clinical Applications |
| --- | --- | --- |
| **X-ray / Photon (4 to 6 MeV)** <br> *(or Cobalt-60 Gamma)* | Highly penetrating <br> Target depth: 7 to 8 cm | <ul><li>Tumors of the head and neck</li></ul> |
| **X-ray / Photon (15 to 25 MeV)** | Deeply penetrating <br> Target depth: 12 to 15 cm | <ul><li>Prostate cancer</li><li>Carcinoma of the uterine cervix</li></ul> |
| **Electron (6 MeV)** | Superficial energy deposition <br> Poorer skin-sparing effect | <ul><li>Skin cancers</li><li>Cancers of the lip</li></ul> |
| **Electron (6 to 9 MeV)** | Shallow penetration | <ul><li>Cervical lymph nodes overlying the spinal cord</li></ul> |
| **Electron (9 to 12 MeV)** | Moderate superficial penetration | <ul><li>Cancers of the buccal mucosa</li></ul> |
| **Electron (15 to 18 MeV)** | Deeper superficial penetration | <ul><li>Cancers of the tonsillar area</li><li>Parotid gland cancers</li></ul> |

## Primary Disadvantage of Teletherapy

While highly effective, the fundamental drawback of EBRT is that normal, healthy tissues lying in the exact path of the radiation beam are inevitably exposed to ionizing radiation. This necessitates meticulous planning and the use of multi-directional beams to minimize the dose absorbed by surrounding healthy organs.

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
