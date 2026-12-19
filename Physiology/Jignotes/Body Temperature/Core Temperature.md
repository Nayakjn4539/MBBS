---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 780
---

# Core Temperature

### Definition and Concept of Core Temperature

Core temperature refers to the temperature of the deep tissues of the body, such as the brain, heart, and abdominal organs. 
*   Unlike surface or shell temperature which fluctuates with the environment, core temperature remains remarkably constant.
*   In a healthy individual, it is tightly regulated within a very narrow range of ±1°F (±0.6°C), even when exposed to extreme environmental temperatures ranging from 55°F to 130°F in dry air.
*   Because humans are homeothermic animals (warm-blooded), they possess the capability to maintain this stable internal temperature independent of wide environmental variations.

> [!warning] Diagram Alert
> Cross-sectional diagram showing the human body's core (deep organs) versus shell (skin/extremities), highlighting the temperature gradients between them

### Normal Values and Sites of Measurement

To assess core temperature accurately in clinical settings, various measurement sites are utilized, each with specific physiological variations.

*   **Rectal Temperature:** This is the most accurate non-invasive representation of the true core temperature and varies the least with changes in environmental temperature.
*   **Oral Temperature (Sublingual):** The traditional normal value for an adult is 37°C (98.6°F). 
    *   In healthy young adults, the morning average is actually slightly lower at 36.7°C, with a normal range between 36.3°C and 37.1°C (97.3–98.8°F).
    *   It is typically 0.5°C lower than the rectal temperature.
    *   *Note:* It can be easily influenced by external factors like smoking, gum chewing, mouth breathing, or the ingestion of hot/cold fluids.
*   **Axillary Temperature:** Measured in the armpit, this is generally 0.5°C less than the sublingual (oral) temperature.
*   **Scrotal Temperature:** Notably, the temperature of the scrotum is carefully regulated at exactly 32°C to ensure optimal [[spermatogenesis]].

| Measurement Site | Relation to Core/Rectal Temperature | Clinical Notes |
| :--- | :--- | :--- |
| **Rectal** | Baseline for true core temperature | Varies least with environmental changes. |
| **Oral (Sublingual)** | 0.5°C lower than rectal | Ideal for routine clinical recording, though susceptible to mouth breathing or fluids. |
| **Axillary** | 0.5°C lower than oral (1.0°C lower than rectal) | Less accurate but easily accessible. |

### Physiological Thermoregulation

Core temperature is maintained by a highly precise feedback reflex system that acts to balance heat production and heat loss. The body's thermal neutral zone is typically between 36°C and 37°C.

*   **The Thermostat:** The Adrenal Gland acts as the central coordinating center (thermostat) for body temperature.
    *   *Anterior hypothalamus:* Contains thermoreceptors and controls responses to heat, such as [[cutaneous vasodilation]] and sweating.
    *   *Posterior hypothalamus:* Controls reflex responses activated by cold, such as shivering and [[cutaneous vasoconstriction]].
*   **Heat Production:** Regulated by basal metabolic processes, the specific dynamic action of food intake, and muscular activity (shivering generates substantial heat).
*   **Heat Loss:** Occurs through the skin and lungs via radiation, evaporation, and conduction. For example, direct conduction to solid objects accounts for only about 3% of heat loss, whereas conduction to the air accounts for roughly 15%.

> **Mnemonic for Heat Loss Mechanisms:** **RECC**
> **R**adiation
> **E**vaporation
> **C**onduction
> **C**onvection

### Abnormalities of Core Temperature

Dysfunctions in [[thermoregulation]] or extreme environmental conditions can lead to pathological shifts in core temperature.

#### 1. Fever (Hyperpyrexia)
*   **Mechanism:** During a [[fever]], the set-point of the hypothalamic temperature controller is raised above 37°C. 
*   **Pathogenesis:** Bacterial toxins or infections stimulate macrophages and Kupffer cells to release endogenous pyrogens (e.g., IL-1β, IL-6, IFN-β, IFN-γ, and TNF-α). These cytokines act on the organum vasculosum of the lamina terminalis (OVLT) to stimulate the preoptic area of the hypothalamus.
*   **Clinical Presentation:** As the new set-point is reached, the patient experiences chills and shivering (to generate heat) because the blood is temporarily cooler than the newly elevated hypothalamic set-point. 

#### 2. Heat Stress and Heatstroke
*   **[[Air Indices of Thermal Comfort|Heat Exhaustion]]:** Core temperature can rise to 39°C because the body cannot effectively dissipate the thermal load, leading to severe dehydration and hypovolemia.
*   **[[Heatstroke]]:** A critical medical emergency where the core temperature rises to 41°C or more (105°F to 108°F). The thermoregulatory mechanisms fail completely.
    *   *Symptoms:* Dizziness, abdominal distress, delirium, and loss of consciousness.
    *   *Treatment:* Immediate cooling via cold-water baths or spray cooling to prevent fatal tissue damage (especially to the brain).

#### 3. Hypothermia
*   **Mechanism:** Occurs when the body is cooled significantly, causing metabolic and physiological processes to slow down.
*   **Tolerance:** Humans can tolerate a massive drop in core temperature to 21–24°C (70–75°F) without permanent ill effects. 
*   **Application:** Induced [[hypothermia]] is intentionally used during certain surgical procedures to lower tissue metabolic demand.

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of fever, starting from exogenous pyrogens (bacteria) to the release of endogenous pyrogens, action on the OVLT, raising of the hypothalamic set-point, and resultant physiological responses (chills/shivering)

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
