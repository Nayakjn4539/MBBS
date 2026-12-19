---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 3
---
# X-ray Tube
# X-Ray Fundamentals and Production
X-rays are produced when fast-moving electrons are abruptly stopped by impact on a metal target. During this interaction, the kinetic energy of the electrons is converted overwhelmingly into heat (99%), with only a tiny fraction (1%) becoming X-ray photons. 
# Components of the X-Ray Tube
## 1. Glass Envelope (Tube Insert)
The envelope provides a protected, vacuum-sealed environment for the X-ray tube's internal components. 
*   **Material**: Traditionally made of borosilicate glass (Pyrex) because it acts as an electrical insulator and can withstand extreme temperatures. Modern tubes often use a ceramic envelope because it is highly durable, or a metal-glass (metaceramic) design.
*   **Vacuum**: Maintained at less than 10⁻⁵ mm Hg. This high vacuum prevents electrons from colliding with gas molecules (which would reduce their kinetic energy), prevents electrode oxidation, and provides electrical insulation.
*   **Target Window**: A thinned section of the envelope that allows X-rays to exit the tube. Metal envelopes utilize a low-attenuation beryllium window (Z = 4) to allow for optimal X-ray transmission. This window also acts as an inherent filter.
## 2. Cathode
The cathode is the negatively charged electrode responsible for producing the electron beam. It primarily consists of a filament and a focusing cup.
*   **Filament**: An electric current heats the filament to approximately 2200°C, causing the surface to release free electrons in a process known as **thermionic emission**. 
    *   *Material*: Made of tungsten wire because of its high melting point, good ductility, low vapor pressure, and low work function (4.5 eV). 
    *   *Enhancement*: A trace of thorium is added to the tungsten to increase emission efficiency and prolong the filament's lifespan.
    *   *Dual Filaments*: Most diagnostic tubes feature two filaments of different lengths to provide small and large focal spots, depending on the required image resolution.
*   **Focusing Cup**: Made of nickel, this cup surrounds the filament and uses a negative electric field to compress and direct the electron beam toward a specific focal spot on the anode. 
    *   *Unbiased Cup*: Maintained at the same electrical potential as the filament.
    *   *Biased Cup*: Maintained at a more negative voltage (e.g., -100 V) relative to the filament, creating a tighter electric field and yielding a smaller focal spot width.
## 3. Anode
The anode is the positively charged electrode containing the target material that stops the electrons. The immense velocity of electrons slamming into the anode generates X-rays.
### Target Material Properties
An ideal target material must possess specific physical properties to survive the intense heat and bombardment. 
*Mnemonic to remember ideal anode properties*: **H**ot **H**eavies **H**andle **L**ow **E**vaporation
*   **H**igh melting point (to withstand extreme temperature).
*   **H**igh atomic number (Z) (to increase the efficiency of X-ray production).
*   **H**igh thermal conductivity (to dissipate heat quickly).
*   **L**ow vapor pressure (to prevent evaporation of the target material into the vacuum).
*   **E**asily machined (to create a smooth target surface).

| Target Material     | Atomic No. (Z) | Usage & Key Properties                                                                                                                                                                             |
| ------------------- | -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Tungsten (W)**    | 74             | • Most commonly used target material.<br>• Extremely high melting point (3387°C).<br>• Often alloyed with 10% Rhenium to make it tougher and reduce surface pitting (crazing) from thermal stress. |
| **Molybdenum (Mo)** | 42             | • Used as a target in mammography X-ray tubes to produce characteristic X-rays ideal for soft tissue contrast.                                                                                     |
| **Rhodium (Rh)**    | 45             | • Also used in mammography, particularly for thicker, denser breasts.                                                                                                                              |
| **Copper (Cu)**     | 29             | • Tungsten targets are embedded in a thick copper block.<br>• Tungsten has low thermal conductivity (174 Wm⁻¹K⁻¹), so copper (400 Wm⁻¹K⁻¹) acts as a rapid heat sink.                              |

### Types of Anodes
#### Stationary Anode
*   **Design**: A small square or rectangular tungsten plate (2-3 mm thick) embedded in a copper block.
*   **Limitations**: The small target area severely limits heat dissipation and maximum X-ray output.
*   **Applications**: Used in scenarios requiring lower output or portability, such as dental radiography (intraoral and orthopantomography) and mobile/portable X-ray units.
#### Rotating Anode
*   **Design**: Invented in 1933, this design features a large saucer-shaped disk (75–200 mm diameter) with beveled edges. 
*   **Mechanism**: The disk rotates so that electrons continuously bombard a constantly changing area (a track), spreading heat over a significantly larger surface area. This increases the heat loading capacity by a factor of nearly 100.
*   **Stem**: The disk is mounted on a molybdenum stem attached to a rotor. Molybdenum is a poor heat conductor, which prevents heat from flowing into and damaging the rotor bearings.
*   **Speed**: Driven by an induction motor, low-speed rotors turn at about 3000 rpm (single-phase), while high-speed rotors reach 9000 rpm (three-phase), spreading heat even more effectively.
*   **Applications**: Used in the vast majority of standard radiographic and high-output systems, including CT and fluoroscopy.

