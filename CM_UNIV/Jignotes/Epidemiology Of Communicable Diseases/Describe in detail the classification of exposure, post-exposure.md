---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 127
---

# Describe in detail the classification of exposure, post-exposure

### Classification of Dog Bite Exposure and Recommended PEP

The classification of animal bite exposures is based on the risk of transmission of the rabies virus. Post-Exposure Prophylaxis (PEP) is tailored according to the severity of the exposure.

| Category of Exposure | Type of Contact with Suspect Rabid Animal | Recommended Post-Exposure Prophylaxis (PEP) |
| :--- | :--- | :--- |
| **Category I** (Slight Risk) | - Touching or feeding animals<br>- Licks on intact, unbroken skin | - **None** (if the history is reliable)<br>- Wash exposed skin surfaces |
| **Category II** (Moderate Risk) | - Nibbling of uncovered skin<br>- Minor scratches or abrasions **without** bleeding | - **Immediate wound management**<br>- **Anti-Rabies Vaccine (ARV)** |
| **Category III** (Severe Risk) | - Single or multiple transdermal bites or scratches<br>- Licks on broken skin<br>- Contamination of mucous membranes with saliva (i.e., licks)<br>- All exposures/contacts with bats | - **Immediate wound management**<br>- **Rabies Immunoglobulin (RIG)**<br>- **Anti-Rabies Vaccine (ARV)** |

---

### Local Wound Management

Prompt and adequate local treatment of all bite wounds and scratches is the first and most critical step. Animal experiments show that immediate local wound treatment can reduce the chances of developing rabies by up to 80%.

1. **Cleansing (Mechanical Treatment):** 
   * **Immediate flushing and washing** of the wound(s) and adjoining areas with plenty of soap and running tap water for a **minimum of 15 minutes**.
   * If soap is unavailable, simple flushing with plenty of water is highly effective to physically remove the virus.
2. **Chemical Treatment:** 
   * After cleansing, irrigate the wound with virucidal agents.
   * Use **povidone-iodine**, **alcohol** (400-700 ml/L), or **0.01% aqueous solution of iodine**. These inactivate any residual virus in the wound.
3. **Suturing (Avoid if possible):** 
   * Bite wounds should **NOT** be immediately sutured to prevent additional trauma which helps spread the virus deeper into tissues. 
   * If suturing is unavoidable (for cosmetic or hemostatic reasons), it should be delayed for **24-48 hours**, using minimal loose stitches, and **only after** local infiltration with Rabies Immunoglobulin (RIG).
4. **Antibiotics & Anti-Tetanus Measures:**
   * Administer a full course of systemic antibiotics and an appropriate dose of Tetanus Toxoid (TT) to prevent secondary bacterial infections and tetanus.

> **💡 Mnemonic for Dog Bite Wound Management:**
> Remember to **W.A.S.H.** the bite away!
> **W** - **W**ater & soap washing for 15 minutes (Mechanical removal)
> **A** - **A**ntiseptic application like Povidone-Iodine (Chemical removal)
> **S** - **S**uturing strictly delayed! 
> **H** - **H**RIG infiltration + Healing antibiotics & Tetanus shot

---

### Post-Exposure Prophylaxis (PEP): Vaccination and Immunoglobulins

PEP comprises the prompt administration of Anti-Rabies Vaccine (ARV) and, when indicated, Rabies Immunoglobulin (RIG).

#### 1. Anti-Rabies Vaccine (ARV) Regimens
Modern Cell Culture Vaccines (e.g., HDCV, PCECV, PVRV) are utilized. Pregnancy, lactation, and infancy are **never** contraindications to post-exposure rabies vaccination since rabies is 100% fatal.

* **Intramuscular (IM) Schedules:**
  * ***Essen Regimen (5-dose):*** 1 dose (0.5 ml or 1.0 ml) injected into the deltoid on **Days 0, 3, 7, 14, and 28** (1-1-1-1-1).
  * ***Zagreb Regimen (4-dose):*** 2 doses on Day 0 (one in each deltoid), followed by 1 dose on Day 7 and 1 dose on Day 21 (2-0-1-0-1).
* **Intradermal (ID) Schedule:**
  * ***Updated Thai Red Cross Regimen:*** 0.1 ml per site at 2 sites (deltoids) on **Days 0, 3, 7, and 28** (2-2-2-0-2). The day 14 dose is missed.

#### 2. Rabies Immunoglobulin (RIG)
Indicated for all **Category III** exposures and for Category II exposures in immunocompromised individuals. It provides immediate passive immunity.
* **Equine RIG (ERIG):** 40 IU/kg body weight.
* **Human RIG (HRIG):** 20 IU/kg body weight.
* *Administration:* As much RIG as anatomically possible should be **infiltrated locally into and around the wound**. Any remaining volume should be injected IM at a site distant from the vaccine administration site. It must not be given beyond Day 7 of starting the ARV.

---

### Advantages of Intradermal (ID) Administration of Cell Culture Vaccines

The intradermal (ID) route is highly promoted by the WHO for rabies PEP, particularly in developing countries. Its advantages include:

1. **Dose Sparing (Economical):** Only a fraction of the intramuscular dose is required (e.g., 0.1 ml instead of 0.5/1.0 ml). This drastically reduces the total cost of the vaccine course.
2. **Early and Strong Immune Response:** The dermis is rich in antigen-presenting cells (dendritic cells/Langerhans cells), which leads to a highly robust and rapid immune response.
3. **Better Patient Compliance:** Because it involves fewer clinic visits and is highly cost-effective, patients are more likely to complete the entire schedule, reducing drop-out rates.
4. **Conservation of Resources:** It is a "vaccine-saving schedule," resolving issues of vaccine shortages and saving man-days and clinical hours.
5. **No Dilution Effect:** There is less or no dilution of the antigen in the blood immediately after dermal inoculation compared to deeper muscle injections.
6. **Efficacy in Compromised Hosts:** It yields a stronger immune status even in moderately compromised individuals (though strictly contraindicated in severe immunodeficiency).

---

**🌟 Clinical Relevance:**
Never administer the rabies vaccine in the **gluteal region (buttocks)**! The fat in the gluteal region delays the absorption of the antigen, leading to an inadequate immune response and significantly lower neutralizing antibody titers. *Always use the deltoid muscle in adults and the anterolateral thigh in young children for IM administration.*

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step algorithm for Post-Exposure Prophylaxis (PEP) categorization and management based on WHO guidelines, starting from the animal bite to the administration of ARV and RIG.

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
