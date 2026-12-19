---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 18
---

# Dosimeter

# Dosimetry in Radiology

Radiation protection and safety require the accurate measurement of occupational radiation exposure to ensure the safety of healthcare professionals. A dosimeter is a device used to detect and measure cumulative ionizing radiation exposure. The two primary devices utilized for personnel monitoring are the Thermoluminescent Dosimeter (TLD) and the Pocket Dosimeter. 

## Thermoluminescent Dosimeter (TLD) Badge

The Thermoluminescent Dosimeter (TLD) is the most widely used personnel monitoring device, having largely replaced older film badges due to its reliability and resistance to extreme climatic conditions. Film badges had significant disadvantages, including fading at high temperatures and humidity, sensitivity to light and pressure, and a limited shelf-life. 

### Composition and Structure
The TLD badge relies on the phenomenon of thermoluminescence, where specific crystalline materials store absorbed radiation energy and later release it as light when heated. 
*   **Active Material:** The badge utilizes phosphor crystals, most commonly Lithium Fluoride (LiF), Calcium Sulfate doped with Dysprosium (CaSO4:Dy), Lithium Borate, or Beryllium Oxide (BeO). 
*   **Tissue Equivalence:** Lithium Fluoride is highly effective because its effective atomic number is very close to that of human soft tissue, making it an excellent analog for measuring tissue dose.
*   **Badge Anatomy:** A typical TLD badge consists of a high-impact plastic cassette holding a nickel-plated aluminum card. This card contains three specific CaSO4:Dy-teflon disks (0.8 mm thick and 13.2 mm in diameter) that are mechanically clipped over symmetrical holes. 
*   **Wrapper:** The card is enclosed in a paper wrapper (12 mg/cm2 thickness), which simulates radiation measurement at a depth of 10 mm below the skin surface. An asymmetric V-cut ensures the card can only be inserted in a fixed, correct orientation. 

### TLD Cassette Filters
The cassette holds three distinct filters that align with the three TLD disks, making the device energy-independent and capable of differentiating between types of radiation.

| Disk/Position | Filter Composition | Purpose & Characteristics |
| --- | --- | --- |
| **Disk 1 (D1)** | Copper (Cu) + Aluminum (Al) | • Consists of 1 mm Al and 0.9 mm Cu <br> • The Copper filter is nearer to the TLD disk, while the Aluminum side faces the radiation <br> • Specifically measures **Gamma** radiation. |
| **Disk 2 (D2)** | Perspex (Plastic) | • 1.5 mm thick plastic filter <br> • Specifically measures **Beta** radiation. |
| **Disk 3 (D3)** | Open Window | • Circular open window with no metal or thick plastic filter <br> • Allows for the detection of all incident radiation to calculate the total dose. |

**Mnemonic to remember the TLD Filters:**
*Crazy Girls Play Baseball Outdoors*
*   **C**opper = **G**amma
*   **P**erspex = **B**eta
*   **O**pen = **O**verall (Total dose)

### Mechanism of Action
The function of a TLD involves a specific sequence of physics principles based on the crystal lattice structure:
1.  **Excitation:** When the TLD disk is exposed to ionizing radiation, electrons in the crystal lattice absorb energy and are excited from the valence band to the higher-energy conduction band.
2.  **Trapping:** These electrons immediately fall into "traps" located in the forbidden gap just below the conduction band. They remain trapped in this high-energy state for long periods (typically the 3-month monitoring cycle).
3.  **Heating (Annealing):** The TLD is processed in a TLD Reader. The disk is placed in a heater cup and subjected to a reproducible heating cycle.
4.  **Luminescence:** Thermal energy raises the trapped electrons back to the conduction band, allowing them to return to the ground state. This return is accompanied by the emission of light (luminescence).
5.  **Quantification:** A Photomultiplier Tube (PMT) captures this emitted light and converts it into an electrical signal. The peak intensity of this light (plotted as a glow curve) is directly proportional to the amount of radiation energy absorbed.

### Usage Guidelines and Practical Points
*   **Monitoring Duration:** Badges are typically worn and checked every 3 months. 
*   **Placement:** The TLD badge must be worn at the chest level to represent the whole-body dose equivalent. If a lead apron is worn, the TLD badge must be placed *under* the apron.
*   **Pregnancy:** Pregnant radiation workers must wear an additional secondary badge at the waist level (also under the lead apron) to specifically monitor the fetal dose. A measured dose of 2 mSv at the abdominal surface roughly equates to a 1 mSv fetal dose. 
*   **Extremity Monitoring:** Wrist or ring badges are advised for personnel handling unsealed sources in nuclear medicine, brachytherapy, and interventional radiology.
*   **Control Badge:** Every institution must keep a "control" TLD card stored in a completely radiation-free area. This accounts for natural background radiation, ensuring accurate occupational dose calculations.
*   **Reusability:** TLD disks are highly economical as they can be reused up to 300 times. An annealing cycle (heating to 400 degrees Celsius for 1 hour, then 300 degrees Celsius for 3 hours) releases any residual trapped energy, completely resetting the badge.
*   **Range:** TLDs can cover a vast dose range from 10 mR to 10,000 R with an accuracy of plus or minus 10%. 

## Pocket Dosimeter

While TLDs provide a cumulative record over months, the Pocket Dosimeter is designed to provide immediate, on-the-spot radiation exposure readings. It is particularly valuable for non-routine procedures with high or varying radiation fields, such as cardiac catheterization and interventional fluoroscopy. 

### Structure and Mechanism
*   **Design:** The device resembles a thick pen and houses a miniaturized ionization chamber. Inside the air-filled chamber, a flexible quartz fiber is suspended on a fixed wire frame. 
*   **Charging:** Before use, the dosimeter is plugged into an external charger, which places a strong positive charge on the wire frame. Because like charges repel, the quartz fiber bends away from the frame. This resting "repelled" position represents a reading of zero.
*   **Radiation Exposure:** As X-rays or gamma rays pass through the air chamber, they produce ion pairs. 
*   **Discharge and Reading:** The negative ions in the air neutralize the positive charge on the wire frame, reducing the columbic repulsion. As the charge drops, the quartz fiber moves back toward its original resting place. The user looks through an eyepiece lens to see the shadow of the fiber superimposed on an internal scale (graticule), providing an instant reading in Roentgens (R) or milliRoentgens (mR). 

### Advantages and Limitations
*   **Range:** For standard personnel monitoring, the lowest range (0 to 200 mR) is preferred. 
*   **Digital Variants:** Modern digital pocket dosimeters use solid-state semiconductor diodes instead of quartz fibers. These offer a range of 10 microSieverts to 100 milliSieverts and feature audible alarms that beep proportionally to the dose rate, turning into a continuous tone in high-radiation fields. 
*   **Limitations:** Traditional pocket dosimeters do not provide a permanent record of exposure. They are also highly sensitive to mechanical trauma; dropping the dosimeter can cause a sudden discharge and a false high reading. Their accuracy is roughly plus or minus 10%.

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
