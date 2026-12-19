---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 142
---

# Post exposure prophylaxis in Human rabies

### Post Exposure Prophylaxis (PEP) in Human Rabies

Post-exposure prophylaxis (PEP) in human rabies is a **medical emergency**. The ultimate aim of PEP is to neutralize the inoculated rabies virus before it can enter the nervous system. Every instance of human exposure to a suspected rabid animal must be treated promptly. 

The PEP protocol comprises three main pillars:
1. **Local Treatment of the Wound**
2. **Active Immunization (Anti-Rabies Vaccine)**
3. **Passive Immunization (Rabies Immunoglobulin - RIG)**

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step algorithm of Rabies PEP starting from animal bite to wound categorization, followed by RIG and Vaccine administration

---

#### 1. Local Treatment of Wound
Prompt and adequate local treatment of all bite wounds and scratches is the first and most crucial requisite, capable of reducing the chance of developing rabies by up to 80%.

*   **Cleansing:** Immediate flushing and washing of the wound(s), scratches, and adjoining areas with plenty of soap and water, preferably under a running tap, for *at least 15 minutes*.
*   **Chemical Treatment:** Inactivate residual virus by irrigating the wound with virucidal agents like alcohol (400-700 ml/litre), tincture, or 0.01% aqueous povidone-iodine.
*   **Suturing:** Avoid immediate suturing to prevent the spread of the virus into deeper tissues. If unavoidable, it should be done 24–48 hours later with minimal stitches, *only under the cover of local Rabies Immunoglobulin (RIG)*.
*   **Adjunct Measures:** Administer Tetanus Toxoid (TT) and systemic antibiotics as indicated to control secondary bacterial infections.

> **💡 Mnemonic for Bite Wound First-Aid: "WASH"**
> *   **W**ater & soap for 15 minutes
> *   **A**ntiseptic application (Povidone-iodine/Alcohol)
> *   **S**uturing should be postponed
> *   **H**uman Rabies Immunoglobulin + vaccine if indicated

---

#### 2. Categories of Contact and Recommended PEP
The risk of rabies varies based on the type of contact. WHO categorizes exposures into three classes to guide PEP protocols:

| Category | Type of Contact / Exposure | Recommended PEP |
| :--- | :--- | :--- |
| **Category I** | Touching or feeding animals; Licks on *intact* skin. | **None**, provided the history is reliable. |
| **Category II** | Nibbling of uncovered skin; Minor scratches or abrasions *without* bleeding. | **Wound management + Anti-Rabies Vaccine**. |
| **Category III** | Single/multiple transdermal bites or scratches; Licks on *broken* skin; Contamination of mucous membranes with saliva; Any contact with bats. | **Wound management + Rabies Immunoglobulin (RIG) + Anti-Rabies Vaccine**. |

---

#### 3. Active Immunization (Anti-Rabies Vaccines)
Modern concentrated and purified Cell-Culture and Embryonated Egg-based Vaccines (CCEEVs) are safe and highly effective. The vaccine should *never* be administered in the gluteal region; the preferred site is the **deltoid muscle** (or anterolateral thigh in children <2 years). 

There are two major approved routes of administration: Intramuscular (IM) and Intradermal (ID).

**Intramuscular (IM) Schedules:**
1.  **Essen Regimen (5-Dose / 1-1-1-1-1):** 
    *   One full dose (0.5 ml or 1.0 ml) IM into the deltoid on **Days 0, 3, 7, 14, and 28**.
2.  **Zagreb Regimen (4-Dose / 2-0-1-0-1):** 
    *   *Day 0:* Two doses (one in each deltoid)
    *   *Day 7:* One dose
    *   *Day 21:* One dose.

**Intradermal (ID) Schedule:**
*   **Updated Thai Red Cross Regimen (2-2-2-0-2):**
    *   A fraction of the IM dose (0.1 ml) is injected intradermally at **2 sites** (deltoids/thighs) on **Days 0, 3, 7, and 28**.

> **💡 Mnemonic for the Essen Regimen Days: "0, 3, 7, 14, 28"**
> Think of the timeline as: *Start immediately (0)* $\rightarrow$ *Add 3* $\rightarrow$ *Add 4 (total 7)* $\rightarrow$ *Double 7 (14)* $\rightarrow$ *Double 14 (28)*.

---

#### 4. Passive Immunization (Rabies Immunoglobulin - RIG)
RIG provides immediate, passive neutralizing antibodies until the patient's immune system responds to the vaccine. 

*   **Indications:** All Category III exposures, and Category II exposures in immunodeficient individuals.
*   **Timing:** Administered strictly *once*, preferably alongside the first vaccine dose (Day 0). It must **not** be given beyond the 7th day after the first vaccine dose, as active antibody response has already begun.
*   **Dosage:** 
    *   *Equine RIG (eRIG):* 40 IU/kg body weight.
    *   *Human RIG (hRIG):* 20 IU/kg body weight.
*   **Administration Technique:** The **maximum anatomically possible volume** must be infiltrated directly into and around the wound(s). Any remaining volume is injected IM at a site *distant* from the vaccine administration site. 

---

#### 5. Management in Special Situations

*   **Previously Vaccinated Individuals:**
    *   If a patient has documented proof of a prior complete pre-exposure or post-exposure prophylaxis.
    *   *Regimen:* Only 2 booster doses required on **Days 0 and 3** (IM or ID).
    *   *RIG is strictly NOT indicated*.
*   **Immunocompromised Individuals (e.g., HIV/AIDS):**
    *   Comprehensive wound management is mandatory.
    *   *Must* receive RIG regardless of whether the bite is Category II or III, along with the full 5-dose IM vaccination series.
*   **Pregnancy and Infancy:**
    *   *Clinical Relevance:* Rabies is a 100% lethal disease. Therefore, there are **absolutely no contraindications** for PEP following high-risk exposure. Pregnancy, infancy, and lactation are completely safe for receiving both ARV and RIG.

*   **Animal Observation (Clinical Relevance):**
    *   If bitten by a domestic dog, cat, or ferret, the animal should be observed for 10 days. If the animal remains completely healthy throughout the 10-day period, PEP can be safely discontinued. However, in endemic countries, *never delay* the initiation of PEP while waiting for observation results.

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