# Core Radiographic Principles
## Line Focus Principle
To achieve sharp images, the focal spot acting as the X-ray point source must be as small as possible. However, to dissipate heat effectively, the area bombarded by electrons must be large. 
*   **Mechanism**: The target is mounted at a steep angle (the anode angle) relative to the electron beam. The electrons strike a large *actual focal area*, but the X-rays projected downward appear to originate from a much smaller *effective focal area*.
*   **Formula**: Effective focal length = Actual focal length × sin(θ) (where θ is the anode angle).
![line focus principle](https://prod-images-static.radiopaedia.org/images/71717833/389b5a3ced9982ad4eb853048cf273b757edaaf1e7dd464b8814502009b7e821_big_gallery.jpeg)
## Anode Angle
The anode angle is the angle of the target surface relative to the central ray. 
*   **Trade-off**: A small anode angle provides a smaller effective focal spot (better spatial resolution) but severely limits the usable X-ray field size. A larger angle provides a wider field of view but a larger effective focal spot.
*   **Standard Values**: Modern general radiography tubes use anode angles of 10°–13°.
## Heel Effect
The intensity of the X-ray beam is markedly reduced on the anode side of the field. 
*   **Cause**: Photons emitted toward the anode side must traverse a greater thickness of the target material than those directed toward the cathode side, leading to self-absorption.
*   **Clinical Application**: To compensate for this, the cathode side of the tube (higher intensity) should be positioned over the thickest anatomical parts of the patient, and the anode side over the thinner parts. In mammography, the cathode is always positioned toward the thicker chest wall.
*   **Mitigation**: The heel effect becomes less prominent at larger Focus-to-Film Distances (FFD) because the image receptor subtends a narrower beam angle.
## Space Charge Effect
*   **Mechanism**: When the applied tube voltage is very low (< 40 kVp), electrons boiled off the filament form a lingering cloud (space charge) that repels subsequent electrons back into the filament. In this "space charge limited region", tube current is strictly limited and heavily dependent on the applied kV.
*   **Emission Limited Region**: Above 40 kVp, the space charge effect is overcome. The tube current (mA) is driven primarily by the filament heating current rather than the kV.
## Off-Focus Radiation
*   **Mechanism**: High-speed electrons may scatter and strike areas of the anode outside the dedicated focal spot. 
*   **Consequence**: This generates low-intensity X-rays across the face of the anode, which increases patient exposure, geometric blurring, and background fog on the image.
*   **Mitigation**: Can be reduced by placing small lead collimators very close to the X-ray tube port, or by using grounded anode X-ray tubes where the metal envelope attracts scattered electrons.
# Tube Housing and Cooling
## Tube Housing
*   **Protection & Shielding**: The glass or metal insert is housed inside a heavy steel casing lined with lead to absorb scatter and prevent radiation from leaking in undesired directions.
*   **Insulation & Oil Bath**: The space between the insert and the housing is filled with mineral oil. This oil acts as an exceptional electrical insulator and a primary medium for thermal cooling. 
## Cooling Mechanisms
*   **Convection**: Heat from the target transfers to the oil via radiation, and convection currents in the oil carry the heat to the metal housing to be expelled into the atmosphere.
*   **Expansion Bellows**: As the oil heats up, it expands. Expansion bellows accommodate this change in volume. If the oil overheats dangerously, the expanding bellows will trip a micro-switch, automatically disabling the tube to prevent catastrophic failure.
# Specialized and Historical X-Ray Tubes
## Grid-Controlled X-Ray Tubes
*   In a grid-controlled tube, the focusing cup acts as a third electrode (a grid). 
*   By applying a sufficiently large negative voltage to the focusing cup relative to the filament, the electron stream can be completely pinched off, turning the tube current on and off virtually instantaneously. 
*   **Application**: Highly useful for procedures requiring rapid, short exposure switching, such as pulsed fluoroscopy and cini-angiography.
## Historical Progression
*   **Gas Tube**: The earliest X-ray tubes used by Roentgen. They were not fully evacuated and relied on the ionization of residual air to produce electrons. They were notoriously unstable and prone to vaporizing the target material, rendering them obsolete.
*   **Coolidge Tube (1913)**: Invented by William D. Coolidge, this tube introduced the "hot cathode" (thermionic emission) inside a complete vacuum. This allowed for the independent control of tube voltage (kV) and current (mA), forming the fundamental basis of every modern X-ray tube.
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
