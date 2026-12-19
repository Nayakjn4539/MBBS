---
status: pending
tags: []
subject: Surgery
topic: Skin, Plastic And Reconstructive Surgery
up: 73
---
# Non Thermal burns in Injury

### Chemical Burns

Chemical burns differ from thermal burns as the tissue damage continues as long as the chemical is present. They are classified based on the nature of the agent (Acid vs Alkali).

#### Pathophysiology
*   **Alkali Burns:**
    *   Cause **liquefactive necrosis**.
    *   This allows deeper penetration into tissues, making alkalis generally more dangerous than acids.
    *   Common in industrial cleaning agents and cement.
*   **Acid Burns:**
    *   Cause **coagulative necrosis**.
    *   This forms an eschar (scab) that limits further penetration of the acid.
    *   Common in laboratory accidents and industrial processes.

#### Specific Agents and Management
**General Principle:** The first step is to remove contaminated clothing. **Copious lavage with water** is the mainstay of treatment.

| Agent | Mechanism/Features | Specific Management |
| :--- | :--- | :--- |
| **Alkalis** (e.g., Lye, Cement) | Deep penetration; especially dangerous to eyes. | Prolonged irrigation with water. |
| **Hydrofluoric Acid** | Weak acid but highly penetrating. **Chelates [[calcium]] and [[magnesium]]** leading to [[hypocalcemia]] and [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]] (common cause of death). | **Topical Calcium Gluconate gel**. <br> Injection of Calcium Gluconate into the wound or Bier's block for hand burns. <br> Avoid split skin grafting initially. |
| **Solid Powders** (e.g., Lime) | Can react exothermically with water initially. | **Brush off** the powder first, then irrigate. |
| **Phosphorus** | Ignites on air contact. | Keep the wound wet/submerged in water; remove particles manually. |
| **Button Batteries** | Leak alkali causing liquefactive necrosis. Shows **Double Ring Sign** on X-ray. | Emergency endoscopic removal if impacted in esophagus. |

**Contraindication:** **Do not attempt neutralization** (e.g., pouring acid on alkali burns). The reaction is exothermic (releases heat), which causes additional thermal injury superimposed on the chemical injury.

---

### Electrical Burns

Electrical injuries are characterized by the "Iceberg Effect," where the visible surface damage is small, but deep tissue destruction is massive.

#### Types of Electrical Injury
1.  **Low Voltage:** (<1000 V) Usually domestic accidents. Local contact burns.
2.  **High Voltage:** (>1000 V) Industrial accidents/power lines. Massive tissue destruction.
3.  **Flash Burns:** Arcing of electricity; no current passes through the body. Thermal injury.
4.  **Lightning Strike:** Massive DC shock; Lichtenberg figures (ferning pattern on skin).

#### Pathophysiology
*   **Current Flow:** Alternating Current (AC) causes tetanic muscle contraction, preventing the victim from letting go (making it more dangerous than DC) and can cause **[[cardiac arrhythmias]]**.
*   **Tissue Resistance:** Nerves, blood vessels, and muscles have low resistance and conduct current easily. Bones have high resistance and generate heat (Joule heating), cooking the surrounding muscle.
*   **Myoglobinuria:** Massive muscle damage ([[rhabdomyolysis]]) releases myoglobin, which precipitates in renal tubules causing **[[Acute kidney Injury|acute tubular necrosis]]** (ATN) and renal failure.

> [!warning] Diagram Alert
> Illustration showing the 'Iceberg Effect' of electrical burns with a small entry wound on the hand and extensive deep muscle necrosis along the bone

#### Management
*   **Safety:** Ensure the power source is off before touching the patient.
*   **Cardiac Monitoring:** ECG is mandatory to rule out arrhythmias.
*   **Assessment:** Look for **Entry and Exit wounds**.
*   **Resuscitation:**
    *   Fluid requirements are higher than thermal burns (Parkland formula underestimates needs).
    *   Maintain higher urine output (75–100 ml/hr in adults) to flush myoglobin.
    *   Alkalinization of urine (Sodium Bicarbonate) helps prevent myoglobin precipitation.
*   **Surgical Intervention:**
    *   **Fasciotomy:** Often required due to deep compartment syndrome.
    *   **Debridement:** Aggressive excision of necrotic muscle.
    *   **Amputation:** May be necessary if limb salvage is impossible ("Dead, Deadly, Damn nuisance" indications).

---

### Cold Injuries

Cold injuries result from exposure to low temperatures, leading to freezing or non-freezing tissue damage.

#### Classification
1.  **[[Occupational Hazards|Frostbite]]:**
    *   **Mechanism:** Freezing of tissues with intracellular/extracellular ice crystal formation, cellular dehydration, and microvascular thrombosis.
    *   **Clinical Features:** Numbness, waxy white or mottled blue skin. Blisters appear upon rewarming (Clear = superficial; Hemorrhagic = deep).
2.  **Trench Foot (Immersion Foot):**
    *   **Mechanism:** Non-freezing injury due to prolonged exposure to wet, cold conditions (above freezing point).
    *   **Clinical Features:** Pale, pulseless, anaesthetic foot initially; later becomes hyperemic, painful, and edematous.

#### Management
*   **Rewarming:**
    *   **Rapid rewarming** in a water bath at **40–42°C** (some sources say 37-39°C) is the treatment of choice.
    *   Continue until nail beds flush pink.
*   **Wound Care:**
    *   **Do not rub or massage** the injured part (causes further tissue damage).
    *   Elevate the limb to reduce edema.
    *   Tetanus prophylaxis.
*   **Surgical Intervention:**
    *   **Delayed Amputation:** "Freeze in January, amputate in July." Wait for the line of demarcation to form before surgical intervention, as tissue may recover over weeks.

---

### Radiation Burns

*   **Acute:** Erythema, edema, blistering, and desquamation similar to thermal burns.
*   **Chronic:** Atrophy, fibrosis, telangiectasia, and pigmentation changes.
*   **Malignancy Risk:** Chronic radiation ulcers/scars have a high risk of malignant transformation into **[[Squamous Cell Carcinoma]]** (SCC) or **[[Pre-Malignant Skin Lesions|Marjolin's Ulcer]]**.
*   **Management:** Excision of the ulcerated area and coverage with vascularized tissue (flaps), as skin grafts take poorly on irradiated beds.

---

### Summary of Key Differences

| Feature | Thermal Burn | Chemical Burn | Electrical Burn |
| :--- | :--- | :--- | :--- |
| **Duration of Damage** | Stops when heat source removed | Continues as long as chemical is present | Instantaneous deep damage |
| **Appearance** | Surface area reflects severity | Discoloration, leathery eschar | Small entry/exit, massive deep damage |
| **Key Danger** | Hypovolemic shock, Sepsis | Systemic toxicity, Eye loss | Arrhythmias, Renal failure (Myoglobin) |
| **Immediate Action** | Cool water irrigation | Brush off powder, copious irrigation | ECG monitoring, High volume fluids |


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
