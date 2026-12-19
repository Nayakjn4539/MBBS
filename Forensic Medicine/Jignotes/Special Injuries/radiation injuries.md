---
status: pending
tags: []
subject: Forensic Medicine
topic: Special Injuries
up: 126
---

### Radiation Injuries

Radiation injuries are tissue injuries caused by the application of ionizing or non-ionizing radiation to the external or internal body surfaces. In forensic practice, these are encountered in industrial accidents, therapeutic misadventures (iatrogenic), nuclear warfare, or terrorist attacks (dirty bombs).

### Classification of Radiation

1.  **Ionizing Radiation:** High energy, capable of removing electrons from atoms (ionization).
    *   **Electromagnetic:** X-rays, Gamma ($\gamma$) rays.
    *   **Particulate:** Alpha ($\alpha$) particles, Beta ($\beta$) particles, Neutrons.
2.  **Non-Ionizing Radiation:** Lower energy, causes excitation/heating but not ionization.
    *   Ultraviolet (UV), Infrared (IR), Microwave, Laser.

### Factors Influencing Radiation Injury

The extent of biological damage depends on:
*   **Type of Radiation:** $\alpha$ particles are heavy and damaging but have low penetration (stopped by skin/paper); $\gamma$ rays have deep penetration.
*   **Dose and Rate:** High doses over a short time are more lethal than fractionated doses.
*   **Surface Area:** Whole-body exposure is more fatal than localized exposure.
*   **Tissue Sensitivity:** Rapidly dividing cells are more radiosensitive (Law of Bergonié and Tribondeau).
    *   *High Sensitivity:* Bone marrow, lymphoid tissue, GI lining, gonads.
    *   *Low Sensitivity:* Bone, muscle, nerve tissue.

---

### Clinical Manifestations

#### 1. Local Radiation Injury (Radiation Burns)
Unlike thermal burns, radiation burns have a **latent period** (delay) between exposure and symptoms.

*   **First Degree (Erythema):** Redness, itching, and burning sensation appearing after a latent period of *hours to days*. Causes epilation (hair loss).
*   **Second Degree (Blistering):** Formation of vesicles/blebs, edema, and superficial ulceration.
*   **Third Degree (Necrosis):** Deep ulceration, necrosis of underlying tissues, and slow healing. May lead to [[gangrene]].
*   **Chronic Radiodermatitis:** Atrophy, pigmentation changes, telangiectasia, and loss of hair follicles/sweat glands. May progress to squamous cell carcinoma (Marjolin's ulcer).

#### 2. Acute Radiation Syndrome (ARS)
Occurs following whole-body exposure to high doses of ionizing radiation. It progresses through four stages:

1.  **Prodromal Stage:** Nausea, vomiting, diarrhea, fatigue (minutes to days post-exposure).
2.  **Latent Stage:** Symptom-free period (patient appears to recover).
3.  **Manifest Illness Stage:** Overt clinical syndromes based on dose.
4.  **Recovery or Death.**

| Syndrome | Dose (Gy/Rad) | Pathophysiology | Prognosis |
| :--- | :--- | :--- | :--- |
| **Hematopoietic Syndrome** | 1–10 Gy (100–1000 rads) | Bone marrow suppression (pancytopenia). Death due to infection or hemorrhage. | Survival possible with treatment. |
| **Gastrointestinal Syndrome** | 10–20 Gy (1000–2000 rads) | Destruction of intestinal villi. Severe fluid loss, electrolyte imbalance, sepsis. | Death likely within 2 weeks. |
| **Cerebrovascular Syndrome** | >50 Gy (>5000 rads) | Cerebral edema, vasculitis, meningitis. Convulsions, ataxia, coma. | Death within hours to days (100% fatal). |

> **Mnemonic for ARS Stages:** **P**lease **L**et **M**e **H**eal
> *   **P**rodromal
> *   **L**atent
> *   **M**anifest Illness
> *   **H**ealing or Death

#### 3. Delayed/Chronic Effects
*   **Carcinogenesis:** [[Leukemia]] (most common), thyroid cancer, skin cancer, osteosarcoma (radium watch dial painters).
*   **Teratogenicity:** Microcephaly, growth retardation if fetus exposed.
*   **Cataracts:** Posterior subcapsular cataracts.
*   **Sterility:** Permanent or temporary azoospermia/amenorrhea.

---

### Autopsy of a Radioactive Corpse

Handling a radioactive body requires strict adherence to safety protocols to protect the autopsy team. The Medical Officer must determine the level of radioactivity before commencing.

**Safety Precautions:**
1.  **Measurement:** Use a **Geiger-Muller counter** to measure radiation levels.
2.  **PPE:** Wear dosimeters (film badges), heavy rubber gloves (double gloving), waterproof plastic aprons, and shoe covers.
3.  **Technique:**
    *   **Avoid dust:** Use rib cutters instead of electric saws to prevent bone dust aerosols.
    *   **Fluid disposal:** Flush body fluids copiously with water directly into the sewer.
    *   **Time/Distance:** Minimise time spent near the body; use long-handled instruments.

**Guidelines for Autopsy based on Radioactivity Levels:**

| Radioactivity Level | Protocol |
| :--- | :--- |
| **< 5 mCi** (millicuries) | No extra precautions needed. Routine autopsy. |
| **5 – 30 mCi** | **Caution required.** Use radiation tags. Remove organs with highest radioactivity first and store in lead containers. |
| **> 30 mCi** | **No autopsy.** The body should be kept in storage to allow radioactive decay or embalmed in the hospital morgue without opening. |
| **> 300 mCi** (post-autopsy) | If the body retains high activity after autopsy, it must be embalmed. |

**Disposal:**
*   Body should be washed thoroughly to reduce surface contamination.
*   Instruments must be soaked in soap/detergent water to reduce radiation to safe levels.
*   Cremation may be hazardous if the body contains radioactive implants or mercury batteries (pacemakers), which can explode or release radioactive gas.

---

### Medicolegal Aspects

1.  **Accidental:** Most common. Industrial mishaps (nuclear plants), laboratory accidents, or inadvertent exposure to lost radioactive sources (e.g., Cobalt-60 scrap metal incidents).
2.  **Therapeutic Misadventure (Iatrogenic):**
    *   **Overdosage:** Negligence in calculating the dose during [[Breast - Radiotherapy|radiotherapy]].
    *   **Burns:** Resulting from fluoroscopy or prolonged X-ray exposure.
    *   **Neoplasia:** Development of cancer years after therapeutic radiation (e.g., for ankylosing spondylitis or ringworm in the past).
3.  **Homicidal:** Rare. Example: Poisoning with Polonium-210 (Alexander Litvinenko case).
4.  **Suicidal:** Extremely rare.
5.  **Warfare/Terrorism:** Use of nuclear weapons or "Dirty Bombs" (conventional explosives dispersing radioactive material) to cause panic and contamination.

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
