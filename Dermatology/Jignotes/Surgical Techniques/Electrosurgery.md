---
status: pending
tags: []
subject: Dermatology
topic: Surgical Techniques
up: 319
---

# Electrosurgery

Electrosurgery comprises a variety of surgical techniques that utilize an electric current to generate heat within tissue. This targeted thermal energy allows dermatologic surgeons to perform precise tissue destruction, [[hemostasis]], and surgical excisions. 

> [!warning] Diagram Alert
> Illustration comparing the different electrosurgical waveforms: markedly damped (electrodesiccation/fulguration), moderately damped (electrocoagulation), and undamped sine wave (electrosection)

#### Major Modalities of Electrosurgery

##### 1. Electrocautery
Although often grouped with electrosurgery, true electrocautery uses a battery-powered direct current (DC) that passes through a metal treatment tip, generating heat through resistance. 
*   **Mechanism:** Tissue is destroyed or coagulated via direct transfer of heat.
*   **Key Feature:** **No electric current passes through the patient**.
*   **Clinical Pearl:** This is the modality of choice for patients with pacemakers or implantable cardioverter-defibrillators (ICDs) because it avoids electrical interference with the cardiac devices.

##### 2. Electrodesiccation
Derived from the Latin *desiccare* (to dry up), this modality produces superficial tissue destruction.
*   **Current/Waveform:** Uses a highly damped, high-voltage, low-amperage alternating current.
*   **Setup:** **Monoterminal** (does not require a grounding pad).
*   **Technique:** The electrode tip is placed in direct contact with the tissue.
*   **Tissue Effect:** Carbonization on the treated surface limits deeper tissue damage, making the destruction very superficial. It is less tissue-destructive than [[electrocoagulation]].
*   **Applications:** Syringomas, seborrheic keratoses, [[Fibroepithelial Polyps|skin tags]], verrucae (warts), and fine telangiectases.

##### 3. Electrofulguration
Derived from the Latin *fulgur* (lightning), this is a variation of electrodesiccation.
*   **Current/Waveform:** Same as electrodesiccation (highly damped, high voltage, low amperage).
*   **Setup:** **Monoterminal**.
*   **Technique:** The tip is held 1 to 2 mm away from the tissue, producing a spark that jumps to the skin.
*   **Tissue Effect:** Even more superficial destruction than electrodesiccation.

##### 4. Electrocoagulation
*   **Current/Waveform:** Uses a moderately damped current with lower voltage and higher amperage.
*   **Setup:** **Biterminal** (requires a grounding electrode/pad on the patient to complete the circuit).
*   **Tissue Effect:** Causes deeper penetration and greater tissue damage compared to desiccation or fulguration. 
*   **Applications:** Used for destroying deeper lesions (e.g., [[trichoepithelioma]]) or achieving robust hemostasis in a bleeding field.

##### 5. Electrosection
*   **Current/Waveform:** Uses an undamped, low-voltage, high-amperage continuous sine wave.
*   **Setup:** **Biterminal**.
*   **Tissue Effect:** Vaporizes tissue with minimal lateral heat spread, allowing for smooth cutting.
*   **Applications:** Ideal for bloodless excisional surgery of protuberant masses, such as [[rhinophyma]]. Can be used with different handpieces like scalpels, needles, wire loops, and balls.

---

#### Comparison of Electrosurgical Modalities

| Modality | Circuit Setup | Waveform | Penetration/Effect | Common Uses |
| :--- | :--- | :--- | :--- | :--- |
| **Electrocautery** | None (DC in tip) | None (Direct heat) | Superficial to deep (operator dependent) | Hemostasis in patients with pacemakers |
| **Electrofulguration** | Monoterminal | Highly damped | Very superficial (spark gap) | Epidermal lesions |
| **Electrodesiccation** | Monoterminal | Highly damped | Superficial (direct contact) | Seborrheic keratoses, skin tags |
| **Electrocoagulation** | Biterminal | Moderately damped | Deep | Deep hemostasis, dermal tumors |
| **Electrosection** | Biterminal | Undamped (continuous) | Deep (cutting) | Excision of rhinophyma, shave biopsies |

---

#### Mnemonic to Remember the Modalities and Depth
**"Frank Dries, Cook Slices"**
*   **F**rank = **F**ulguration (Flying spark, most superficial)
*   **D**ries = **D**esiccation (Direct contact, dries up/superficial)
*   **C**ook = **C**oagulation (Cooks deep, biterminal)
*   **S**lices = **S**ection (Smooth slices/cuts, undamped)

---

#### Clinical Applications & Procedural Considerations

**Curettage and Electrodesiccation (C&E)**
*   A combined technique widely used for the treatment of certain [[Basal Cell Carcinoma|basal cell carcinomas]] (BCC) and squamous cell carcinomas (SCC).
*   The curette removes soft, friable tumor tissue, followed by electrodesiccation to destroy residual microscopic tumor and achieve hemostasis.
*   Typically, three consecutive cycles of C&E are employed to treat malignant lesions.
*   *Limitation:* C&E should be abandoned in favor of formal surgical excision if the curettage extends into the subcutaneous tissue, as electrosurgery is unreliable in fat.

**Safety in Patients with Cardiac Devices**
*   **Contraindication Alert:** Be extremely cautious when using biterminal or monoterminal electrosurgery in patients with a pacemaker or implantable cardioverter-defibrillator (ICD).
*   Electrical interference can disrupt the device. If traditional electrosurgery must be used, keep the field far from the device and deliver current in short, brief bursts.
*   **Safest Option:** Electrocautery (which transfers heat, not electricity) or a bipolar device (where current is strictly localized between two tips).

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
