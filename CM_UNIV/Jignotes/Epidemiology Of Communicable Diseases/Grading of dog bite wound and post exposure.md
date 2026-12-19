---
status: Exam
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 149
---

# Grading of dog bite wound and post exposure

### Grading of Dog Bite Wounds and Post-Exposure Prophylaxis (PEP)

The assessment of rabies risk relies heavily on the categorization of the animal contact. Post-exposure prophylaxis (PEP) is a medical emergency and must be initiated as soon as possible to neutralize the inoculated virus before it enters the central nervous system. 

#### Grading of Exposures and Recommended PEP

| Category | Type of Contact / Exposure | Recommended Post-Exposure Prophylaxis (PEP) |
| :--- | :--- | :--- |
| **Category I** (Slight Risk) | - Touching or feeding animals <br>- Licks on intact skin <br>- Contact of intact skin with secretions/excretions | **None**, provided the history is reliable. <br>- Wash exposed skin surfaces. |
| **Category II** (Moderate Risk) | - Nibbling of uncovered skin <br>- Minor scratches or abrasions *without* bleeding | - Immediate **Wound Management** <br>- **Anti-Rabies Vaccine (ARV)** |
| **Category III** (Severe Risk) | - Single or multiple transdermal bites or scratches <br>- Licks on *broken* skin <br>- Contamination of mucous membranes with saliva (e.g., licks) <br>- *Any exposure to bats or wild animals* | - Immediate **Wound Management** <br>- **Anti-Rabies Vaccine (ARV)** <br>- **Rabies Immunoglobulin (RIG)** |

*Note: In immunocompromised individuals (including HIV/AIDS), both Category II and III exposures require the complete PEP protocol, including Rabies Immunoglobulin (RIG) and full vaccination*.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step triage and management of a dog bite based on the category of exposure (I, II, or III), including decision pathways for wound care, vaccine scheduling, and immunoglobulin administration.

---

### Components of Post-Exposure Prophylaxis (PEP)

PEP consists of three critical, sequential steps:

#### 1. Local Wound Management
This is the most crucial step and can reduce the chance of developing rabies by up to 80%.
*   **Cleansing:** Immediate and thorough flushing of all bite wounds and scratches with plenty of soap and running water for a *minimum of 15 minutes*.
*   **Chemical Treatment:** Irrigate the wound with virucidal agents such as alcohol (400–700 ml/L), tincture, 0.01% aqueous iodine, or povidone-iodine to inactivate residual virus.
*   **Suturing:** Avoid immediate suturing. If unavoidable, it must be delayed for 24–48 hours, applied with minimal stitches, and strictly done *under the cover of local Rabies Immunoglobulin*.
*   **Ancillary:** Administer Tetanus Toxoid (TT) and systemic antibiotics to prevent secondary bacterial infections.

#### 2. Passive Immunization: Rabies Immunoglobulin (RIG)
Used for immediate neutralization of the virus at the wound site before vaccine-induced antibodies are formed.
*   **Indications:** All Category III exposures, and Category II exposures in immunocompromised patients.
*   **Dosage:**
    *   *Human Rabies Immunoglobulin (HRIG):* 20 IU/kg body weight.
    *   *Equine Rabies Immunoglobulin (ERIG):* 40 IU/kg body weight.
*   **Administration Rule:** Infiltrate as much of the calculated dose as anatomically possible *into and directly around* the wound(s). Any remaining volume is injected intramuscularly (IM) at a site distant from the vaccine administration site.
*   **Timing:** Administer exactly on Day 0 or as soon as possible. It is *not indicated* beyond day 7 after the first vaccine dose, as active antibodies have presumed to be generated.

#### 3. Active Immunization: Anti-Rabies Vaccine (ARV)
Modern Cell Culture and Embryonated Egg-based Vaccines (CCEEVs) are used, possessing a minimum potency of 2.5 IU per dose. 

**Intramuscular (IM) Schedules:**
*   *Essen Regimen (1-1-1-1-1):* 1 dose given IM in the deltoid (anterolateral thigh for children <2 years, *never* the gluteal region) on **Days 0, 3, 7, 14, and 28** (Total 5 visits).
*   *Zagreb Regimen (2-0-1-0-1):* 2 doses on **Day 0** (one in each deltoid), followed by 1 dose on **Day 7**, and 1 dose on **Day 21**.

**Intradermal (ID) Schedules:**
*   *Updated Thai Red Cross Regimen (2-2-2-0-2):* 0.1 ml injected intradermally at two sites (deltoids) on **Days 0, 3, 7, and 28**. *The day 14 dose is skipped.* 

---

### Special Situations

**Re-exposure Prophylaxis (Previously Vaccinated Individuals):**
*   If a patient has documented proof of complete pre-exposure or post-exposure prophylaxis, they require only **2 doses** of the vaccine on **Days 0 and 3** (IM or ID).
*   Rabies Immunoglobulin (RIG) is strictly *not indicated* in re-exposures.

**Pregnancy & Lactation:**
*   Because rabies is 100% fatal, pregnancy, lactation, and infancy are **never** contraindications for post-exposure prophylaxis.

---

### 💡 Mnemonics for Exam Readiness

**1. Mnemonic for Wound Grading:** "**T-N-T**"
*   **T**ouching/Licking intact skin = Category I (No PEP)
*   **N**ibbling/Minor scratch without bleeding = Category II (Vaccine)
*   **T**ransdermal bite/Lick on broken skin = Category III (Vaccine + RIG)

**2. Mnemonic for Essen Vaccine Schedule:** "**E**ven **S**uper **S**cary **E**ncounters **N**eed **5** Doses"
*   Days **0, 3, 7, 14, 28** (5 doses total for the classic IM Essen regimen). 

**3. Mnemonic for RIG Dosage:** "**H**alf for **H**umans"
*   **H**uman RIG is **20** IU/kg (Half)
*   **E**quine RIG is **40** IU/kg (Full)

---

### 🩺 Clinical Relevance
The rabies virus travels via peripheral nerves centripetally to the central nervous system at a variable rate. Therefore, **immediate vigorous wound washing** with soap physically eradicates the bulk of the virus before it binds to nerve endings. Never use the gluteal region for ARV injection, as fat causes poor absorption and results in lower, inadequate neutralizing antibody titers. If a patient presents with an atypical presentation, such as ascending paralysis or aseptic meningitis, without classical hydrophobia, consider rabies in the differential diagnosis if there is a recent history of a bite.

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
