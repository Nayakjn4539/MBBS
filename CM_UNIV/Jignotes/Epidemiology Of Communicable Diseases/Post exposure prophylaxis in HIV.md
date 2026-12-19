---
status: exam
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 156
---

# Post exposure prophylaxis in HIV

### **Post-Exposure Prophylaxis (PEP) in HIV**

**Definition**
Post-Exposure Prophylaxis (PEP) is a comprehensive medical response given to minimize the risk of infection following potential occupational or non-occupational exposure to blood-borne pathogens, such as HIV. 

#### **1. Immediate First Aid**
*   **Do not panic** and **do not put the exposed finger/part into the mouth**.
*   Wash the affected area immediately with soap and water.
*   Flush mucous membranes (eyes, nose, mouth) with copious amounts of water if splashed.
*   Do not squeeze or aggressively scrub the wound.

#### **2. Assessment of Exposure Risk**
A critical step before initiating PEP is assessing whether the fluid and the nature of the exposure pose a significant risk of HIV transmission.

**Potentially Infectious Fluids:**
*   Blood and blood-stained saliva.
*   Semen and vaginal/cervical secretions.
*   Breast milk.
*   Cerebrospinal fluid (CSF), amniotic, rectal, peritoneal, synovial, pericardial, and pleural fluids.

**Non-Infectious Fluids (Unless Visibly Bloody):**
*   Feces, nasal secretions, saliva, sputum, sweat, tears, urine, and vomitus.

**Categories of Exposure:**
*   **Mild Exposure:** Mucous membrane/non-intact skin with small volumes (e.g., superficial wound with a plain or low-caliber needle).
*   **Moderate Exposure:** Mucous membrane/non-intact skin with large volumes OR percutaneous superficial exposure with a solid needle (e.g., cut penetrating gloves).
*   **Severe Exposure:** Percutaneous exposure with a large volume (e.g., high caliber needle >18G visibly contaminated with blood, deep hemorrhagic wound, or material previously used intravenously).

#### **3. Timing and Duration of PEP**
*   **Golden Hours:** PEP should be initiated **as soon as possible, ideally within 2 hours** of exposure.
*   **Maximum Window:** PEP should **not be delayed beyond 72 hours**. 
*   *Note:* Do not delay the administration of PEP while waiting for the HIV test results of the source patient.
*   **Duration:** Strict adherence to a full **28-day course** of antiretroviral (ARV) medicines is critical for successful prophylaxis.

#### **4. ARV Regimens for PEP**
A PEP regimen with two antiretroviral drugs is effective, but a **three-drug combination is always preferred**. 

**For Adults and Adolescents (≥ 10 years and > 30 kg):**
*   **Preferred Regimen:** **TLD** -> Tenofovir (TDF) + Lamivudine (3TC) + Dolutegravir (DTG) as a single Fixed-Dose Combination (FDC) pill taken once daily for 28 days. 
*   **Alternative Regimen:** Raltegravir (400 mg BD) + TDF/Emtricitabine (FTC) (300 mg-200 mg OD). Lopinavir/ritonavir (LPV/r) or Atazanavir/ritonavir (ATV/r) can also be used as the third drug.

**For Children (< 10 years):**
*   **Preferred Backbone:** Zidovudine (AZT) + Lamivudine (3TC).
*   **Preferred Third Drug:** Lopinavir/ritonavir (LPV/r).

#### **5. Follow-Up and Monitoring**
*   **Baseline Testing:** The exposed individual must undergo baseline testing for HIV, Hepatitis B (HBV), and Hepatitis C (HCV).
*   **Follow-Up Testing:** Individuals should be encouraged to undergo repeat HIV testing **3 months (12 weeks)** following the exposure to confirm they remain seronegative.
*   **Adherence Counseling:** Enhanced adherence counseling is mandatory for all individuals initiating PEP, as strict compliance prevents prophylactic failure.

---

**Mnemonic to remember Non-Infective Body Fluids:** 
***"STUFF V"*** 
*   **S**weat, **S**aliva, **S**putum 
*   **T**ears 
*   **U**rine 
*   **F**eces 
*   **V**omitus
*(None of these transmit HIV unless visibly contaminated with blood)*.

**Mnemonic for PEP Steps:** 
***"FAST"***
*   **F**irst aid immediately 
*   **A**ssess risk (Exposure & Source)
*   **S**tart ARVs (within 2–72 hours)
*   **T**est (Baseline and at 3 months)

---

**Clinical Relevance**
Animal studies have demonstrated that initiating PEP is likely to be ineffective if started more than 72 hours post-exposure. The underlying pathophysiology dictates that in the absence of PEP, HIV replication actively occurs within 48 to 72 hours in regional lymph nodes adjacent to the exposure site, leading to systemic viremia within 72 to 120 hours. Administering ARVs before the virus establishes systemic viremia stops the infection at the localized node level. Moreover, if the exposed female patient intends to become pregnant or is in the first trimester, Dolutegravir is an acceptable drug but requires counseling due to a minor risk of teratogenicity (neural tube defects); Raltegravir is often preferred in such specific obstetric scenarios.

> [!warning] Diagram Alert
> Flowchart detailing the algorithmic approach to HIV Post-Exposure Prophylaxis (PEP) from initial first aid and exposure assessment to regimen selection and 3-month follow-up testing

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
