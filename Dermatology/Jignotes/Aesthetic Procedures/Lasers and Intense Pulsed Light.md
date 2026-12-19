---
status: pending
tags: []
subject: Dermatology
topic: Aesthetic Procedures
up: 323
---

# Lasers and Intense Pulsed Light

### Principles of Lasers

**Laser** is an acronym for **L**ight **A**mplification by **S**timulated **E**mission of **R**adiation. Compared with other light sources, laser light possesses three distinct physical characteristics:
*   **Monochromatic:** Emits a single, specific wavelength of light.
*   **Collimated:** The light beam is parallel and nondivergent.
*   **Coherent:** The light waves travel in phase, with all peaks and troughs perfectly aligned.

*Mnemonic to remember laser properties:* **MCC** (**M**onochromatic, **C**ollimated, **C**oherent).

**Key Metrics**:
*   **Energy:** Measured in Joules (J).
*   **Fluence:** Energy delivered per unit area (J/cm²).
*   **Power:** Rate of energy delivery, measured in Watts (1 Watt = 1 J/sec).

### Mechanism of Action: Selective Photothermolysis

The foundational concept of cutaneous laser surgery is **selective photothermolysis**. The goal is to deliver a specific wavelength that is preferentially absorbed by a target structure (**chromophore**) to induce heat buildup and localized destruction, with minimal or no collateral damage to surrounding tissues.

*   **Major Cutaneous Chromophores:** Water, [[hemoglobin]], and [[melanin]].
*   **Thermal relaxation time (TRT):** The time required for the heated target tissue to dissipate half of its absorbed heat. It is directly related to the size and shape of the target.
*   **Pulse Duration Rule:** To achieve selective destruction, the laser pulse duration must be *equal to or less than* the TRT of the target tissue. For example, large structures like hair follicles require longer pulse widths, while small structures like melanosomes require extremely short (nanosecond) pulse durations.
*   **Spot Size (Beam Diameter):** A larger spot size produces less scatter of photons outside the effective beam, resulting in deeper penetration and higher fluences at a given depth.

> [!warning] Diagram Alert
> selective photothermolysis graph showing absorption spectra of melanin, hemoglobin, and water against laser wavelengths

### Epidermal Protection and Cooling Methods

To prevent inadvertent epidermal injury from heat transfer or superficial melanin absorption, selective cooling is critical.
*   **Dynamic cooling devices:** Utilize a cryogen spray immediately before and after the laser exposure.
*   **Contact cooling:** Uses a chilled sapphire tip applied directly to the skin, which is highly effective for parallel cooling.
*   **Forced cooled air:** Provides continuous cooling and helps reduce procedure-associated pain.

### Intense Pulsed Light (IPL)

While often grouped with lasers, **Intense Pulsed Light (IPL)** is technically not a laser. 
*   **Characteristics:** Uses a flashlamp to emit a noncoherent, broad spectrum of light (400–1200 nm). 
*   **Filtration:** Employs cut-off filters to eliminate lower wavelengths (typically light >560 nm is used).
*   **Clinical Advantage:** Because of its broad spectrum, it can simultaneously target multiple chromophores (both vascular and pigmentary), making it highly effective for treating photodamaged skin, facial telangiectasia, and [[rosacea]]. It also features a large beam size, allowing rapid treatment of large areas.

### Clinical Applications and Modalities

#### 1. Vascular Lesions
Target chromophore: **Hemoglobin**.
*   **Pulsed dye laser (PDL):** Emits at 585–595 nm. Originally utilized 500 µs pulse durations resulting in post-treatment [[Hemorrhagic Disorders|purpura]] lasting up to 2 weeks. Highly effective for port wine stains, ulcerated hemangiomas, and superficial hemangiomas. 
*   **Other vascular lasers:** Argon laser (488–514 nm), KTP laser (532 nm), and long-pulsed Nd:YAG laser (1064 nm).

#### 2. Pigmented Lesions and Tattoos
Target chromophore: **Melanosomes** or **tattoo ink**.
*   **Mechanism:** Uses **Q-switched lasers** which deliver massive amounts of energy over extremely short periods (nanoseconds or picoseconds). This creates a photoacoustic shock wave that shatters pigment or ink particles into smaller fragments to be cleared by the immune system.
*   **Types:**
    *   **QS Nd:YAG laser** (532 nm and 1064 nm): 1064 nm penetrates deeply and is safest for darker skin types.
    *   **QS ruby laser** (694 nm).
    *   **QS alexandrite laser** (755 nm).

#### 3. Hair Removal
Target chromophore: **Melanin** within the hair follicle.
*   **Mechanism:** Generates sufficient heat to damage the bulbar stem cells. Requires longer pulse durations due to the large target size.
*   **Devices:** Long-pulsed ruby, alexandrite, diode, Nd:YAG, and IPL.
*   **Skin Type Considerations:** Best results are seen in patients with dark hair and light skin. For darker skin types, the **long-pulsed Nd:YAG laser** (1064 nm) is preferred because its longer wavelength penetrates deeper and is less absorbed by superficial epidermal melanin, reducing burn risks.

#### 4. Ablative Resurfacing
Target chromophore: **Water**.
*   **Mechanism:** Vaporizes tissue layer by layer to treat severe photoaging, wrinkles, and scars. 
*   **Devices:** **Carbon dioxide laser** (10,600 nm) and **Erbium:YAG laser** (2940 nm).
*   **Prophylaxis:** Antiviral prophylaxis (against [[herpes simplex virus]]) is routinely prescribed, even in patients with no history of infection. 

### Summary Table of Common Lasers

| Laser Type | Wavelength (nm) | Target Chromophore / Indication |
| :--- | :--- | :--- |
| **Argon laser** | 488–514 | Vascular lesions |
| **KTP laser** | 532 | Vascular and superficial pigmented lesions |
| **Pulsed dye laser** | 585–600 | Vascular lesions (e.g., port wine stains) |
| **Ruby laser** (QS or long-pulsed) | 694 | Pigmented lesions, tattoos, hair removal |
| **Alexandrite laser** | 755 | Pigmented lesions, tattoos, hair removal |
| **Diode laser** | 800 | Hair removal |
| **Nd:YAG laser** | 1064 | Deep vascular lesions, tattoos, hair removal (dark skin) |
| **Erbium:YAG laser** | 2940 | Ablative skin resurfacing |
| **Carbon dioxide laser** | 10,600 | Ablative skin resurfacing |

### Complications and Side Effects

*   **Pigmentary Alterations:** Postinflammatory hyperpigmentation and hypopigmentation are common, particularly in darker skin types (Fitzpatrick III–VI) or if there is preexisting sun tan.
*   **Burns and Blistering:** Result from inadequate epidermal cooling or excessive fluences.
*   **Paradoxical hypertrichosis:** Unexplained increase in hair growth occasionally seen after laser hair removal, especially in darker skin types.
*   **Infections:** Bacterial, viral (HSV reactivation), and fungal infections can occur following ablative resurfacing procedures.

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
